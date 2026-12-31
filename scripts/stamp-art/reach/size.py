#!/usr/bin/env python3
"""The real size of each place that carries a park's 6 km reach: the same-named feature on OpenStreetMap nearest our
point, its kind and how far it runs. One request a second; resumes.   python3 size.py <rows.json> <out.jsonl>"""
import json, math, re, sys, time, unicodedata, urllib.parse, urllib.request
rows = json.load(open(sys.argv[1])); out = sys.argv[2]
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
norm = lambda t: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', str(t or '')).encode('ascii', 'ignore').decode().lower()).strip()
done = set()
try:
    for l in open(out): done.add(json.loads(l)['id'])
except FileNotFoundError: pass
n = 0
with open(out, 'a') as fo:
    for r in rows:
        if r['id'] in done: continue
        lat, lng = float(r['lat']), float(r['lng']); d = 0.25
        q = urllib.parse.urlencode({'q': r['name'], 'format': 'jsonv2', 'limit': 6, 'accept-language': 'en', 'viewbox': f'{lng-d},{lat+d},{lng+d},{lat-d}', 'bounded': 1})
        res, err = [], None
        for attempt in range(3):
            try:
                res = json.load(urllib.request.urlopen(urllib.request.Request('https://nominatim.openstreetmap.org/search?' + q, headers={'User-Agent': UA}), timeout=25)); err = None; break
            except Exception as e:
                err = str(e)[:80]; time.sleep(4 + 6 * attempt)
        best = None; want = norm(r['name'])
        for x in res:
            nm = norm(x.get('name') or x.get('display_name', '').split(',')[0])
            if not nm or not (nm == want or (len(nm) >= 6 and nm in want) or (len(want) >= 6 and want in nm)): continue
            try: s, nth, w, e = [float(v) for v in x['boundingbox']]
            except Exception: continue
            ins = s <= lat <= nth and w <= lng <= e
            dist = 0.0 if ins else min(km(lat, lng, min(max(lat, s), nth), min(max(lng, w), e)), 1e9)
            half = km(s, w, nth, e) / 2
            cand = {'cls': f"{x.get('category')}/{x.get('type')}", 'osm': x.get('display_name', '')[:70], 'half_km': round(half, 3), 'dist_km': round(dist, 3), 'exact': nm == want}
            key = (not cand['exact'], dist > 1.0, -half)   # the same name first, then at our point, then the largest such shape
            if best is None or key < best[0]: best = (key, cand)
        fo.write(json.dumps({'id': r['id'], 'name': r['name'], 'city': r.get('city'), 'country': r.get('country'), 'category': r.get('category'), 'fp': r.get('fp'), 'lat': lat, 'lng': lng, 'found': best[1] if best else None, 'n_results': len(res), 'err': err}, ensure_ascii=False) + '\n'); fo.flush()
        n += 1
        if n % 50 == 0: print(n, 'looked up', flush=True)
        time.sleep(1.1)
print('finished', n, flush=True)
