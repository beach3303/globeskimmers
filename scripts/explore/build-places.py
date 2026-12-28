#!/usr/bin/env python3
"""Builds site/explore/data/places.json — every place on the globe — from the repo's own stamp lists (the world icon list,
the Philippine and China manifests/indexes, the US list) and the latest attractions snapshots, with Wikidata facts cached in
scripts/explore/wd-cache.json. Founder 2026-12-16: "ensure that everything we do, all the art that we do, are in the globe."
Run after every reviewed art upload:   python3 scripts/explore/build-places.py
Then `python3 scripts/stamp-art/manifest.py verify <series>` checks every drawn stamp is on it. The site Action ships site/** on push.
"""
import json, sys, os, time, urllib.request, urllib.parse, collections
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); S=os.path.join(REPO,'scripts','explore')
J=lambda p: json.load(open(os.path.join(REPO,p)))
def byid(rows): return {r['id']: r for r in rows}
cn_db=byid(J('scripts/stamp-art/china/db-cn-2026-12-16.json')); ph_db=byid(J('scripts/stamp-art/philippines/db-ph-2026-12-16.json')); us_db=byid(J('scripts/stamp-art/united-states/db-us-2026-11-22.json'))
import re as _re
# Rows still waiting in SQL files the founder has not run yet count as rows, so a drawn stamp is on the globe the day its art lands.
for _f in ('scripts/stamp-art/philippines/d1-ph-new-3.sql','scripts/stamp-art/china/d1-vintage-new-8.sql','scripts/stamp-art/d1-audit-fixes-2026-12-16.sql'):
    _p=os.path.join(REPO,_f)
    if not os.path.exists(_p): continue
    for _m in _re.finditer(r"INSERT OR IGNORE INTO attractions \(id,name,category,lat,lng,city,country[^)]*\) VALUES \('([^']+)','((?:[^']|'')*)','([^']*)',(-?[\d.]+),(-?[\d.]+),'([^']*)','([^']*)'", open(_p).read()):
        _r={'id':_m.group(1),'name':_m.group(2).replace("''","'"),'category':_m.group(3),'lat':float(_m.group(4)),'lng':float(_m.group(5)),'city':_m.group(6),'country':_m.group(7),'qid':None,'scope':'regional','founder_scope':'regional','pending':_f.split('/')[-1]}
        (ph_db if _r['country']=='Philippines' else cn_db).setdefault(_r['id'], _r)
cn_idx=J('scripts/stamp-art/china/cn-art-index.json'); ph_idx=J('scripts/stamp-art/philippines/ph-art-index.json')
world=J('scripts/stamp-art/art-matches.json')['places']; us_list=J('scripts/stamp-art/united-states/list-2026-11-22.json')
qid_of=lambda i: (i or '').split(':')[1] if i and ':' in i and (i.split(':')[1].startswith('Q')) else None
places=[]; seen_ids=set(); seen_slugs=set()
# 1. The first thousand (world icon list) — sacred, first, never duplicated.
for p in world:
    ids=[i for i in (p.get('same') or [])]; rid=next((i for i in ids if i in cn_db or i in ph_db or i in us_db), ids[0] if ids else None)
    row=(cn_db.get(rid) or ph_db.get(rid) or us_db.get(rid)) if rid else None
    rec={'s':p['art'],'n':p['name'],'city':p.get('city') or (row or {}).get('city') or '','cc':p['cc'],'r':p['n'],'ser':'world','id':rid,'q':qid_of(rid) or (row or {}).get('qid'),
         'c':(row or {}).get('category') or '', 'live':bool(p.get('live')), 'art':True}
    if row and row.get('lat') is not None: rec['la']=round(row['lat'],4); rec['lo']=round(row['lng'],4)
    places.append(rec); seen_ids.update(ids); seen_slugs.add(p['art'])
# 2. China and the Philippines series (promote, never duplicate, a first-thousand row).
for ser,idx,db,cc in (('cn',cn_idx,cn_db,'CN'),('ph',ph_idx,ph_db,'PH')):
    for slug,m in idx.items():
        rid=m['id']; row=db.get(rid)
        # Fold only when it IS the world file (same slug). A series file with its own drawing (Fort Santiago inside
        # Intramuros, the Old Summer Palace, each Great Wall section) is its own stamp and gets its own dot (2026-12-16).
        if slug in seen_slugs:
            for q in places:
                if q['s']==slug:
                    q['also']=ser; q.setdefault('rr',m['n'])
                    # a world entry with no matched row (Siargao) takes the series row, or it would have no dot
                    if not q.get('id') and row and row.get('lat') is not None:
                        q['id']=rid; q['q']=q.get('q') or row.get('qid'); q['la']=round(row['lat'],4); q['lo']=round(row['lng'],4); q['city']=q.get('city') or row.get('city') or ''; q['c']=q.get('c') or row.get('category') or ''
            continue
        if rid in seen_ids:
            twin=next((q['s'] for q in places if q.get('id')==rid), None)
            if twin and slug.startswith(twin): # e.g. zhangjiajie-national-forest-park is the world's zhangjiajie
                for q in places:
                    if q['s']==twin: q['also']=ser; q.setdefault('rr',m['n'])
                continue
        if not row or row.get('lat') is None: continue
        places.append({'s':slug,'n':m['name'],'city':row.get('city') or '','cc':cc,'r':m['n'],'ser':ser,'id':rid,'q':row.get('qid'),'c':row.get('category') or '',
                       'la':round(row['lat'],4),'lo':round(row['lng'],4),'sc':row.get('founder_scope') or row.get('scope') or '','art':True,'live':True})
        seen_ids.add(rid); seen_slugs.add(slug)
# 2b. Every country list the program has saved (scripts/stamp-art/<folder>/list-*.json, new shape): a dot for every place
#     with coordinates — from its database row, or from the pin the list carries before the founder runs the SQL.
import glob as _g
for lp in sorted(_g.glob(os.path.join(REPO,'scripts/stamp-art/*/list-*.json'))):
    try: doc=json.load(open(lp))
    except Exception: continue
    if not isinstance(doc,dict) or 'places' not in doc or doc.get('cc') in ('PH','CN','US'): continue
    newest=sorted(_g.glob(os.path.join(os.path.dirname(lp),'list-*.json')))[-1]
    if lp!=newest: continue
    # the founder's art for this country, once it is on the server (scripts/stamp-art/country-art.py register): list slug → file
    _ai=os.path.join(os.path.dirname(lp),'art-index.json')
    # keyed by list number: two places can share a slug (Korea's two Gatbawi rocks: gatbawi-mokpo, gatbawi-daegu)
    drawn_here={v['n']:f for f,v in json.load(open(_ai))['files'].items()} if os.path.exists(_ai) else {}
    for q in doc['places']:
        # a place with its own art is keyed by its file (national-museum-new-delhi), so a generic slug another country
        # already used (national-museum) cannot drop it from the globe
        if q.get('lat') is None or (drawn_here.get(q['n']) or q['slug']) in seen_slugs: continue
        if q['n'] in drawn_here:
            q=dict(q,drawn=drawn_here[q['n']]); seen_slugs.add(q['drawn'])
        places.append({'s':q['drawn'] if isinstance(q.get('drawn'),str) and q['n'] in drawn_here else q['slug'],'n':q['name'],'city':q.get('where') or '','cc':doc['cc'],'r':q['n'],'ser':doc['cc'].lower(),'id':q.get('row') or ('pending:'+q['slug']),'q':q.get('qid'),'c':q.get('category') or '',
                       'la':round(q['lat'],4),'lo':round(q['lng'],4),'sc':{'World-famous':'world','National favorite':'national','Regional favorite':'regional'}.get(q['tier'],''),'art':bool(q.get('drawn')),'live':q['status']=='Stampable today','pending':q['status']!='Stampable today'})
        seen_slugs.add(q['slug'])
# 3. United States list (2,825). Pins and rows from the 2026-12-16 list as re-pinned on 2026-12-25 (every pin inside its own
#    state); the 2026-11-22 list still carries the region, kind and visitor counts, matched by list number (both share it). A place
#    with the founder's vintage art is keyed by its file (union-station-los-angeles).
_usai=os.path.join(REPO,'scripts/stamp-art/united-states/art-index.json')
us_art={v['n']:f for f,v in json.load(open(_usai))['files'].items()} if os.path.exists(_usai) else {}
us_old={u['n']:u for u in us_list}
us_new=json.load(open(os.path.join(REPO,'scripts/stamp-art/united-states/list-2026-12-16.json')))['places']
for p in us_new:
    if p.get('lat') is None: continue
    u=us_old.get(p['n'],{}); rid=p.get('row'); slug=us_art.get(p['n']) or p.get('drawn') or p['slug']
    if (rid and rid in seen_ids) or slug in seen_slugs:
        for q in places:
            if (rid and q.get('id')==rid) or q['s']==slug: q['also']='us'; q['st']=u.get('stateName') or p.get('area'); q['reg']=u.get('region') or p.get('region'); q['kind']=u.get('kind'); q['vis']=u.get('visitors') or None
        continue
    places.append({'s':slug,'n':p['name'],'city':p.get('where') or '','cc':'US','r':p['n'],'ser':'us','id':rid or ('pending:'+p['slug']),'q':p.get('qid'),'c':p.get('category') or '',
                   'la':round(p['lat'],4),'lo':round(p['lng'],4),'st':u.get('stateName') or p.get('area'),'reg':u.get('region') or p.get('region'),'kind':u.get('kind'),'vis':u.get('visitors') or None,
                   'art':p['n'] in us_art,'live':p.get('status')=='Stampable today','pending':p.get('status')!='Stampable today'})
    if rid: seen_ids.add(rid)
    seen_slugs.add(slug)
# 3b. Rows that the JSON snapshots predate: take them from the series' own INSERT lines (name, category, lat/lng, city, qid).
import re
sql_rows={}
for f in ['china/d1-china-stamps.sql','china/d1-batch-1-beijing.sql','china/d1-batch-53-tibet.sql','china/d1-vintage-new-8.sql','philippines/d1-philippines-stamps.sql','world/d1-world-rows.sql']:
    try: txt=open(os.path.join(REPO,'scripts/stamp-art',f)).read()
    except Exception as e: print('no',f,e); continue
    for m in re.finditer(r"INSERT OR IGNORE INTO attractions \(id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity\) VALUES \('((?:[^']|'')*)','((?:[^']|'')*)','((?:[^']|'')*)',(-?[\d.]+),(-?[\d.]+),'((?:[^']|'')*)','((?:[^']|'')*)','((?:[^']|'')*)','((?:[^']|'')*)',(?:[^,]*),'[^']*','[^']*','[^']*',(NULL|'(?:[^']|'')*'),(\d+)\)", txt):
        rid,name,cat,lat,lng,city,country,src,slug,qid,pop=m.groups()
        row={'id':rid,'name':name.replace("''","'"),'category':cat,'lat':float(lat),'lng':float(lng),'city':city.replace("''","'"),'country':country,'qid':None if qid=='NULL' else qid.strip("'"),'popularity':int(pop),'slug':slug}
        sql_rows[rid]=row; sql_rows.setdefault('slug:'+slug,row)
print('sql rows', len(sql_rows))
# world rows without coords: by id, then by art slug
for q in places:
    if 'la' in q: continue
    row=sql_rows.get(q.get('id')) or sql_rows.get('slug:'+(q['s'] or ''))
    if row: q['la']=round(row['lat'],4); q['lo']=round(row['lng'],4); q['c']=q.get('c') or row['category']; q['q']=q.get('q') or row['qid']; q['city']=q.get('city') or row['city']
# series entries skipped above because their row was not in the snapshot
have={q['s'] for q in places}
for ser,idx,cc in (('cn',cn_idx,'CN'),('ph',ph_idx,'PH')):
    for slug,m in idx.items():
        if slug in have: continue
        row=sql_rows.get(m['id']) or sql_rows.get('slug:'+slug)
        if not row: continue
        places.append({'s':slug,'n':m['name'],'city':row['city'],'cc':cc,'r':m['n'],'ser':ser,'id':m['id'],'q':row['qid'],'c':row['category'],'la':round(row['lat'],4),'lo':round(row['lng'],4),'sc':'','art':True,'live':True}); have.add(slug)
# 4. Wikidata: coordinates for the world rows that lack them, and facts for everyone with a qid.
cache_p=os.path.join(S,'wd-cache.json'); cache=json.load(open(cache_p)) if os.path.exists(cache_p) else {}
need=[p['q'] for p in places if p.get('q') and not cache.get(p['q'])]
need=list(dict.fromkeys(need)); print('wikidata to fetch:', len(need), 'cached:', len(cache), flush=True)
UA={'User-Agent':'Mozilla/5.0 (compatible; map-prototype-builder/0.1)'}
def fetch(batch):
    url='https://www.wikidata.org/w/api.php?'+urllib.parse.urlencode({'action':'wbgetentities','ids':'|'.join(batch),'props':'claims|descriptions','languages':'en','format':'json'})
    for t in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return json.load(r).get('entities',{})
        except Exception as e:
            wait=20*(t+1) if '429' in str(e) else 3+3*t
            print('retry',t,e,'sleep',wait,flush=True); time.sleep(wait)
    return None
def best(claims,prop):
    cs=[c for c in claims.get(prop,[]) if c.get('mainsnak',{}).get('snaktype')=='value']
    if not cs: return None
    pref=[c for c in cs if c.get('rank')=='preferred']; return (pref or cs)[0]
def year(c):
    try: return int(c['mainsnak']['datavalue']['value']['time'][1:5])
    except Exception: return None
for i in range(0,len(need),50):
    batch=need[i:i+50]; ents=fetch(batch)
    if ents is None: print('skipped batch',i,flush=True); continue
    for q in batch:
        e=ents.get(q) or {}; cl=e.get('claims',{}); out={}
        c=best(cl,'P625')
        if c:
            v=c['mainsnak']['datavalue']['value']; out['la']=round(v['latitude'],4); out['lo']=round(v['longitude'],4)
        c=best(cl,'P571'); y=year(c) if c else None
        if y: out['built']=y
        vs=[]
        for c in cl.get('P1174',[]):
            try:
                amt=float(c['mainsnak']['datavalue']['value']['amount']); yy=None
                qq=c.get('qualifiers',{}).get('P585'); 
                if qq: yy=int(qq[0]['datavalue']['value']['time'][1:5])
                vs.append((yy or 0,amt))
            except Exception: pass
        if vs: vs.sort(); out['vis']=[int(vs[-1][1]), vs[-1][0] or None]
        c=best(cl,'P2048')
        if c:
            try: out['h']=round(float(c['mainsnak']['datavalue']['value']['amount']))
            except Exception: pass
        for c in cl.get('P1435',[]):
            try:
                if c['mainsnak']['datavalue']['value']['id']=='Q9259':
                    out['unesco']=True; qq=c.get('qualifiers',{}).get('P580'); 
                    if qq: out['unesco_y']=int(qq[0]['datavalue']['value']['time'][1:5])
            except Exception: pass
        c=best(cl,'P18')
        if c:
            try: out['img']=c['mainsnak']['datavalue']['value']
            except Exception: pass
        d=(e.get('descriptions') or {}).get('en',{}).get('value')
        if d: out['desc']=d
        cache[q]=out or {'none':1}
    json.dump(cache,open(cache_p,'w')); print('fetched',i+len(batch),'/',len(need),flush=True); time.sleep(1.5)
for p in places:
    w=cache.get(p.get('q') or '',{}) or {}
    if 'la' not in p and 'la' in w: p['la']=w['la']; p['lo']=w['lo']
    for k in ('built','vis','h','unesco','unesco_y','img','desc'):
        if k in w and k not in p: p[k]=w[k]
# Pins moved in the attractions database by hand, where Wikidata's point is not where a traveler stands
# (scripts/stamp-art/india/d1-kerala-pins-2026-12-25.sql: the backwaters' point was 39 km north of Alappuzha).
PIN_FIX={'kerala-backwaters':(9.515,76.354),
         # 2026-12-28, the first-thousand pin check (scripts/stamp-art/d1-pins-2026-12-28.sql, part two)
         'douro-valley':(41.19105,-7.546), 'to-sua-ocean-trench':(-14.04387,-171.56232), 'lake-malawi':(-13.99865,34.85299), 'twelve-apostles':(-38.66214,143.10513), 'cliffs-of-moher':(52.97192,-9.42582), 'perito-moreno-glacier':(-50.46926,-73.03307), 'panama-canal':(8.99724,-79.59093), 'brimstone-hill-fortress':(17.34694,-62.83638), 'kokoda-track':(-9.1202,147.6122), 'erawan-falls':(14.36829,99.1443), 'ise-grand-shrine':(34.45689,136.72298), 'wineglass-bay':(-42.15494,148.29357), 'tongariro-alpine-crossing':(-39.13547,175.65034), 'lake-tekapo':(-44.00335,170.48247), 'louvre-abu-dhabi':(24.533,54.40001), 'kennedy-space-center':(28.5233,-80.6819),
         # 2026-12-28, the reach file (scripts/stamp-art/d1-reach-2026-12-28.sql): points moved to where travellers stand
         'lake-titicaca':(-15.83951,-70.02413), 'issyk-kul-lake':(42.64171,77.06652), 'rann-of-kutch':(23.75849,69.51056), 'medanos-de-coro':(11.43845,-69.65779), 'cocora-valley':(4.63711,-75.47833), 'milford-sound':(-44.6682,167.92698), 'geirangerfjord':(62.10063,7.2059), 'taroko-gorge':(24.17585,121.56745), 'amazon-rainforest':(-3.13028,-60.02341), 'black-forest':(48.1298,8.23227), 'atacama-desert':(-22.91083,-68.20014), 'lake-baikal':(51.85693,104.86058), 'lofoten-islands':(68.14746,13.61153), 'jeju-island':(33.36143,126.52942)}
for p in places:
    if p.get('s') in PIN_FIX: p['la'],p['lo']=PIN_FIX[p['s']]
places=[p for p in places if 'la' in p]
print('places with coords:', len(places), collections.Counter(p['ser'] for p in places))
json.dump(places,open(os.path.join(REPO,'site','explore','data','places.json'),'w'),ensure_ascii=False,separators=(',',':'))
print('wrote site/explore/data/places.json', os.path.getsize(os.path.join(REPO,'site','explore','data','places.json')))
