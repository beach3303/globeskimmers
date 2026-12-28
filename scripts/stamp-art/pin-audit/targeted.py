#!/usr/bin/env python3
"""Step 3 of the pin audit: confirm each corrected spot on OpenStreetMap.
  python3 scripts/stamp-art/pin-audit/targeted.py <queries.json> <out.json>
queries.json: [[key, "cc", ["local-language name", "English name", …], [expected_lat, expected_lng], tolerance_km], …]. The first hit
within the tolerance of the expected point wins; NONE means look again (a bounded search finds unnamed temples; Wikipedia's
coordinates settle a disagreement between OpenStreetMap and Wikidata)."""
import json,os,sys,time,math,urllib.request,urllib.parse
X=os.path.dirname(os.path.abspath(__file__)); UA={'User-Agent':'Mozilla/5.0 (compatible; map-lookup/0.1)'}
def km(a,b,c,d):
    p=math.pi/180; x=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2; return 12742*math.asin(math.sqrt(x))
def search(q,cc):
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':q,'format':'jsonv2','limit':6,'countrycodes':cc})
    for t in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: res=json.load(r); time.sleep(1.2); return res
        except Exception: time.sleep(6)
    return []
Q=json.load(open(sys.argv[1])); outp=sys.argv[2]; out=json.load(open(outp)) if os.path.exists(outp) else {}
for key,cc,qs,exp,tol in Q:
    if key in out: continue
    best=None
    for q in qs:
        for h in search(q,cc):
            la,lo=float(h['lat']),float(h['lon']); d=km(la,lo,*exp)
            if d<=tol: best=[round(la,5),round(lo,5),q,h.get('display_name','')[:90],round(d,2),h.get('category'),h.get('type')]; break
        if best: break
    out[key]={'hit':best,'exp':exp}
    json.dump(out,open(outp,'w'),ensure_ascii=False,indent=1)
    print(key,'→',best if best else ('NONE, expected near',exp),flush=True)
