// A mountain's own top must earn the mountain's stamp (founder, 2026-12-30: "The mountain's own stamp is still earned around
// it"; leniency: when in doubt, widen). This pairs each stampable row with its summit in the summit list
// (scripts/stamp-art/medals/summits-2026-12-30.json), asks the worker's own rule whether someone standing on the top would be
// given the stamp, and writes one stampable spot, "the summit", for every top that would be refused. The question is asked
// twice, of the stamp list as it is today and as it will stand once the four reach files of 12-30 have run, and a top refused
// in either gets its spot: the file is right whichever of the others she runs, and in any order. It only ever adds ground.
//   node scripts/stamp-art/reach/summit_spots.mjs <rows.json> <summits.json> <out.sql> <record.json>
// rows.json: python3 scripts/stamp-art/pin-audit/pull_rows.py <rows.json>   (read-only; not kept in the repo)
import fs from 'node:fs';
import { DatabaseSync } from 'node:sqlite';
import { world, ROOT } from '../../checks/stamp-reach/load.mjs';

const [rowsPath, summitsPath, outSql, outRecord] = process.argv.slice(2);
if (!outRecord) { console.error('usage: summit_spots.mjs <rows.json> <summits.json> <out.sql> <record.json>'); process.exit(2); }
const REACH_M = 500;          // her 400 m floor, plus 100 m for the summit point's own error (a map node, or a 30 m height model)
const FAR_M = 40000;          // a row farther than this from the top is a namesake somewhere else
const PLANNED = ['d1-view-reach-2026-12-30.sql', 'd1-stamp-spots-views-2026-12-30.sql', 'd1-stamp-spots-outlines-2026-12-30.sql', 'd1-reach-too-wide-2026-12-30.sql'];
const sqlDir = new URL('scripts/stamp-art/', ROOT);

// 1. the stamp list twice: as it is today, and with the four planned files applied
const LIVE = JSON.parse(fs.readFileSync(rowsPath, 'utf8'));
function list(files) {
  const d = new DatabaseSync(':memory:');
  d.exec('CREATE TABLE attractions (id TEXT PRIMARY KEY, name TEXT, category TEXT, city TEXT, country TEXT, lat REAL, lng REAL, footprint_radius_m INTEGER, class_ban TEXT, tier TEXT, scope TEXT, founder_scope TEXT, qid TEXT)');
  d.exec('CREATE TABLE IF NOT EXISTS stamp_spots (place_id TEXT NOT NULL, n INTEGER NOT NULL, kind TEXT NOT NULL, name TEXT, lat REAL NOT NULL, lng REAL NOT NULL, reach_m INTEGER NOT NULL, cover_m INTEGER NOT NULL, ring TEXT, src TEXT, PRIMARY KEY (place_id, n))');
  const ins = d.prepare('INSERT INTO attractions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)');
  for (const r of LIVE) ins.run(r.id, r.name ?? null, r.category ?? null, r.city ?? null, r.country ?? null, r.lat ?? null, r.lng ?? null, r.fp ?? r.footprint_radius_m ?? null, r.class_ban ?? null, r.tier ?? null, r.scope ?? null, r.founder_scope ?? null, r.qid ?? null);
  for (const f of files) d.exec(fs.readFileSync(new URL(f, sqlDir), 'utf8'));
  const spots = new Map();
  for (const s of d.prepare('SELECT * FROM stamp_spots').all()) { if (!spots.has(s.place_id)) spots.set(s.place_id, []); spots.get(s.place_id).push({ ...s, ring: s.ring ? JSON.parse(s.ring) : null }); }
  const row = d.prepare('SELECT * FROM attractions WHERE id = ?');
  return { d, spots, row: (id) => row.get(id) };
}
const today = list([]), after = list(PLANNED);
const db = after.d;
const inFile = (f, re) => new Set([...fs.readFileSync(new URL(f, sqlDir), 'utf8').matchAll(re)].map((m) => m[1].replace(/''/g, "'")));
const INS = /^INSERT OR REPLACE INTO stamp_spots \([^)]*\) VALUES \('((?:[^']|'')*)'/gm;
const inViews = inFile(PLANNED[1], INS), inOutlines = inFile(PLANNED[2], INS);

const W = world(['PP_REACH_FLOOR_M', 'PP_FOOTPRINTS', 'ppStampRadius', 'haversineMilesLoc', 'ppInPolygon', 'ppMetersToShape', 'ppSpotMeters', 'ppSpotBest']);
const metres = (a, b, c, d) => W.haversineMilesLoc(a, b, c, d) * 1609.34;
const rows = db.prepare(`SELECT * FROM attractions WHERE (class_ban IS NULL OR class_ban = '' OR class_ban LIKE 'review:%') AND (tier IS NULL OR tier != 'secret') AND coalesce(founder_scope, scope) IN ('world','national','regional')`).all();
// would someone standing at (lat, lng) be given this place's stamp, in that state of the list?
function given(state, id, lat, lng) {
  const r = state.row(id);
  const gap = metres(lat, lng, r.lat, r.lng), radius = W.ppStampRadius(r);
  if (gap <= radius) return { yes: true, why: 'inside the circle', gap, radius };
  const hit = W.ppSpotBest(state.spots.get(id), lat, lng);
  return hit && hit.meters <= hit.reach ? { yes: true, why: `held by its ${hit.spot.kind}`, gap, radius } : { yes: false, gap, radius };
}

// 2. which row is which mountain
const fold = (s) => String(s || '').normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/ø/gi, 'o').replace(/æ/gi, 'ae').replace(/ł/gi, 'l').replace(/đ/gi, 'd').replace(/ı/g, 'i')
  .toLowerCase().replace(/[’'`ʻ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim().replace(/^mt /, 'mount ');
// the name without the words that only say "this is a mountain"; a hill keeps its "hill" (Penang Hill is not Penang)
const key = (s) => fold(s).replace(/^(mount|mont|monte|gunung|volcan de|volcan|nevado de|nevado del|nevado) /, '').replace(/ (volcano|mountain|peak|mount)$/, '');
const PARK = /^(?:mount )?(.+?)(?: volcano| mountain)? (?:national|state|regional|natural|nature) (?:park|reserve|monument)$/;
const NOT_THE_MOUNTAIN = /town|city|village|trail|route|road|railway|station|museum|festival/;
// a row paired by its name alone must say it is a mountain, in its kind or in its name ("Hakodate", a fort, is not Mount Hakodate)
const MOUNTAIN_KIND = /mountain|volcano|peak|viewpoint|natural_feature|hill/;
const MOUNTAIN_WORD = /(^| )(mount|mont|monte|ben|doi|phu|gunung|bukit|cerro|pico|volcan|volcano|mountain|peak|hill|bald|butte|dome|soufriere)( |$)/;
const MONUMENT_NEAR_M = 3000; // a national monument is small: it holds the top only when our point is at it (Chiricahua's is 19 km from the peak)
const byQ = new Map(), byKey = new Map(), byPark = new Map();
const push = (m, k, v) => { if (!k) return; if (!m.has(k)) m.set(k, []); m.get(k).push(v); };
for (const r of rows) {
  if (!Number.isFinite(r.lat) || !Number.isFinite(r.lng)) continue;
  const q = r.qid || (/^(wikidata|icon):Q\d+$/.test(r.id) ? r.id.split(':')[1] : null);
  push(byQ, q, r);
  if (NOT_THE_MOUNTAIN.test(String(r.category || '').toLowerCase())) continue;
  const f = fold(r.name), p = PARK.exec(f);
  if (p) push(byPark, p[1], r);
  else if (MOUNTAIN_KIND.test(String(r.category || '').toLowerCase()) || MOUNTAIN_WORD.test(f)) push(byKey, key(r.name), r);
}

// 3. each top against its rows, by the worker's rule
const S = JSON.parse(fs.readFileSync(summitsPath, 'utf8'));
const pairs = [];
for (const s of S) {
  const names = [s.name, s.local_name, ...(s.also_listed_as || [])].filter(Boolean);
  const cands = new Map();
  for (const r of byQ.get(s.wikidata_id) || []) cands.set(r.id, [r, 'the same Wikidata item']);
  for (const n of names) {
    for (const r of byKey.get(key(n)) || []) if (!cands.has(r.id)) cands.set(r.id, [r, 'the same name']);
    for (const r of byPark.get(key(n)) || []) if (!cands.has(r.id)) cands.set(r.id, [r, 'the park named after it']);
  }
  for (const [r, how] of cands.values()) {
    const gap = metres(s.lat, s.lon, r.lat, r.lng);
    if (gap > FAR_M) continue;
    if (how === 'the park named after it' && / monument$/.test(fold(r.name)) && gap > MONUMENT_NEAR_M) continue;
    const now = given(today, r.id, s.lat, s.lon), then = given(after, r.id, s.lat, s.lon);
    const radius = then.radius;
    const p = { summit: s.name || s.local_name, country: s.country, elevation_m: s.elevation_m, reach: s.reach, status: s.status, lat: s.lat, lng: s.lon,
      point: s.coordinate_source, point_check: s.point_check, src: s.osm_id ? 'osm:' + s.osm_id : (s.wikidata_id ? 'wikidata:' + s.wikidata_id : 'summit list'),
      place_id: r.id, place: r.name, category: r.category, scope: r.founder_scope || r.scope, paired_by: how, top_to_pin_m: Math.round(then.gap), circle_m: radius,
      given_today: now.yes, given_after_the_four_files: then.yes };
    p.decision = now.yes && then.yes ? then.why :
      s.status === 'banned-or-sacred' ? 'left out: sacred or banned, the founder\'s call' :
      String(s.point_check).startsWith('doubtful') ? 'left out: the summit point is doubtful' : 'spot';
    pairs.push(p);
  }
}

// 4. the file
const spots = pairs.filter((p) => p.decision === 'spot').sort((a, b) => a.place_id.localeCompare(b.place_id) || a.summit.localeCompare(b.summit));
const nOf = new Map(); const both = [];
for (const p of spots) {
  const k = nOf.get(p.place_id) || 0; nOf.set(p.place_id, k + 1);
  // a number neither of the other spot files clears: they clear 101+ (viewpoints) or below 101 (outlines) for their OWN places
  p.n = inViews.has(p.place_id) ? 100 - k : 201 + k;
  if (inViews.has(p.place_id) && inOutlines.has(p.place_id)) both.push(p.place_id);
}
const q = (v) => "'" + String(v).replace(/'/g, "''") + "'";
const ids = [...new Set(spots.map((p) => p.place_id))].sort();
const L = [];
L.push(`-- A mountain's own top earns the mountain's stamp (founder, 2026-12-30: "The mountain's own stamp is still earned around it";`);
L.push(`-- the leniency rule of the same day). ${spots.length} tops of ${ids.length} places: each is the summit of a mountain we already stamp, taken from the`);
L.push(`-- summit list (scripts/stamp-art/medals/summits-2026-12-30.json), where the worker's own rule would have refused someone`);
L.push(`-- standing on it, because our point marks a visitor centre, a town or the massif. Each becomes a stampable spot, "the summit",`);
L.push(`-- ${REACH_M} m round the top: her 400 m and 100 m for the point's own error. It only ever adds ground; no circle and no point moves.`);
L.push(`-- Left out: tops marked sacred or banned (the founder's call) and tops whose point is still doubtful. A top that is closed`);
L.push(`-- now is kept: "if they're already there then, let's give it to them" (founder, 2026-12-30).`);
L.push(`-- A top is listed when it would be refused today OR once the four reach files of 12-30 have run (${spots.filter((p) => p.given_after_the_four_files).length} of these are held by one of`);
L.push(`-- those files once it runs), so this file is right whichever of the others has run, and in any order.`);
L.push(`-- Rows 201 and up are summits (100 and down for a place the viewpoints file also holds); the file replaces its own.`);
L.push(`-- Needs the server change of 2026-12-30 (0d1dc2e9) live; harmless before.`);
L.push(`-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/${outSql.split('/').pop()}`);
L.push(`-- Check: python3 scripts/stamp-art/pin-audit/verify_spots.py scripts/stamp-art/${outSql.split('/').pop()}`);
L.push('CREATE TABLE IF NOT EXISTS stamp_spots (place_id TEXT NOT NULL, n INTEGER NOT NULL, kind TEXT NOT NULL, name TEXT, lat REAL NOT NULL, lng REAL NOT NULL, reach_m INTEGER NOT NULL, cover_m INTEGER NOT NULL, ring TEXT, src TEXT, PRIMARY KEY (place_id, n));');
for (let i = 0; i < ids.length; i += 40) L.push(`DELETE FROM stamp_spots WHERE kind = 'view' AND name = 'the summit' AND place_id IN (${ids.slice(i, i + 40).map(q).join(',')});`);
for (const p of spots) L.push(`INSERT OR REPLACE INTO stamp_spots (place_id, n, kind, name, lat, lng, reach_m, cover_m, ring, src) VALUES (${q(p.place_id)}, ${p.n}, 'view', 'the summit', ${+p.lat.toFixed(6)}, ${+p.lng.toFixed(6)}, ${REACH_M}, ${REACH_M}, NULL, ${q(p.src)});   -- ${p.place}: ${p.summit}${p.elevation_m != null ? ', ' + Math.round(p.elevation_m) + ' m' : ''}, ${(p.top_to_pin_m / 1000).toFixed(1)} km from our point (${p.paired_by})`);
fs.writeFileSync(outSql, L.join('\n') + '\n');
fs.writeFileSync(outRecord, '[\n' + pairs.map((p) => JSON.stringify(p)).join(',\n') + '\n]\n');
const count = (k) => pairs.reduce((a, p) => (a[p[k]] = (a[p[k]] || 0) + 1, a), {});
console.log('rows that can be stamped:', rows.length, '| summits:', S.length, '| pairs:', pairs.length, count('paired_by'));
console.log(count('decision'));
console.log('spots written:', spots.length, 'for', ids.length, 'places |', 'numbered 100 and down (also in the viewpoints file):', spots.filter((p) => p.n <= 100).length, '| in BOTH other files (run this one after them):', [...new Set(both)].join(', ') || 'none');
