#!/usr/bin/env python3
"""Step 2 of the pin audit: measure every place of a country list against its own town (OpenStreetMap, one look-up a second).
  python3 scripts/stamp-art/pin-audit/towncheck.py <workdir> <rows.json|-> <folder> [<folder> …]
<rows.json> is pull_rows.py's file: a place is measured where its LIVE row sits (art-index id, else the list's row, else the row
the country SQL inserts). Pass - for a country whose SQL has not run: the list's own pin is measured. Flags land in
<workdir>/towncheck.json (resumable); town look-ups are cached in <workdir>/town-cache.json. READ EVERY FLAG BY HAND: a town
that geocodes to a district centroid flags good pins, and a place whose town was not found ('notown') is not measured at all.
Extra country codes for territories: edit EXTRA below (Norway + Svalbard, Finland + Åland, Denmark + Faroe/Greenland)."""
import json, os, glob, time, math, re, sys, urllib.request, urllib.parse
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); S = os.path.join(REPO, 'scripts', 'stamp-art')
UA = {'User-Agent': 'Mozilla/5.0 (compatible; map-lookup/0.1)'}   # never the app's or the founder's name
EXTRA = {'norway': 'no,sj', 'finland': 'fi,ax', 'denmark': 'dk,fo,gl', 'france': 'fr,re,gp,mq,pf,nc,gf'}
WIDE = {'national_park', 'mountain', 'island', 'beach', 'waterfall', 'cave', 'lake', 'viewpoint', 'park', 'nature', 'river', 'desert', 'bay', 'valley', 'canyon', 'forest', 'hike', 'experience', 'route'}
X = sys.argv[1]; os.makedirs(X, exist_ok=True)
snap = {r['id']: r for r in json.load(open(sys.argv[2]))} if sys.argv[2] != '-' else {}
folders = sys.argv[3:]
reg = {v['folder']: k.lower() for k, v in json.load(open(os.path.join(S, 'COUNTRIES.json'))).items()}
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2; return 12742 * math.asin(math.sqrt(x))
def search(q, cc, limit=5):
    u = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'jsonv2', 'limit': limit, 'countrycodes': cc})
    for t in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r: res = json.load(r); time.sleep(1.1); return res
        except Exception: time.sleep(5 + 5 * t)
    return []
tc_p = os.path.join(X, 'town-cache.json'); tc = json.load(open(tc_p)) if os.path.exists(tc_p) else {}
out_p = os.path.join(X, 'towncheck.json'); out = json.load(open(out_p)) if os.path.exists(out_p) else {}
for c in folders:
    cc = EXTRA.get(c) or reg[c]
    ps = json.load(open(sorted(glob.glob(os.path.join(S, c, 'list-*.json')))[-1]))['places']
    ai = os.path.join(S, c, 'art-index.json'); byn = {v['n']: v for v in json.load(open(ai))['files'].values()} if os.path.exists(ai) else {}
    ins = {}
    for f in glob.glob(os.path.join(S, c, 'd1-*.sql')):
        for m in re.finditer(r"INSERT OR IGNORE INTO attractions .*? VALUES \('([^']+)','(?:[^']|'')*','[^']*',(-?[\d.]+),(-?[\d.]+),.*?'stamp_art','([^']+)'", open(f).read()): ins.setdefault(m.group(4), []).append(m.group(1))
    for p in ps:
        w, a = p.get('where'), p.get('area'); k = f'{c}|{w}|{a}'
        if k in tc or not w: continue
        h = search(f'{w}, {a}' if a and a != w else w, cc, 3) or search(w, cc, 3)
        tc[k] = [float(h[0]['lat']), float(h[0]['lon']), h[0].get('addresstype') or h[0].get('type'), h[0].get('display_name', '')[:90]] if h else None
        json.dump(tc, open(tc_p, 'w'), ensure_ascii=False)
    print(c, 'towns done', flush=True)
    for p in ps:
        key = f"{c}:{p['n']}"
        if key in out: continue
        cands = ([byn[p['n']]['id']] if p['n'] in byn else []) + ([p['row']] if p.get('row') else []) + ins.get(p['slug'], []) + (['icon:' + p['qid']] if p.get('qid') else []) + ['icon:' + p['slug']]
        rid = next((i for i in cands if i in snap and snap[i].get('class_ban') != 'duplicate' and snap[i].get('lat') is not None), None)
        retired = [i for i in cands if i in snap and snap[i].get('class_ban') == 'duplicate']
        la, lo, src = (snap[rid]['lat'], snap[rid]['lng'], 'live') if rid else (p.get('lat'), p.get('lng'), 'list:' + str(p.get('pin')))
        if snap and not rid and p['n'] in byn: out[key] = {'name': p['name'], 'art_on_no_live_row': True, 'retired': retired, 'art_id': byn[p['n']]['id']}; json.dump(out, open(out_p, 'w'), ensure_ascii=False, indent=1); print(key, p['name'], '| drawing tied to no live row', retired, flush=True)
        if la is None: continue
        t = tc.get(f"{c}|{p.get('where')}|{p.get('area')}")
        if not t: out[key] = {'name': p['name'], 'notown': True, 'where': p.get('where'), 'area': p.get('area'), 'rid': rid, 'old': [la, lo]}; continue
        R = 60 if (p.get('category') or '') in WIDE else 25; d = km(la, lo, t[0], t[1])
        if d <= R: continue
        hit = None
        for q in (f"{p['name']}, {p.get('where')}", f"{p['name']}, {p.get('area')}", p['name']):
            for h in search(q, cc):
                hla, hlo = float(h['lat']), float(h['lon'])
                if km(hla, hlo, t[0], t[1]) <= R: hit = [round(hla, 5), round(hlo, 5), q, h.get('display_name', '')[:100]]; break
            if hit: break
        out[key] = {'name': p['name'], 'where': p.get('where'), 'area': p.get('area'), 'cat': p.get('category'), 'rid': rid, 'src': src, 'rowname': (snap.get(rid) or {}).get('name'), 'old': [la, lo], 'town': t, 'd': int(d), 'R': R, 'hit': hit}
        json.dump(out, open(out_p, 'w'), ensure_ascii=False, indent=1)
        print(key, p['name'], '|', p.get('where'), '|', int(d), 'km →', hit[:2] if hit else None, flush=True)
json.dump(out, open(out_p, 'w'), ensure_ascii=False, indent=1)
print('done flagged', len(out))
