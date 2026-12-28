#!/usr/bin/env python3
"""First-thousand pin check: look each place up by NAME on OpenStreetMap and flag live rows that sit far from every hit.
  python3 scripts/stamp-art/pin-audit/namecheck.py scripts/stamp-art/art-matches.json <live.json> <byart.json> <workdir>
<live.json>: {row id: row} of the stampable rows (pull_rows.py, minus retired); <byart.json>: {drawing: [row ids]} from the
resolver run (regress.mjs). Found Banaue Rice Terraces pinned on Batad (2026-12-28). Many flags are large places whose name
finds a centroid: read each by hand."""
import json,os,sys,time,math,re,urllib.request,urllib.parse
X=sys.argv[4]; os.makedirs(X,exist_ok=True); UA={'User-Agent':'Mozilla/5.0 (compatible; map-lookup/0.1)'}
P=json.load(open(sys.argv[1]))['places']; live=json.load(open(sys.argv[2])); byart=json.load(open(sys.argv[3]))
def km(a,b,c,d):
    p=math.pi/180; x=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2; return 12742*math.asin(math.sqrt(x))
def search(q,cc):
    par={'q':q,'format':'jsonv2','limit':5}
    if cc: par['countrycodes']=cc.lower()
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(par)
    for t in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: res=json.load(r); time.sleep(1.15); return res
        except Exception: time.sleep(6+6*t)
    return None
outp=X+'/namecheck.json'; out=json.load(open(outp)) if os.path.exists(outp) else {}
clean=lambda s: re.sub(r'\s*\([^)]*\)','',s).strip()
for p in P:
    k=str(p['n'])
    if k in out or not p.get('art'): continue
    rows=[live[i] for i in byart.get(p['art'],[]) if i in live and live[i].get('lat') is not None]
    if not rows: out[k]={'name':p['name'],'norow':True}; continue
    nm=clean(p['name']); hits=[]
    for q in ([f"{nm}, {p['city']}", nm] if p.get('city') and p['city']!=p['country'] else [nm]):
        r=search(q,p.get('cc'))
        if r: hits=[(float(h['lat']),float(h['lon']),h.get('display_name','')[:80],h.get('category'),h.get('type')) for h in r]; break
    if not hits: out[k]={'name':p['name'],'city':p['city'],'cc':p['cc'],'nohit':True}
    else:
        rr=[]
        for r in rows:
            d,h=min(((km(r['lat'],r['lng'],h[0],h[1]),h) for h in hits),key=lambda x:x[0])
            fp=(r.get('fp') or p.get('radius_hint_m') or 0)/1000.0
            rr.append({'id':r['id'],'rowname':r['name'],'pin':[r['lat'],r['lng']],'fp_km':fp,'d':round(d,2),'near':[round(h[0],5),round(h[1],5),h[2],h[3],h[4]]})
        worst=max(x['d']-max(2.0,1.5*x['fp_km']) for x in rr)
        out[k]={'name':p['name'],'city':p['city'],'cc':p['cc'],'big':p.get('big'),'rows':rr,'flag':worst>0}
        if worst>0: print(k,p['name'],'|',p['city'],p['cc'],'|',[(x['rowname'][:24],x['d'],x['fp_km']) for x in rr if x['d']-max(2.0,1.5*x['fp_km'])>0][:3],flush=True)
    json.dump(out,open(outp,'w'),ensure_ascii=False)
print('done',len(out),'flagged',sum(1 for v in out.values() if v.get('flag')),'nohit',sum(1 for v in out.values() if v.get('nohit')),'norow',sum(1 for v in out.values() if v.get('norow')))
