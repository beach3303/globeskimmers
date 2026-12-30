import { world, d1, kv } from './load.mjs';
const W = world(['haversineMilesLoc', 'ppInPolygon', 'ppMetersToShape', 'ppSpotMeters', 'ppSpotBest', 'PP_REACH_FLOOR_M', 'PP_FOOTPRINTS', 'ppStampRadius', 'PP_SHAPES', 'ppShapeFor', 'ppShapeNear',
  'ttdIdKind', 'ppBigReach', 'ppCoveringIds', 'ppSpotsOf', 'ppSpotIndex', 'ppSpotCover', 'ppStampPlace', 'ppPlacesNear', 'ppPhotoLocProves', 'ppBand', 'ppPresence']);
let fails = 0;
const ok = (name, cond, note = '') => { if (!cond) fails++; console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${note ? '  — ' + note : ''}`); };
const km = (a, b, c, d) => W.haversineMilesLoc(a, b, c, d) * 1.60934;
// move a point by metres north / east
const mv = (lat, lng, n, e) => [lat + n / 110574, lng + e / (111320 * Math.cos(lat * Math.PI / 180))];

// ---- 1. a viewpoint circle: the Trocadéro for the Eiffel Tower
const EIFFEL = [48.85837, 2.29448], TROC = [48.86161, 2.28895];   // the tower, the Trocadéro esplanade
const spotT = { kind: 'view', name: 'the Trocadéro', lat: TROC[0], lng: TROC[1], reach_m: 300, cover_m: 300, ring: null };
let h = W.ppSpotBest([spotT], TROC[0], TROC[1]);
ok('a phone on the Trocadéro is inside the viewpoint', h && h.meters <= h.reach, `${Math.round(h.meters)} m of ${h.reach}`);
h = W.ppSpotBest([spotT], ...mv(TROC[0], TROC[1], 250, 0));
ok('250 m from its centre: still inside', h && h.meters <= h.reach, `${Math.round(h.meters)} m`);
h = W.ppSpotBest([spotT], ...mv(TROC[0], TROC[1], 380, 0));
ok('380 m from its centre: outside the 300 m circle (reported with its distance)', h && h.meters > h.reach, `${Math.round(h.meters)} m`);
h = W.ppSpotBest([spotT], ...mv(TROC[0], TROC[1], 5000, 0));
ok('5 km away: the spot is not even looked at', h === null);

// ---- 2. an outline with a band: a square lake 2 km on a side
const C = [34.25, -116.90];
const sq = [mv(C[0], C[1], 1000, -1000), mv(C[0], C[1], 1000, 1000), mv(C[0], C[1], -1000, 1000), mv(C[0], C[1], -1000, -1000)];
const lake = { kind: 'outline', name: null, lat: C[0], lng: C[1], reach_m: 400, cover_m: 1415 + 400 + 50, ring: sq };
const at = (n, e) => W.ppSpotBest([lake], ...mv(C[0], C[1], n, e));
ok('in the middle of the lake: inside (0 m)', at(0, 0).meters === 0);
ok('on the shore: inside', at(1000, 0).meters <= 1);
ok('300 m outside the north shore: inside the 400 m band', at(1300, 0).meters <= 400, `${Math.round(at(1300, 0).meters)} m`);
ok('390 m outside the east shore: inside the band', at(0, 1390).meters <= 400, `${Math.round(at(0, 1390).meters)} m`);
ok('450 m outside the south shore: outside the band', at(-1450, 0).meters > 400, `${Math.round(at(-1450, 0).meters)} m`);
ok('off a corner, 350 m out on each axis (495 m from the corner): outside', at(1350, 1350).meters > 400, `${Math.round(at(1350, 1350).meters)} m`);
ok('off a corner, 250 m out on each axis (354 m): inside', at(1250, 1250).meters <= 400, `${Math.round(at(1250, 1250).meters)} m`);

// ---- 3. an odd shape: a long thin crescent (a reservoir bent round a hill)
const cres = [];
for (let a = 0; a <= 180; a += 10) cres.push(mv(C[0], C[1], 3000 * Math.sin(a * Math.PI / 180), 3000 * Math.cos(a * Math.PI / 180)));   // outer arc, 3 km radius
for (let a = 180; a >= 0; a -= 10) cres.push(mv(C[0], C[1], 2600 * Math.sin(a * Math.PI / 180), 2600 * Math.cos(a * Math.PI / 180)));  // inner arc, 2.6 km radius
const cr = { kind: 'outline', name: null, lat: C[0] + 1500 / 110574, lng: C[1], reach_m: 400, cover_m: 3400 + 400, ring: cres };
const cat = (n, e) => W.ppSpotBest([cr], ...mv(C[0], C[1], n, e));
ok('odd shape: on the water at the top of the arc: inside', cat(2800, 0).meters === 0);
ok('odd shape: 300 m outside the outer arc: inside the band', cat(3300, 0).meters <= 400, `${Math.round(cat(3300, 0).meters)} m`);
ok('odd shape: 300 m inside the inner arc (the hill side): inside the band', cat(2300, 0).meters <= 400, `${Math.round(cat(2300, 0).meters)} m`);
ok('odd shape: the hill in the middle, 2.6 km from the water: NOT inside (a circle would have said yes)', cat(0, 0).meters > 400, `${Math.round(cat(0, 0).meters)} m`);
ok('odd shape: 1 km beyond the west tip: outside (not even looked at)', (cat(0, -4000)?.meters ?? Infinity) > 400);

// ---- 4. the kindest spot wins among several
h = W.ppSpotBest([lake, { ...spotT, lat: C[0] + 0.03, lng: C[1], name: 'the dam lookout' }], ...mv(C[0] + 0.03, C[1], 50, 0));
ok('two spots: the viewpoint 50 m away wins over the lake 1.9 km away', h.spot.name === 'the dam lookout');

// ---- 5. the database readers
const SETUP = `
CREATE TABLE attractions (id TEXT PRIMARY KEY, name TEXT, category TEXT, city TEXT, country TEXT, lat REAL, lng REAL, footprint_radius_m INTEGER, class_ban TEXT, tier TEXT, scope TEXT, founder_scope TEXT, popularity INTEGER);
INSERT INTO attractions VALUES ('icon:eiffel', 'Eiffel Tower', 'landmark', 'Paris', 'France', ${EIFFEL[0]}, ${EIFFEL[1]}, 400, NULL, 'page', 'world', NULL, 99);
INSERT INTO attractions VALUES ('icon:lake', 'Square Lake', 'lake', 'Lakeside', 'United States', ${C[0]}, ${C[1]}, NULL, NULL, 'page', 'regional', NULL, 5);
INSERT INTO attractions VALUES ('icon:fuji', 'Mount Fuji', 'landmark', 'Fujikawaguchiko', 'Japan', 35.36056, 138.7275, 20000, NULL, 'page', 'world', NULL, 99);
INSERT INTO attractions VALUES ('icon:retired', 'Old Tower', 'landmark', 'Paris', 'France', 48.9, 2.3, 400, 'duplicate', 'page', 'world', NULL, 1);
INSERT INTO attractions VALUES ('icon:esb', 'Empire State Building', 'landmark', 'New York', 'United States', 40.748433, -73.985656, 150, NULL, 'page', 'world', NULL, 99);`;
const SPOTS = `
CREATE TABLE stamp_spots (place_id TEXT NOT NULL, n INTEGER NOT NULL, kind TEXT NOT NULL, name TEXT, lat REAL NOT NULL, lng REAL NOT NULL, reach_m INTEGER NOT NULL, cover_m INTEGER NOT NULL, ring TEXT, src TEXT, PRIMARY KEY (place_id, n));
INSERT INTO stamp_spots VALUES ('icon:eiffel', 1, 'view', 'the Trocadéro', ${TROC[0]}, ${TROC[1]}, 300, 300, NULL, 't');
INSERT INTO stamp_spots VALUES ('icon:lake', 1, 'outline', NULL, ${C[0]}, ${C[1]}, 400, 1865, '${JSON.stringify(sq.map((p) => [+p[0].toFixed(5), +p[1].toFixed(5)]))}', 't');
INSERT INTO stamp_spots VALUES ('icon:lake', 2, 'town', 'Lakeside', ${C[0] + 0.05}, ${C[1]}, 400, 1000, '${JSON.stringify([mv(C[0] + 0.05, C[1], 400, -400), mv(C[0] + 0.05, C[1], 400, 400), mv(C[0] + 0.05, C[1], -400, 400), mv(C[0] + 0.05, C[1], -400, -400)].map((p) => [+p[0].toFixed(5), +p[1].toFixed(5)]))}', 't');
INSERT INTO stamp_spots VALUES ('icon:lake', 3, 'view', 'broken', ${C[0]}, ${C[1]}, 300, 300, '[[1,2', 't');
INSERT INTO stamp_spots VALUES ('icon:retired', 1, 'view', 'nowhere', 48.9, 2.3, 300, 300, NULL, 't');`;

// 5a. no spots table yet: nothing breaks, nothing is offered
let env = { ATTRACTIONS_DB: d1(SETUP), GLOBESKIMMERS_KV: kv() };
ok('no table yet: the spot list reads as empty', (await W.ppSpotIndex(env)).length === 0);
ok('no table yet: no place is found by a spot', (await W.ppSpotCover(env, TROC[0], TROC[1])).size === 0);
ok('no table yet: a place has no spots', ((await W.ppSpotsOf(env, ['icon:eiffel'])).get('icon:eiffel') || []).length === 0);
let near = await W.ppPlacesNear(env, TROC[0], TROC[1]);
ok('no table yet: a photo on the Trocadéro is not offered the Eiffel Tower (today\'s behaviour)', !near.some((p) => p.id === 'icon:eiffel'), JSON.stringify(near.map((p) => p.name)));

// 5b. with the table
env = { ATTRACTIONS_DB: d1(SETUP + SPOTS), GLOBESKIMMERS_KV: kv() };
const idx = await W.ppSpotIndex(env);
ok('the spot list holds the spots of stampable places only (the retired row is left out)', idx.length === 4 && !idx.some((r) => r[0] === 'icon:retired'), `${idx.length} spots`);
await W.ppSpotIndex(env); await W.ppSpotIndex(env);
ok('the spot list is read from the database once, then kept', env.GLOBESKIMMERS_KV.calls.put === 1);
const sp = (await W.ppSpotsOf(env, ['icon:lake'])).get('icon:lake');
ok('a ring that does not read is dropped, the others kept', sp.length === 2 && sp.every((s) => s.ring), `${sp.length} spots`);
let cov = await W.ppSpotCover(env, TROC[0], TROC[1]);
ok('a phone on the Trocadéro: the Eiffel Tower is found, "At the Trocadéro"', cov.get('icon:eiffel')?.kind === 'view' && cov.get('icon:eiffel')?.name === 'the Trocadéro', JSON.stringify([...cov]));
cov = await W.ppSpotCover(env, ...mv(C[0], C[1], 1300, 0));
ok('300 m outside the lake shore: the lake is found by its outline', cov.get('icon:lake')?.kind === 'outline', JSON.stringify([...cov]));
cov = await W.ppSpotCover(env, C[0] + 0.05, C[1]);
ok('in the town that carries the lake\'s name: the lake is found by its town', cov.get('icon:lake')?.kind === 'town' && cov.get('icon:lake')?.name === 'Lakeside', JSON.stringify([...cov]));
cov = await W.ppSpotCover(env, ...mv(C[0], C[1], 1500, 0));
ok('500 m outside the lake shore: not found', cov.size === 0);
cov = await W.ppSpotCover(env, 34.05, -118.25);
ok('Los Angeles: nothing', cov.size === 0);

// ---- 6. a photo's place
near = await W.ppPlacesNear(env, TROC[0], TROC[1]);
ok('a photo taken on the Trocadéro is offered the Eiffel Tower', near.some((p) => p.id === 'icon:eiffel'), JSON.stringify(near.map((p) => `${p.name} ${p.meters} m`)));
near = await W.ppPlacesNear(env, ...mv(C[0], C[1], 1300, 0));
ok('a photo 300 m outside the lake shore is offered the lake', near.some((p) => p.id === 'icon:lake'));
near = await W.ppPlacesNear(env, 35.501, 138.801);
ok('a photo at Chureito Pagoda (17 km) is offered Mount Fuji (its own 20 km reach)', near.some((p) => p.id === 'icon:fuji'));

// ---- 7. the photo proof
const day = '2026-12-30';
const stampE = { entity_id: 'icon:eiffel', kind: 'attraction', name: 'Eiffel Tower', lat: EIFFEL[0], lng: EIFFEL[1], visited_on: day };
let place = await W.ppStampPlace(env, stampE);
ok('the Eiffel Tower stamp knows its reach and its spots', place.radius === 400 && place.spots.length === 1);
ok('a photo on the Trocadéro proves the Eiffel Tower stamp', W.ppPhotoLocProves(stampE, { lat: TROC[0], lng: TROC[1], taken_at: day + 'T10:00:00' }, place) === true);
ok('…and did not before (no place passed): unchanged old behaviour', W.ppPhotoLocProves(stampE, { lat: TROC[0], lng: TROC[1], taken_at: day + 'T10:00:00' }) === false);
ok('a photo 2 km away proves nothing', W.ppPhotoLocProves(stampE, { lat: EIFFEL[0] + 0.02, lng: EIFFEL[1], taken_at: day }, place) === false);
ok('a photo on the Trocadéro dated a week earlier proves nothing', W.ppPhotoLocProves(stampE, { lat: TROC[0], lng: TROC[1], taken_at: '2026-12-20T10:00:00' }, place) === false);
const stampF = { entity_id: 'icon:fuji', kind: 'attraction', name: 'Mount Fuji', lat: 35.36056, lng: 138.7275, visited_on: day };
place = await W.ppStampPlace(env, stampF);
ok('a photo at Chureito Pagoda proves the Mount Fuji stamp (inside its 20 km)', W.ppPhotoLocProves(stampF, { lat: 35.501, lng: 138.801, taken_at: day }, place) === true);
ok('a photo in Tokyo (95 km) does not', W.ppPhotoLocProves(stampF, { lat: 35.6896, lng: 139.6917, taken_at: day }, place) === false);
ok('a visit stamp is not one of our rows: 400 m as before', (await W.ppStampPlace(env, { entity_id: 'visit:paris:eiffel-tower:2026-12-30' })) === null);
// inside only: the Empire State Building keeps its walls, whatever the row says
const stampN = { entity_id: 'icon:esb', kind: 'attraction', name: 'Empire State Building', lat: 40.748433, lng: -73.985656, visited_on: day };
place = { radius: 5000, spots: [{ kind: 'view', name: 'Top of the Rock', lat: 40.7593, lng: -73.9794, reach_m: 300, cover_m: 300, ring: null }] };
ok('inside-only: a photo from Top of the Rock never proves the Empire State Building', W.ppPhotoLocProves(stampN, { lat: 40.7593, lng: -73.9794, taken_at: day }, place) === false);
ok('inside-only: a photo from the sidewalk 60 m away does not either', W.ppPhotoLocProves(stampN, { lat: 40.7490, lng: -73.9850, taken_at: day }, place) === false);
ok('inside-only: a photo from inside the building does', W.ppPhotoLocProves(stampN, { lat: 40.74844, lng: -73.98566, taken_at: day }, place) === true);

// ---- 8. what the stamp keeps
ok('the stamp keeps only the kind of spot, never its name', JSON.stringify(W.ppPresence('on_site', 120, 12, { shape: null }, spotT)) === JSON.stringify({ zone: 'on_site', d: '<150', acc: '<20', src: 'view' }));
ok('with no spot: as before', W.ppPresence('on_site', 120, 12, { shape: null }).src === 'circle');
console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED');
process.exit(fails ? 1 : 0);
