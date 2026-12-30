#!/usr/bin/env python3
"""OpenStreetMap half of coords.py, on the endpoints that answer today; adds to coords.json."""
import json, re, time, urllib.parse, urllib.request, collections
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
pairs = json.load(open('pairs.json')); got = json.load(open('coords.json'))
urls = collections.OrderedDict()
for p in pairs:
    for _, u in p['links']: urls[u] = None
osm = {'node': [], 'way': [], 'relation': []}
for u in urls:
    m = re.match(r'https://www\.openstreetmap\.org/(node|way|relation)/(\d+)', u)
    if m and u not in got: osm[m.group(1)].append(m.group(2))
q = '[out:json][timeout:120];(' + ''.join(f'{k}(id:{",".join(v)});' for k, v in osm.items() if v) + ');out center tags;'
res = None
for ep in ('https://overpass.openstreetmap.fr/api/interpreter', 'https://overpass.private.coffee/api/interpreter', 'https://overpass-api.de/api/interpreter'):
    try:
        req = urllib.request.Request(ep, data=urllib.parse.urlencode({'data': q}).encode(), headers={'User-Agent': UA, 'Accept': '*/*', 'Content-Type': 'application/x-www-form-urlencoded'})
        res = json.load(urllib.request.urlopen(req, timeout=150)); print('ok', ep); break
    except Exception as e:
        print('overpass', ep, str(e)[:90]); time.sleep(6)
n = 0
for e in (res or {}).get('elements', []):
    la = e.get('lat', (e.get('center') or {}).get('lat')); lo = e.get('lon', (e.get('center') or {}).get('lon'))
    t = e.get('tags') or {}
    if la is not None:
        got[f"https://www.openstreetmap.org/{e['type']}/{e['id']}"] = {'lat': la, 'lng': lo, 'name': t.get('name:en') or t.get('name'), 'tags': {k: v for k, v in t.items() if k in ('tourism', 'natural', 'place', 'leisure', 'historic', 'amenity', 'boundary', 'building', 'water', 'man_made', 'highway', 'waterway')}}; n += 1
print('asked', sum(len(v) for v in osm.values()), 'got', n, '| total with coordinates', len(got), 'of', len(urls))
print('still missing', [u for u in urls if u not in got][:20])
json.dump(got, open('coords.json', 'w'), ensure_ascii=False, indent=0)
