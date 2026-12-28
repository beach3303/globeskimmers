#!/usr/bin/env python3
"""Step 4 of the pin audit: applies the decisions — updates each list, pins.json and art-index.json, and writes the SQL lines
to <workdir>/sql-parts.json (assemble them into ONE file for the founder; she runs single files, never loops).
  python3 scripts/stamp-art/pin-audit/apply.py <rows.json> <workdir> <folder>=<Country name> [… ] [--dry]
Run it ONCE per decisions file (a second run would record the new row as the borrowed one). Then:
  python3 scripts/stamp-art/country-art.py build   ·   the resolver regression (regress.mjs)   ·   python3 scripts/explore/build-places.py
decisions.json: { "<country>:<n>": {"act": "move"|"insert"|"repoint", "lat":…, "lng":…, "src":…, "row":…(move), "to":…(repoint),
                                     "fp":…(optional footprint for the target), "retire":…(optional row to retire), "why":…} }
Run with --dry to print only."""
import json,os,glob,re,sys,datetime
TODAY=datetime.date.today().isoformat()
REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..')); X=sys.argv[2]; DRY='--dry' in sys.argv
D=json.load(open(X+'/decisions.json')); SNAP={r['id']:r for r in json.load(open(sys.argv[1]))}
CN=dict(a.split('=',1) for a in sys.argv[3:] if '=' in a)
q=lambda s:"'"+str(s).replace("'","''")+"'"
WIDE={"national_park","mountain","island","lake","district","beach","trail","viewpoint","village","gorge","national park","preserve","scenic","valley"}
SCOPE={"World-famous":"world","National favorite":"national","Regional favorite":"regional"}; POP={"world":500000,"national":200000,"regional":100000}
sql={c:[] for c in CN}; report=[]
for c,cname in CN.items():
    lp=sorted(glob.glob(f'{REPO}/scripts/stamp-art/{c}/list-*.json'))[-1]; doc=json.load(open(lp)); byn={str(p['n']):p for p in doc['places']}
    pp=f'{REPO}/scripts/stamp-art/{c}/pins.json'; pins=json.load(open(pp))
    ap=f'{REPO}/scripts/stamp-art/{c}/art-index.json'; art=json.load(open(ap)); files=art['files']
    moves,ins,rep,ret=[],[],[],[]
    for k,d in sorted(D.items(),key=lambda x:int(x[0].split(':')[1])):
        cc,n=k.split(':')
        if cc!=c: continue
        p=byn[n]; s=p['slug']; act=d['act']; af=[f for f,v in files.items() if v.get('n')==p['n']]
        old=(p.get('lat'),p.get('lng')); tag=f"-- {int(n):03d} {p['name']} · {p.get('where')}, {p.get('area')}"
        if act=='move':
            rid=d['row']; live=SNAP.get(rid); assert live, (k,'row not live',rid)
            fp=f", footprint_radius_m = {d['fp']}" if d.get('fp') else ''
            moves.append(f"UPDATE attractions SET lat = {d['lat']}, lng = {d['lng']}{fp} WHERE id = {q(rid)} AND country = {q(cname)};  {tag} ({d['src']}; was {live['lat']}, {live['lng']})")
            p['lat'],p['lng']=d['lat'],d['lng']; p['pin_src']='repin-'+TODAY+':'+d['src']
            if s in pins: pins[s].update({'lat':d['lat'],'lng':d['lng'],'src':'repin-'+TODAY+':'+d['src']})
            report.append((k,p['name'],'moved',rid))
        elif act=='insert':
            nid=d.get('id') or 'icon:'+s; assert nid not in SNAP, (k,'id exists',nid)
            cat=(p.get('category') or 'landmark').replace(' ','_'); sc=SCOPE[p['tier']]; fp=d.get('fp') or (3000 if cat in WIDE else 400)
            ins.append(f"INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ({q(nid)},{q(p['name'])},{q(cat)},{d['lat']},{d['lng']},{q(p.get('where') or '')},{q(cname)},'stamp_art',{q(s)},{fp},'page',{q(sc)},{q(sc)},NULL,{POP[sc]});  {tag} ({d['src']}; had borrowed {p.get('row')})")
            for f in af: files[f]['id']=nid; files[f]['ids']=[nid]; files[f]['rownames']=[p['name']]
            p['borrowed']=p.get('row'); p['row']=None; p['status']='Not in the database'; p['qid']=None
            p['lat'],p['lng']=d['lat'],d['lng']; p['pin']='hand'; p['pin_src']='repin-'+TODAY+':'+d['src']
            if s in pins: pins[s].update({'lat':d['lat'],'lng':d['lng'],'src':'repin-'+TODAY+':'+d['src']})
            report.append((k,p['name'],'own row',nid))
        elif act=='repoint':
            to=d['to']; live=SNAP.get(to); assert live and live.get('class_ban') in (None,''), (k,'target not live',to)
            eff=live.get('founder_scope') or live.get('scope'); assert eff in ('world','national','regional'), (k,'target not stampable',to,eff)
            if d.get('fp') and not live.get('fp'):
                rep.append(f"UPDATE attractions SET footprint_radius_m = {d['fp']} WHERE id = {q(to)} AND footprint_radius_m IS NULL;  {tag} (the row that is this place; was on {p.get('row') or 'icon:'+s})")
            else:
                rep.append(f"{tag}: now on {to} '{live['name']}' (no database change; was on {p.get('row') or 'icon:'+s})")
            if d.get('retire'):
                r=SNAP.get(d['retire']); assert r and r.get('source')=='stamp_art', (k,'retire target',d['retire'])
                ret.append(f"UPDATE attractions SET class_ban = 'duplicate', founder_scope = NULL WHERE id = {q(d['retire'])} AND source = 'stamp_art' AND country = {q(cname)};  {tag} (this list's own row, pinned at {r['lat']}, {r['lng']}; {to} is the place)")
            for f in af: files[f]['id']=to; files[f]['ids']=[to]; files[f]['rownames']=[live['name']]
            p['borrowed']=p.get('row'); p['row']=to; p['status']='Stampable today'; p['qid']=live.get('qid') or p.get('qid')
            p['lat'],p['lng']=live['lat'],live['lng']; p['pin_src']='repin-'+TODAY+':row'
            report.append((k,p['name'],'now on',to))
    sql[c]=dict(moves=moves,ins=ins,rep=rep,ret=ret)
    if not DRY:
        json.dump(doc,open(lp,'w'),ensure_ascii=False,indent=1); json.dump(pins,open(pp,'w'),ensure_ascii=False,indent=0); json.dump(art,open(ap,'w'),ensure_ascii=False,indent=1)
json.dump(sql,open(X+'/sql-parts.json','w'),ensure_ascii=False,indent=1)
for r in report: print(*r,sep=' | ')
print({c:{k:len(v) for k,v in s.items()} for c,s in sql.items()}, 'DRY' if DRY else 'WRITTEN')
