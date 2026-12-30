#!/usr/bin/env python3
"""Each landmark in the notes against our own stamp list: our row, its reach today, and how far each viewing spot is from OUR point."""
import json, math, re, unicodedata, collections
pairs = json.load(open('pairs.json')); co = json.load(open('coords.json'))
rows = [r for r in json.load(open('../count/rows.json')) if r.get('lat') is not None and (not r.get('class_ban') or str(r['class_ban']).startswith('review:'))]
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
def norm(t):
    t = unicodedata.normalize('NFKD', str(t or '')).encode('ascii', 'ignore').decode().lower()
    t = re.sub(r'\(.*?\)', ' ', t); t = re.sub(r"[^a-z0-9]+", ' ', t)
    return ' '.join(w for w in t.split() if w not in ('the', 'of', 'de', 'la', 'le', 'el', 'and', 'mount', 'mt', 'volcano', 'national', 'park'))
FP = [(r'national_park|national_forest|nature_reserve|wildlife_refuge', 6000), (r'ski_resort|state_park|regional_park|botanical_garden|arboretum', 2500), (r'beach|lake|waterfall|mountain|natural_feature|island', 1800), (r'theme_park|amusement_park|water_park|resort_world', 900), (r'airport|international_airport', 2500), (r'university|college|campus|fairground|convention_center', 800), (r'zoo|aquarium|safari|golf_course|cemetery|historical_park|archaeolog', 600), (r'(?:^|[^a-z])(?:park|garden|viewpoint)(?![a-z])', 600), (r'stadium|arena|race_track|marina|pier|market|bazaar|souk', 400), (r'shopping_mall|department_store|casino|monastery|temple_complex', 350)]
def reach(r):
    try:
        e = float(r.get('fp'))
        if e > 0: return e
    except (TypeError, ValueError): pass
    h = str(r.get('category') or '').lower()
    for pat, m in FP:
        if re.search(pat, h): return max(400, m)
    return 400
by = collections.OrderedDict()
for p in pairs: by.setdefault(p['landmark'], []).append(p)
out = []
for lm, ps in by.items():
    # the landmark's own position: the 'from' end of its first pair whose 'from' is not itself a viewing spot of another pair
    anchors = [co[p['links'][0][1]] for p in ps if p['links'][0][1] in co]
    a = anchors[0]
    n = norm(lm); toks = set(n.split())
    cands = []
    for r in rows:
        d = km(a['lat'], a['lng'], float(r['lat']), float(r['lng']))
        if d > 40: continue
        rn = norm(r['name']); rt = set(rn.split())
        if not rt or not toks: continue
        j = len(toks & rt) / len(toks | rt)
        if rn == n: j = 1.5
        elif n and (n in rn or rn in n) and min(len(n), len(rn)) >= 5: j = max(j, 0.8)
        if j >= 0.5: cands.append((j - d / 400, d, r))
    cands.sort(key=lambda x: -x[0])
    out.append({'landmark': lm, 'anchor': a, 'cands': [{'id': r['id'], 'name': r['name'], 'city': r.get('city'), 'lat': float(r['lat']), 'lng': float(r['lng']), 'reach': reach(r), 'fp': r.get('fp'), 'cat': r.get('category'), 'scope': r.get('founder_scope') or r.get('scope'), 'd_anchor_km': round(d, 2), 'score': round(s, 2)} for s, d, r in cands[:4]], 'pairs': ps})
json.dump(out, open('matched.json', 'w'), ensure_ascii=False, indent=0)
nomatch = [o['landmark'] for o in out if not o['cands']]
print(len(out), 'landmarks;', len(out) - len(nomatch), 'matched;', 'no row:', nomatch)
for o in out:
    c = o['cands'][:2]
    print(f"{o['landmark'][:30]:30} -> " + ' || '.join(f"{x['name'][:34]} [{x['id'][:34]}] reach {int(x['reach'])} m, {x['d_anchor_km']} km off" for x in c))
