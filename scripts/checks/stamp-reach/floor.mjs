// The reach of a place: the floor holds for every place; a larger reach of its own wins; inside-only keeps its walls.
import { world, ROOT } from './load.mjs';
import fs from 'node:fs';
const W = world(['haversineMilesLoc', 'ppInPolygon', 'ppMetersToShape', 'PP_REACH_FLOOR_M', 'PP_FOOTPRINTS', 'ppStampRadius', 'PP_SHAPES', 'ppShapeFor']);
let fails = 0; const ok = (n, c, note = '') => { if (!c) fails++; console.log(`${c ? 'PASS' : 'FAIL'}  ${n}${note ? '  — ' + note : ''}`); };
const r = W.ppStampRadius;
ok('a place with no reach of its own and no kind: 400 m', r({}) === 400);
ok('its own reach of 150 m (Burj Khalifa) is lifted to 400 m', r({ footprint_radius_m: 150 }) === 400);
ok('its own reach of 60 m is lifted to 400 m', r({ footprint_radius_m: 60 }) === 400);
ok('its own reach of 300 m on a lake is lifted to the floor, 400 m (its own value is read first, as before)', r({ footprint_radius_m: 300, category: 'lake' }) === 400);
ok('its own reach of 350 m on a temple: 400 m', r({ footprint_radius_m: 350, category: 'temple_complex' }) === 400);
ok('its own reach of 400 m stays 400 m', r({ footprint_radius_m: 400 }) === 400);
ok('its own reach of 6,500 m (Big Bear Lake) wins', r({ footprint_radius_m: 6500, category: 'lake' }) === 6500);
ok('its own reach of 20,000 m (Mount Fuji) wins', r({ footprint_radius_m: 20000 }) === 20000);
ok('no reach of its own, a lake: 1,800 m', r({ category: 'lake' }) === 1800);
ok('no reach of its own, a national park: 6,000 m', r({ category: 'national_park' }) === 6000);
ok('no reach of its own, a mall (350 m by kind): 400 m', r({ category: 'shopping_mall' }) === 400);
ok('a reach of 0 or text is no reach: the kind decides', r({ footprint_radius_m: 0, category: 'stadium' }) === 400 && r({ footprint_radius_m: 'x', category: 'zoo' }) === 600);
const esb = W.ppShapeFor('icon:Q9188', null);
ok('the Empire State Building is still a shape with no band: inside only', esb && esb.inside_only === true && esb.buffer_m === 0);
ok('…a phone on the sidewalk 60 m from its centre is outside its walls', W.ppMetersToShape(esb, 40.7490, -73.9850) > 0);
// the phone's copy says the same
const src = fs.readFileSync(new URL('src/lib/stampRadius.js', ROOT), 'utf8').replace('import { GPS_VERIFY_RADIUS_M } from "@/lib/passport";', 'const GPS_VERIFY_RADIUS_M = 400;').replace('export function', 'function') + '\nglobalThis.__f = stampRadiusFor;';
const vm = await import('node:vm'); const ctx = vm.createContext({ Number, Array, Math, String }); vm.runInContext(src, ctx);
const f = ctx.__f;
const cases = [{}, { footprint_radius_m: 350, category: 'temple_complex' }, { footprint_radius_m: 150 }, { footprint_radius_m: 60 }, { footprint_radius_m: 300, category: 'lake' }, { footprint_radius_m: 6500, category: 'lake' }, { footprint_radius_m: 20000 }, { category: 'lake' }, { category: 'national_park' }, { category: 'shopping_mall' }, { footprint_radius_m: 0, category: 'stadium' }];
ok('the phone and the server give the same reach in all eleven cases', cases.every((c) => f(c) === r(c)), cases.map((c) => `${f(c)}/${r(c)}`).join(' '));
ok('the worker\'s floor and the phone\'s floor are both 400', /export const GPS_VERIFY_RADIUS_M = 400;/.test(fs.readFileSync(new URL('src/lib/passport.js', ROOT), 'utf8')) && W.PP_REACH_FLOOR_M === 400);
console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); process.exit(fails ? 1 : 0);
