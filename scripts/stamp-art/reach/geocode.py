#!/usr/bin/env python3
"""A handful of named places looked up on OpenStreetMap (one a second): name, position, kind."""
import json, sys, time, urllib.parse, urllib.request
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
out = {}
for q in sys.argv[1:]:
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'jsonv2', 'limit': 2, 'accept-language': 'en'})
    try:
        res = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=25))
    except Exception as e:
        res = []; print(q, 'ERR', str(e)[:60])
    for r in res[:2]:
        print(f"{q[:38]:38} -> {float(r['lat']):.5f},{float(r['lon']):.5f}  {r.get('category')}/{r.get('type')}  {r.get('display_name','')[:70]}")
    time.sleep(1.2)
