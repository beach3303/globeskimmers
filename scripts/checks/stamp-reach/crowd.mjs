// A crowded city: the place a member is standing in is always in the answer (founder, 2026-12-30: leniency; found the same day,
// when Washington Square Park was not offered at its own arch). The handler and the photo look-up are lifted from the worker
// as written and run against a stand-in database.
import vm from 'node:vm';
import { lift, d1, kv } from './load.mjs';
const stubs = `
const jsonResponse = (o, status = 200) => ({ status, body: o });
const destTempsF = async () => [null];
const filmsForAttractions = async () => new Map();
const seedCityNow = async () => {};
const ppTravelers = async () => ({});
`;
const names = ['haversineMilesLoc', 'ppInPolygon', 'ppMetersToShape', 'ppSpotMeters', 'ppSpotBest', 'PP_REACH_FLOOR_M', 'PP_FOOTPRINTS', 'ppStampRadius', 'ppBigReach', 'ppCoveringIds', 'ppSpotsOf', 'ppSpotIndex', 'ppSpotCover', 'ppPlacesNear', 'handleAttractionsNearby'];
const ctx = vm.createContext({ console: { ...console, error: () => {} }, Math, JSON, Number, String, Array, Map, Set, Date, Promise, Object });
vm.runInContext(stubs + lift(names) + '\nglobalThis.__x = { handle: handleAttractionsNearby, ppPlacesNear, ppStampRadius, haversineMilesLoc };', ctx);
const { handle, ppPlacesNear, ppStampRadius, haversineMilesLoc } = ctx.__x;
let fails = 0;
const ok = (name, cond, note = '') => { if (!cond) fails++; console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}${note ? '  — ' + note : ''}`); };
const COLS = `id TEXT PRIMARY KEY, name TEXT, category TEXT, lat REAL, lng REAL, city TEXT, country TEXT, description TEXT, why_visit TEXT, typical_minutes INTEGER, photo_url TEXT, rating REAL, is_marquee INTEGER, free_to_visit INTEGER, website TEXT, ticket_price TEXT, ticket_url TEXT, parking_text TEXT, popularity INTEGER, footprint_radius_m INTEGER, parent_id TEXT, tier TEXT, qid TEXT, class_ban TEXT, scope TEXT, founder_scope TEXT, secret_from TEXT, secret_until TEXT`;
const mv = (lat, lng, n, e) => [lat + n / 110574, lng + e / (111320 * Math.cos(lat * Math.PI / 180))];
const P = [40.7312, -73.9971];   // the phone: under the arch of a park in a crowded city
const row = (id, name, cat, at, o = {}) => `INSERT INTO attractions (id, name, category, lat, lng, city, country, footprint_radius_m, tier, scope, class_ban, is_marquee, popularity) VALUES ('${id}', '${name}', '${cat}', ${at[0]}, ${at[1]}, 'x', 'y', ${o.fp ?? 'NULL'}, '${o.tier || 'page'}', '${o.scope || 'regional'}', ${o.ban ? `'${o.ban}'` : 'NULL'}, ${o.marquee ? 1 : 0}, ${o.pop ?? 'NULL'});`;
// thirty famous places on a ring 900 to 1,900 m out: none of their circles holds the phone
const famous = Array.from({ length: 30 }, (_, i) => { const a = i * 12 * Math.PI / 180, d = 900 + (i % 6) * 200; return row(`famous:${i}`, `Famous ${i}`, 'landmark', mv(P[0], P[1], d * Math.cos(a), d * Math.sin(a)), { marquee: 1, pop: 2000000 - i, scope: 'world' }); });
const SETUP = `CREATE TABLE attractions (${COLS});
${famous.join('\n')}
${row('park', 'The Park', 'park', mv(P[0], P[1], -50, 0))}
${row('arch', 'The Arch', 'landmark', mv(P[0], P[1], 160, 0))}
${row('statue', 'A Statue', 'landmark', mv(P[0], P[1], 0, 450))}
${row('garden', 'A Wide Garden', 'landmark', mv(P[0], P[1], -1500, 0), { fp: 1800 })}
${row('retired', 'A Retired Double', 'park', P, { ban: 'duplicate' })}
${row('cafe', 'A Local Cafe', 'landmark', P, { scope: 'local' })}
${row('secret', 'A Secret', 'landmark', mv(P[0], P[1], 30, 30), { tier: 'secret', scope: 'local' })}`;
const ask = async (env, at, extra = {}) => (await handle({ json: async () => ({ latitude: at[0], longitude: at[1], radiusKm: 2, limit: 12, includeSecrets: true, stampsOnly: true, covering: true, ...extra }) }, env, null)).body.attractions;
// what the app keeps: a row whose own circle holds the phone (stampRadiusFor is this same rule: floor.mjs), nearest first
const offered = (a) => a.filter((x) => x.covers || x.distanceKm * 1000 <= ppStampRadius(x)).sort((x, y) => x.distanceKm - y.distanceKm).map((x) => x.id);

let env = { ATTRACTIONS_DB: d1(SETUP), GLOBESKIMMERS_KV: kv() };
let a = await ask(env, P);
const has = (id) => a.some((x) => x.id === id);
ok('under the arch: the park the member stands in is in the answer, though thirty places near it are more famous', has('park'));
ok('…and so is the arch, 160 m away', has('arch'));
ok('…and the wide garden 1.5 km away, whose own 1.8 km circle holds the phone', has('garden'));
ok('…and the secret stamp hidden there', has('secret'));
ok('a statue 450 m away, whose 400 m circle does not hold the phone, is not added', !has('statue'));
ok('a retired double of the park is never in the answer', !has('retired'));
ok('a place that is not stamp-worthy is never in the answer', !has('cafe'));
ok('the twelve most famous places of the box are still there, as before', a.filter((x) => x.id.startsWith('famous:')).length === 12, `${a.filter((x) => x.id.startsWith('famous:')).length}`);
ok('the app offers what holds the phone, nearest first: the secret, the park, the arch, the garden', JSON.stringify(offered(a)) === JSON.stringify(['secret', 'park', 'arch', 'garden']), JSON.stringify(offered(a)));
ok('none of them is marked "covers": each is inside its own circle', !a.some((x) => ['park', 'arch', 'garden', 'secret'].includes(x.id) && x.covers));
a = await ask(env, P, { covering: false });
ok('a caller that does not ask (browsing) gets the twelve most famous only, as before', a.length === 12 && a.every((x) => x.id.startsWith('famous:')), `${a.length} rows`);
a = await ask(env, mv(P[0], P[1], 0, 450));
ok('standing at the statue: now the statue is offered', offered(a).includes('statue'), JSON.stringify(offered(a)));
a = await ask(env, mv(P[0], P[1], 5000, 0));
ok('5 km away: none of them', !a.some((x) => ['park', 'arch', 'statue', 'garden', 'secret'].includes(x.id)));

// sixty small places round one point (the Roman Forum holds 71): the nearest forty ride along
const many = Array.from({ length: 60 }, (_, i) => row(`small:${i}`, `Small ${i}`, 'landmark', mv(P[0], P[1], 5 + i * 6, 0)));
env = { ATTRACTIONS_DB: d1(`CREATE TABLE attractions (${COLS});\n${famous.join('\n')}\n${many.join('\n')}`), GLOBESKIMMERS_KV: kv() };
a = await ask(env, P);
const small = a.filter((x) => x.id.startsWith('small:')).map((x) => +x.id.split(':')[1]).sort((x, y) => x - y);
ok('sixty places hold the phone: the nearest forty ride along', small.length === 40 && small[0] === 0 && small[39] === 39, `${small.length}, from ${small[0]} to ${small[small.length - 1]}`);

// a box as crowded as the middle of Rome: 400 famous places within 2 km, and the place the member stands in
const rome = Array.from({ length: 400 }, (_, i) => { const a2 = i * 0.9 * Math.PI / 180, d = 700 + (i % 13) * 100; return row(`rome:${i}`, `Rome ${i}`, 'landmark', mv(P[0], P[1], d * Math.cos(a2), d * Math.sin(a2)), { marquee: 1, pop: 3000000 - i, scope: 'world' }); });
env = { ATTRACTIONS_DB: d1(`CREATE TABLE attractions (${COLS});\n${rome.join('\n')}\n${row('fountain', 'A Small Fountain', 'landmark', mv(P[0], P[1], 20, 0))}`), GLOBESKIMMERS_KV: kv() };
a = await ask(env, P);
ok('400 famous places within 2 km: the small fountain at the member\'s feet is offered first', offered(a)[0] === 'fountain', JSON.stringify(offered(a).slice(0, 3)));

// a photo: the place it was taken at is measured however many places surround it (the look-up used to stop at 200, in no order)
let near = await ppPlacesNear(env, ...mv(P[0], P[1], 20, 0));
ok('a photo taken at the fountain, with 400 places around it, is offered the fountain', near.some((p) => p.id === 'fountain'), JSON.stringify(near.map((p) => `${p.name} ${p.meters} m`)));
console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); process.exit(fails ? 1 : 0);
