#!/usr/bin/env python3
"""For each landmark: is each viewing spot inside our reach today, measured from OUR point?"""
import json, math, sys, collections
M = json.load(open('matched.json')); co = json.load(open('coords.json'))
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
PICK = {'Kilimanjaro': 'icon:Q328922', 'Victoria Harbour skyline': None, 'Mount Everest': None}
NATURAL = {'Matterhorn', 'Victoria Falls', 'Table Mountain', 'Kilimanjaro', 'Mount Everest', 'Mount Fuji', 'Ha Long Bay', 'Mount Agung from Lempuyang', 'Boracay White Beach', 'El Nido', 'Chocolate Hills', 'Mayon', 'Taal Volcano', 'Uluru', 'Twelve Apostles', 'Milford Sound', 'Grand Canyon', 'Horseshoe Bend', 'Monument Valley', 'Niagara Falls', 'Old Faithful', 'Yosemite Tunnel View', 'Half Dome', 'Sugarloaf', 'Iguazú Falls', 'Salar de Uyuni', 'Santorini (Oia)', 'Victoria Peak'}
res = []; drift = []
for o in M:
    lm = o['landmark']
    row = None
    if lm in PICK:
        row = next((c for c in o['cands'] if c['id'] == PICK[lm]), None) if PICK[lm] else None
    elif o['cands']: row = o['cands'][0]
    for p in o['pairs']:
        a = co[p['links'][0][1]]; b = co[p['links'][1][1]]
        d_note = p['m'] / 1000; d_src = km(a['lat'], a['lng'], b['lat'], b['lng'])
        drift.append((abs(d_src - d_note), lm, p['to'], d_note, d_src))
        d_ours = km(row['lat'], row['lng'], b['lat'], b['lng']) if row else None
        res.append({'landmark': lm, 'natural': lm in NATURAL, 'row': row, 'spot': p['to'], 'from': p['from'], 'role': p['role'], 'd_note_km': d_note, 'd_src_km': round(d_src, 3), 'd_ours_km': None if d_ours is None else round(d_ours, 3), 'inside': None if d_ours is None else d_ours * 1000 <= row['reach'], 'lat': b['lat'], 'lng': b['lng'], 'src': p['links'][1][1], 'osm_name': b.get('name'), 'tags': b.get('tags')})
json.dump(res, open('analysed.json', 'w'), ensure_ascii=False, indent=0)
drift.sort(reverse=True)
print('largest gaps between the notes\' distance and the distance recomputed from the fetched positions (km):')
for g, lm, to, dn, ds in drift[:10]: print(f'   {g:6.2f}  {lm[:24]:24} {to[:36]:36} notes {dn:.2f}  recomputed {ds:.2f}')
import statistics
rel = [abs(ds - dn) / max(dn, 0.05) for g, lm, to, dn, ds in drift]
print('median relative gap', round(statistics.median(rel), 3), '| pairs within 10%:', sum(1 for x in rel if x <= 0.1), 'of', len(rel))
for nat in (False, True):
    cv = [r for r in res if r['role'] == 'classic viewpoint' and r['natural'] == nat and r['row']]
    print(('NATURAL' if nat else 'BUILT'), 'classic viewpoints with a row of ours:', len(cv), '| inside our reach today:', sum(1 for r in cv if r['inside']), '| refused today:', sum(1 for r in cv if not r['inside']))
print()
print('NATURAL WONDERS — reach today, and each spot from OUR point')
cur = None
for r in res:
    if not r['natural']: continue
    if r['landmark'] != cur:
        cur = r['landmark']; row = r['row']
        print(f"\n{cur}  ->  {row['name'] + ' [' + row['id'] + '] reach ' + str(int(row['reach'])) + ' m' if row else 'NO ROW OF OURS'}")
    print(f"     {r['role'][:22]:22} {r['spot'][:44]:44} {'' if r['d_ours_km'] is None else format(r['d_ours_km'], '6.2f') + ' km'}  {'' if r['inside'] is None else ('inside' if r['inside'] else 'REFUSED')}   (from: {r['from'][:30]})")
