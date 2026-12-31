// The whole "stampable around you" handler, as written in the worker, against a stand-in database.
import { world, d1, kv } from './load.mjs';
const stubs = `
const jsonResponse = (o, status = 200) => ({ status, body: o });
const destTempsF = async () => [null];
const filmsForAttractions = async () => new Map();
const seedCityNow = async () => {};
const ppTravelers = async () => ({});
`;
const names = ['haversineMilesLoc', 'ppInPolygon', 'ppMetersToShape', 'ppSpotMeters', 'ppSpotBest', 'PP_REACH_FLOOR_M', 'PP_FOOTPRINTS', 'ppStampRadius', 'ppBigReach', 'ppCoveringIds', 'ppSpotsOf', 'ppSpotIndex', 'ppSpotCover', 'handleAttractionsNearby'];
import vm from 'node:vm'; import { lift } from './load.mjs';
const ctx = vm.createContext({ console: { ...console, error: () => {} }, Math, JSON, Number, String, Array, Map, Set, Date, Promise, Object });
vm.runInContext(stubs + lift(names) + '\nglobalThis.__h = handleAttractionsNearby;', ctx);
const handle = ctx.__h;
let fails = 0;
const ok = (name, cond, note = '') => { if (!cond) fails++; console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${note ? '  — ' + note : ''}`); };
const COLS = `id TEXT PRIMARY KEY, name TEXT, category TEXT, lat REAL, lng REAL, city TEXT, country TEXT, description TEXT, why_visit TEXT, typical_minutes INTEGER, photo_url TEXT, rating REAL, is_marquee INTEGER, free_to_visit INTEGER, website TEXT, ticket_price TEXT, ticket_url TEXT, parking_text TEXT, popularity INTEGER, footprint_radius_m INTEGER, parent_id TEXT, tier TEXT, qid TEXT, class_ban TEXT, scope TEXT, founder_scope TEXT, secret_from TEXT, secret_until TEXT`;
const row = (id, name, cat, lat, lng, fp, scope = 'world') => `INSERT INTO attractions (id, name, category, lat, lng, city, country, footprint_radius_m, tier, scope, is_marquee) VALUES ('${id}', '${name}', '${cat}', ${lat}, ${lng}, 'x', 'y', ${fp ?? 'NULL'}, 'page', '${scope}', 0);`;
const SETUP = `CREATE TABLE attractions (${COLS});
${row('icon:big-bear-lake', 'Big Bear Lake', 'lake', 34.25336, -116.93217, 6500, 'regional')}
${row('icon:eiffel', 'Eiffel Tower', 'landmark', 48.85837, 2.29448, 400)}
${row('icon:invalides', 'Les Invalides', 'landmark', 48.85500, 2.31250, null)}
${row('icon:thingvellir', 'Thingvellir National Park', 'national_park', 64.2559, -21.1295, null, 'national')}
${row('icon:corner-zoo', 'A Zoo', 'zoo', 64.2559, -21.1295, null, 'regional')}`;
const SPOTS = `CREATE TABLE stamp_spots (place_id TEXT NOT NULL, n INTEGER NOT NULL, kind TEXT NOT NULL, name TEXT, lat REAL NOT NULL, lng REAL NOT NULL, reach_m INTEGER NOT NULL, cover_m INTEGER NOT NULL, ring TEXT, src TEXT, PRIMARY KEY (place_id, n));
INSERT INTO stamp_spots VALUES ('icon:eiffel', 1, 'view', 'the Trocadéro', 48.86161, 2.28895, 300, 300, NULL, 't');`;
const ask = async (env, lat, lng, extra = {}) => (await handle({ json: async () => ({ latitude: lat, longitude: lng, radiusKm: 2, limit: 12, includeSecrets: true, stampsOnly: true, covering: true, ...extra }) }, env, null)).body.attractions;
const show = (a) => JSON.stringify(a.map((x) => `${x.name} ${x.distanceKm.toFixed(2)} km${x.covers ? ' covers' : ''}${x.via ? ' via ' + x.via.kind + ':' + x.via.name : ''}`));

for (const [label, setup] of [['no spots table yet', SETUP], ['with the spots table', SETUP + SPOTS]]) {
  const env = { ATTRACTIONS_DB: d1(setup), GLOBESKIMMERS_KV: kv() };
  let a = await ask(env, 34.2439, -116.9114);
  ok(`${label}: Big Bear Lake village (2.2 km from the lake's point, in the corner of the box): the lake is offered`, a.some((x) => x.id === 'icon:big-bear-lake' && x.covers), show(a));
  a = await ask(env, 34.2422, -116.9769);
  ok(`${label}: the dam, 4.3 km from the lake's point: the lake is offered`, a.some((x) => x.id === 'icon:big-bear-lake' && x.covers), show(a));
  a = await ask(env, 34.2439, -116.9114, { covering: false });
  ok(`${label}: a caller that does not ask for covering places gets the plain 2 km circle, as before`, a.length === 0, show(a));
  a = await ask(env, 34.05, -118.25);
  ok(`${label}: downtown Los Angeles: nothing from afar`, a.length === 0, show(a));
  a = await ask(env, 48.86161, 2.28895);
  const e = a.find((x) => x.id === 'icon:eiffel');
  if (setup.includes('stamp_spots')) ok(`${label}: on the Trocadéro: the Eiffel Tower comes marked "covers", via the viewpoint`, e && e.covers === true && e.via?.kind === 'view' && e.via?.name === 'the Trocadéro', show(a));
  else ok(`${label}: on the Trocadéro: the Eiffel Tower is listed (540 m) but not marked, so the phone does not offer it — today's behaviour`, e && !e.covers, show(a));
  a = await ask(env, 48.85837, 2.29448);
  ok(`${label}: under the Eiffel Tower: listed with no mark needed (inside its own circle)`, a.some((x) => x.id === 'icon:eiffel' && !x.covers), show(a));
  ok(`${label}: Les Invalides, 1.4 km away, is never marked`, !a.find((x) => x.id === 'icon:invalides')?.covers);
  // a national park with no reach of its own is 6 km wide by its kind: it is given 4 km from its point, so it is offered there
  a = await ask(env, 64.2559, -21.1295 + 4000 / (111320 * Math.cos(64.2559 * Math.PI / 180)));
  ok(`${label}: 4 km inside a national park that is wide only by its kind: the park is offered`, a.some((x) => x.id === 'icon:thingvellir' && x.covers), show(a));
  ok(`${label}: …and the zoo at the same point, 600 m wide by its kind, is not`, !a.some((x) => x.id === 'icon:corner-zoo'), show(a));
  a = await ask(env, 64.2559, -21.1295 + 7000 / (111320 * Math.cos(64.2559 * Math.PI / 180)));
  ok(`${label}: 7 km from the park's point, past its 6 km: not offered`, !a.some((x) => x.id === 'icon:thingvellir'), show(a));
}
console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); process.exit(fails ? 1 : 0);
