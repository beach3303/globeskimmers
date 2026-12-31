#!/usr/bin/env python3
"""The real size of each wide place (a lake, a park, an island, a valley, a mountain, falls, a beach), from OpenStreetMap,
measured from the row's own point: how far its stamp must reach to cover the whole place. One request a second.
  python3 extent.py wide.json out.jsonl [--drawn]      (resumes where it stopped)"""
import json, math, sys, time, urllib.parse, urllib.request
src, out = sys.argv[1], sys.argv[2]
only_drawn = '--drawn' in sys.argv
rows = [r for r in json.load(open(src)) if (r[9] or not only_drawn)]
done = set()
try:
    for line in open(out): done.add(json.loads(line)['id'])
except FileNotFoundError: pass
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
BOX = {'park': 1.6, 'valley': 1.2, 'lake': 1.0, 'island': 1.0, 'mountain': 0.6, 'beach': 0.3, 'falls': 0.3}
GOOD = {'lake': {('natural', 'water'), ('water', 'lake'), ('water', 'reservoir'), ('landuse', 'reservoir'), ('natural', 'bay'), ('place', 'locality')},
        'park': {('boundary', 'national_park'), ('boundary', 'protected_area'), ('leisure', 'nature_reserve'), ('leisure', 'park'), ('landuse', 'forest'), ('natural', 'wood')},
        'island': {('place', 'island'), ('place', 'islet'), ('place', 'archipelago'), ('boundary', 'administrative')},
        'valley': {('natural', 'valley'), ('natural', 'gorge'), ('natural', 'glacier'), ('natural', 'desert'), ('natural', 'sand'), ('natural', 'bay'), ('natural', 'peninsula'), ('natural', 'cape'), ('natural', 'cliff'), ('natural', 'reef'), ('natural', 'wood'), ('landuse', 'forest'), ('natural', 'wetland'), ('boundary', 'protected_area'), ('boundary', 'national_park'), ('natural', 'fjord'), ('natural', 'strait'), ('place', 'region'), ('natural', 'mountain_range'), ('natural', 'heath'), ('natural', 'ridge')},
        'mountain': {('natural', 'peak'), ('natural', 'volcano'), ('natural', 'mountain_range'), ('natural', 'ridge'), ('natural', 'massif'), ('boundary', 'protected_area'), ('boundary', 'national_park')},
        'falls': {('waterway', 'waterfall'), ('natural', 'waterfall'), ('tourism', 'attraction'), ('boundary', 'protected_area'), ('leisure', 'park'), ('leisure', 'nature_reserve')},
        'beach': {('natural', 'beach'), ('natural', 'bay'), ('natural', 'coastline'), ('leisure', 'beach_resort'), ('tourism', 'attraction')}}
n = 0
with open(out, 'a') as fo:
    for rid, name, city, country, lat, lng, cat, fp, kind, drawn, qid in rows:
        if rid in done or lat is None or lng is None: continue
        d = BOX.get(kind, 0.6)
        q = urllib.parse.urlencode({'q': name, 'format': 'jsonv2', 'limit': 4, 'accept-language': 'en', 'viewbox': f'{lng-d},{lat+d},{lng+d},{lat-d}', 'bounded': 1, 'polygon_geojson': 1, 'polygon_threshold': 0.0015})
        res, err = [], None
        for attempt in range(3):
            try:
                req = urllib.request.Request('https://nominatim.openstreetmap.org/search?' + q, headers={'User-Agent': UA})
                res = json.load(urllib.request.urlopen(req, timeout=25)); err = None; break
            except Exception as e:
                err = str(e)[:80]; time.sleep(4 + 6 * attempt)
        best = None
        same = []   # every outlined result that carries the place's own name: the lake AND the town called the same (founder, 2026-12-30)
        norm = lambda t: ' '.join(str(t or '').lower().replace('city of ', '').split())
        def rings_of(r):
            g = r.get('geojson') or {}
            rr = [g['coordinates'][0]] if g.get('type') == 'Polygon' else [poly[0] for poly in g['coordinates']] if g.get('type') == 'MultiPolygon' else []
            o = []
            for ring in sorted(rr, key=len, reverse=True)[:12]:
                step = max(1, len(ring) // 400)
                pts = [[round(p[1], 5), round(p[0], 5)] for p in ring[::step]]
                if len(pts) >= 4: o.append(pts)
            return o
        for r in res:
            if norm((r.get('name') or r.get('display_name', '').split(',')[0])) == norm(name):
                rg = rings_of(r)
                if rg: same.append({'cls': f"{r.get('category') or r.get('class')}/{r.get('type')}", 'osm': r.get('display_name', '')[:70], 'rings': rg})
        for r in res:
            try: s, nth, w, e = [float(x) for x in r['boundingbox']]
            except Exception: continue
            cls = (r.get('category') or r.get('class'), r.get('type'))
            # how far the place runs from OUR point: the farthest corner of its box
            far = max(km(lat, lng, a, b) for a in (s, nth) for b in (w, e))
            span = km(s, w, nth, e)
            inside = (s - 0.02 <= lat <= nth + 0.02) and (w - 0.02 <= lng <= e + 0.02)
            near = min(km(lat, lng, (s + nth) / 2, (w + e) / 2), far)
            score = (2 if cls in GOOD.get(kind, ()) else 0) + (2 if inside else 0) + (1 if near < max(5, span) else 0) + min(1.0, float(r.get('importance') or 0))
            if best is None or score > best['score']:
                best = {'score': round(score, 2), 'cls': '/'.join(str(x) for x in cls), 'osm': r.get('display_name', '')[:70], 'far_km': round(far, 2), 'span_km': round(span, 2), 'inside': inside, 'center_km': round(near, 2), 'box': [s, nth, w, e]}
                # the place's own outline: the outer ring of each part, as [lat, lng] to 5 places, thinned to 400 points a ring
                g = r.get('geojson') or {}
                rings = []
                if g.get('type') == 'Polygon': rings = [g['coordinates'][0]]
                elif g.get('type') == 'MultiPolygon': rings = [poly[0] for poly in g['coordinates']]
                out = []
                for ring in sorted(rings, key=len, reverse=True)[:12]:
                    step = max(1, len(ring) // 400)
                    pts = [[round(p[1], 5), round(p[0], 5)] for p in ring[::step]]
                    if len(pts) >= 4: out.append(pts)
                best['rings'] = out
        fo.write(json.dumps({'id': rid, 'name': name, 'country': country, 'kind': kind, 'fp': fp, 'drawn': drawn, 'lat': lat, 'lng': lng, 'best': best, 'same': same[:3], 'err': err}, ensure_ascii=False) + '\n'); fo.flush()
        n += 1
        if n % 100 == 0: print(n, 'looked up', flush=True)
        time.sleep(1.1)
print('finished', n, flush=True)
