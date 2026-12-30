#!/usr/bin/env python3
"""How big each viewing spot is: the bounding box of every OpenStreetMap way and relation the notes point to."""
import json, re, time, urllib.parse, urllib.request, math
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
co = json.load(open('coords.json'))
osm = {'way': [], 'relation': []}
for u in co:
    m = re.match(r'https://www\.openstreetmap\.org/(way|relation)/(\d+)', u)
    if m: osm[m.group(1)].append(m.group(2))
q = '[out:json][timeout:180];(' + ''.join(f'{k}(id:{",".join(v)});' for k, v in osm.items() if v) + ');out bb;'
res = None
for ep in ('https://overpass.openstreetmap.fr/api/interpreter', 'https://overpass.private.coffee/api/interpreter'):
    try:
        req = urllib.request.Request(ep, data=urllib.parse.urlencode({'data': q}).encode(), headers={'User-Agent': UA, 'Accept': '*/*', 'Content-Type': 'application/x-www-form-urlencoded'})
        res = json.load(urllib.request.urlopen(req, timeout=200)); print('ok', ep); break
    except Exception as e:
        print('overpass', ep, str(e)[:90]); time.sleep(8)
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
n = 0
for e in (res or {}).get('elements', []):
    b = e.get('bounds')
    if not b: continue
    u = f"https://www.openstreetmap.org/{e['type']}/{e['id']}"
    if u in co:
        co[u]['half_m'] = round(km(b['minlat'], b['minlon'], b['maxlat'], b['maxlon']) * 500); n += 1
print('asked', sum(len(v) for v in osm.values()), 'sized', n)
json.dump(co, open('coords.json', 'w'), ensure_ascii=False, indent=0)
