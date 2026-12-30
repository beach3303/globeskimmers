#!/usr/bin/env python3
"""The coordinates of both ends of every pair, fetched again from the sources the notes name (OpenStreetMap objects, Wikipedia pages)."""
import json, re, sys, time, urllib.parse, urllib.request, collections
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
pairs = json.load(open('pairs.json'))
urls = collections.OrderedDict()
for p in pairs:
    for _, u in p['links']: urls[u] = None
print(collections.Counter(urllib.parse.urlparse(u).netloc for u in urls))
def get(url, data=None):
    req = urllib.request.Request(url, data=data, headers={'User-Agent': UA})
    return json.load(urllib.request.urlopen(req, timeout=90))
# OpenStreetMap objects, one Overpass request
osm = {'node': [], 'way': [], 'relation': []}
for u in urls:
    m = re.match(r'https://www\.openstreetmap\.org/(node|way|relation)/(\d+)', u)
    if m: osm[m.group(1)].append(m.group(2))
q = '[out:json][timeout:120];(' + ''.join(f'{k}(id:{",".join(v)});' for k, v in osm.items() if v) + ');out center tags;'
res = None
for ep in ('https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter'):
    try:
        res = get(ep, urllib.parse.urlencode({'data': q}).encode()); break
    except Exception as e:
        print('overpass', ep, str(e)[:80]); time.sleep(5)
got = {}
for e in (res or {}).get('elements', []):
    la = e.get('lat', (e.get('center') or {}).get('lat')); lo = e.get('lon', (e.get('center') or {}).get('lon'))
    if la is not None: got[f"https://www.openstreetmap.org/{e['type']}/{e['id']}"] = {'lat': la, 'lng': lo, 'name': (e.get('tags') or {}).get('name:en') or (e.get('tags') or {}).get('name'), 'tags': {k: v for k, v in (e.get('tags') or {}).items() if k in ('tourism', 'natural', 'place', 'leisure', 'historic', 'amenity', 'boundary', 'building', 'water', 'man_made', 'highway', 'waterway')}}
print('osm asked', sum(len(v) for v in osm.values()), 'got', len(got))
# Wikipedia pages, 50 titles a request, per language
wiki = collections.defaultdict(list)
for u in urls:
    m = re.match(r'https://([a-z\-]+)\.wikipedia\.org/wiki/([^#?]+)', u)
    if m: wiki[m.group(1)].append((urllib.parse.unquote(m.group(2)), u))
for lang, items in wiki.items():
    for i in range(0, len(items), 40):
        chunk = items[i:i + 40]
        api = f'https://{lang}.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'prop': 'coordinates', 'coprimary': 'primary', 'colimit': 'max', 'redirects': 1, 'format': 'json', 'titles': '|'.join(t for t, _ in chunk)})
        try: d = get(api)
        except Exception as e: print('wiki', str(e)[:80]); continue
        q = d.get('query', {})
        norm = {n['from']: n['to'] for n in q.get('normalized', [])}; red = {r['from']: r['to'] for r in q.get('redirects', [])}
        by = {pg['title']: pg for pg in q.get('pages', {}).values()}
        for t, u in chunk:
            t2 = norm.get(t.replace('_', ' '), t.replace('_', ' ')); t2 = norm.get(t, t2); t3 = red.get(t2, t2)
            pg = by.get(t3)
            c = (pg or {}).get('coordinates')
            if c: got[u] = {'lat': c[0]['lat'], 'lng': c[0]['lon'], 'name': t3, 'tags': {'wiki': lang}}
        time.sleep(1)
print('urls', len(urls), 'with coordinates', len(got))
missing = [u for u in urls if u not in got]
print('missing', len(missing)); [print('  ', u) for u in missing[:40]]
json.dump(got, open('coords.json', 'w'), ensure_ascii=False, indent=0)
