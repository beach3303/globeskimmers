#!/usr/bin/env python3
"""The outlines file: each drawn wide place's own outline (and the outline of the town that carries its name) as stampable
spots, from the shapes fetched from OpenStreetMap (outline2-drawn.jsonl). Only a same-named shape that sits at our own point
is taken.   python3 build_outlines.py outline2-drawn.jsonl <out.sql> <record.json>"""
import json, math, sys, collections
src, out_sql, out_rec = sys.argv[1:4]
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
def inside(ring, lat, lng):
    ins = False; n = len(ring); j = n - 1
    for i in range(n):
        yi, xi = ring[i]; yj, xj = ring[j]
        if (yi > lat) != (yj > lat) and lng < (xj - xi) * (lat - yi) / (yj - yi) + xi: ins = not ins
        j = i
    return ins
def m_to_ring(ring, lat, lng):
    if inside(ring, lat, lng): return 0.0
    ky = 110574.0; kx = 111320.0 * math.cos(lat * math.pi / 180); best = 1e18; n = len(ring)
    for i in range(n):
        a = ring[i]; b = ring[(i + 1) % n]
        ax, ay = (a[1] - lng) * kx, (a[0] - lat) * ky; bx, by = (b[1] - lng) * kx, (b[0] - lat) * ky
        dx, dy = bx - ax, by - ay; l2 = dx * dx + dy * dy
        t = max(0.0, min(1.0, -(ax * dx + ay * dy) / l2)) if l2 else 0.0
        best = min(best, math.hypot(ax + t * dx, ay + t * dy))
    return best
TOWN = {'boundary/administrative', 'boundary/census', 'place/city', 'place/town', 'place/village', 'place/hamlet', 'place/suburb', 'place/municipality', 'place/neighbourhood', 'place/quarter', 'place/borough'}
# what a place of each kind may be drawn as (its own outline); anything else of the same name that is a town is its town
OWN = {'lake': {'water/', 'natural/water', 'natural/bay', 'landuse/reservoir', 'natural/wetland'},
       'park': {'boundary/national_park', 'boundary/protected_area', 'leisure/nature_reserve', 'leisure/park', 'landuse/forest', 'natural/wood', 'leisure/garden', 'tourism/theme_park', 'tourism/zoo', 'tourism/attraction'},
       'island': {'place/island', 'place/islet', 'place/archipelago', 'boundary/administrative', 'boundary/protected_area', 'boundary/national_park', 'leisure/nature_reserve'},
       'valley': {'natural/', 'boundary/protected_area', 'boundary/national_park', 'leisure/nature_reserve', 'landuse/forest', 'place/region', 'place/locality'},
       'mountain': {'natural/', 'boundary/protected_area', 'boundary/national_park', 'leisure/nature_reserve', 'landuse/winter_sports'},
       'falls': {'waterway/', 'natural/', 'tourism/attraction', 'boundary/protected_area', 'leisure/park', 'leisure/nature_reserve'},
       'beach': {'natural/beach', 'natural/bay', 'natural/coastline', 'leisure/beach_resort', 'tourism/attraction', 'natural/sand', 'leisure/park'}}
def is_own(kind, cls): return any(cls == c or (c.endswith('/') and cls.startswith(c)) for c in OWN.get(kind, ()))
BAND, TOWN_BAND = 600, 200   # her 400 m, plus the up to ~170 m by which the thinned outline can sit inside the true one; a town: inside it, plus that coarseness
MAX_COVER_KM = 160
MAX_TOWN_KM = 30    # a town, not a county: Puerto Peñasco's municipality runs 78 km, Les Sables-d'Olonne's district 63 km
spots = []; rec = []; skipped = collections.Counter()
import itertools
for line in itertools.chain(*[open(f) for f in src.split(',')]):
    r = json.loads(line)
    if not r.get('same'): skipped['no same-named outline'] += 1; continue
    lat, lng = float(r['lat']), float(r['lng']); kind = r['kind']; took = []
    for s in r['same']:
        cls = s['cls']; rings = [g for g in s['rings'] if len(g) >= 4]
        if not rings: continue
        own = is_own(kind, cls); town = (cls in TOWN) and not (kind == 'island' and own)
        if not own and not town: skipped['a kind of shape we do not take: ' + cls] += 1; continue
        d = min(m_to_ring(g, lat, lng) for g in rings)
        pts = [p for g in rings for p in g]
        clat = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2; clng = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
        rad = max(km(clat, clng, p[0], p[1]) for p in pts)
        if rad > MAX_COVER_KM: skipped['wider than 160 km'] += 1; continue
        if town and not (own and kind == 'island') and rad > MAX_TOWN_KM: skipped['a town wider than 30 km (a county, not a town)'] += 1; continue
        if own and kind == 'island' and cls.startswith('boundary/administrative') and rad > 60: skipped['an island drawn from a district of several islands'] += 1; continue
        # the shape must be OUR place: our point inside it or at its edge (own), or the town right beside our point
        limit = (max(1500.0, rad * 1000 * 0.15) if not town else max(3000.0, min(8000.0, rad * 1000 * 0.5))) if (own and not town) or town else 0
        if town and own and kind != 'island': town = False   # e.g. a park whose shape is a protected-area boundary
        if d > limit: skipped['not at our point (' + ('town' if town else 'outline') + ')'] += 1; continue
        took.append((('town' if town else 'outline'), cls, s['osm'], rings, d, rad))
    if not took: continue
    n_out, n_town = 0, 50
    for k, cls, osm, rings, d, rad in took:
        for g in rings:
            glat = (min(p[0] for p in g) + max(p[0] for p in g)) / 2; glng = (min(p[1] for p in g) + max(p[1] for p in g)) / 2
            grad = max(km(glat, glng, p[0], p[1]) for p in g) * 1000
            band = TOWN_BAND if k == 'town' else BAND
            if k == 'outline':
                n_out += 1; n = n_out
                if n > 49: continue
            else:
                n_town += 1; n = n_town
                if n > 99: continue
            name = None if k == 'outline' else osm.split(',')[0].strip()
            spots.append({'place_id': r['id'], 'n': n, 'kind': k, 'name': name, 'lat': round(glat, 5), 'lng': round(glng, 5), 'reach_m': band, 'cover_m': int(math.ceil(grad + band + 50)), 'ring': g, 'src': ('osm:' + cls)[:60]})
        rec.append({'id': r['id'], 'name': r['name'], 'country': r['country'], 'kind': kind, 'as': k, 'cls': cls, 'osm': osm, 'rings': len(rings), 'points': sum(len(g) for g in rings), 'our_point_m_from_it': round(d), 'radius_km': round(rad, 2)})
q = lambda s: 'NULL' if s is None else "'" + str(s).replace("'", "''") + "'"
ids = sorted({s['place_id'] for s in spots})
L = ['-- Each drawn wide place gets its real outline, and the outline of the town that carries its name, as stampable spots.',
     '-- Founder, 2026-12-30: "stampable on the outside radius of it that surrounds the entire place … 400 m outside … if it\'s a weird',
     '-- shape it should cover on the outside of the entire place"; "some of the cities might be called Big Bear Lake also … people',
     '-- should stamp if they were inside the city". Shapes are OpenStreetMap\'s, fetched 2026-12-30 for the 2,092 drawn wide places',
     '-- (lakes, parks, islands, valleys, mountains, falls, beaches); a shape is taken only when it carries the place\'s own name AND',
     '-- our own point sits in it or at its edge. An outline counts 600 m outside its ring: her 400 m, plus the up to 170 m by which a',
     '-- thinned outline can sit inside the true shore. A town counts inside its boundary (200 m for the same coarseness).',
     '-- A place keeps its own circle too: this only ever adds ground. Rows 1-49 are outlines, 51-99 towns; the file replaces its own.',
     '-- Needs the server change of 2026-12-30 (0d1dc2e9) live; harmless before.',
     '-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-stamp-spots-outlines-2026-12-30.sql',
     '-- Check: python3 scripts/stamp-art/pin-audit/verify_spots.py scripts/stamp-art/d1-stamp-spots-outlines-2026-12-30.sql',
     "CREATE TABLE IF NOT EXISTS stamp_spots (place_id TEXT NOT NULL, n INTEGER NOT NULL, kind TEXT NOT NULL, name TEXT, lat REAL NOT NULL, lng REAL NOT NULL, reach_m INTEGER NOT NULL, cover_m INTEGER NOT NULL, ring TEXT, src TEXT, PRIMARY KEY (place_id, n));"]
for i in range(0, len(ids), 40): L.append('DELETE FROM stamp_spots WHERE n < 101 AND place_id IN (' + ','.join(q(x) for x in ids[i:i + 40]) + ');')
for s in spots:
    L.append(f"INSERT OR REPLACE INTO stamp_spots (place_id, n, kind, name, lat, lng, reach_m, cover_m, ring, src) VALUES ({q(s['place_id'])}, {s['n']}, '{s['kind']}', {q(s['name'])}, {s['lat']}, {s['lng']}, {s['reach_m']}, {s['cover_m']}, {q(json.dumps(s['ring'], separators=(',', ':')))}, {q(s['src'])});")
open(out_sql, 'w').write('\n'.join(L) + '\n')
json.dump(rec, open(out_rec, 'w'), ensure_ascii=False, indent=0)
print(len(spots), 'spot rows for', len(ids), 'places |', collections.Counter(s['kind'] for s in spots))
print('places by kind:', collections.Counter(x['kind'] + ':' + x['as'] for x in rec))
print('left out:', dict(skipped.most_common(12)))
print('widest:', sorted(((x['radius_km'], x['name'], x['as']) for x in rec), reverse=True)[:8])
print('farthest from our point:', sorted(((x['our_point_m_from_it'], x['name'], x['as'], x['radius_km']) for x in rec), reverse=True)[:10])
for x in rec:
    if x['name'] in ('Big Bear Lake', 'Lake Como', 'Lake Tahoe', 'Yosemite National Park', 'Boracay', 'Central Park', 'Lake Louise', 'Banff National Park'): print('  ', x)
import os; print(round(os.path.getsize(out_sql) / 1e6, 2), 'MB')
