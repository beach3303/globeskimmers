"""Which candidates carry an identifier of a hiking / peak database in Wikidata (evidence that walkers log the place). -> extids.json"""
import json, os, sys
from polite import sparql, rows
PROPS = {"P7127": "AllTrails", "P7116": "Hiking Project", "P7233": "Washington Trails Association", "P8593": "Hikr", "P10862": "Komoot", "P13407": "Hiking Note (Taiwan)",
         "P7345": "IGNrando", "P9417": "Camptocamp", "P3109": "Peakbagger", "P3309": "SummitPost", "P9568": "PeakVisor", "P6515": "DoBIH (British and Irish hills)",
         "P9383": "The Mountaineers", "P3507": "Bivouac.com"}
OUT = "extids.json"
ex = json.load(open(OUT)) if os.path.exists(OUT) else {}
recs = json.load(open("records_all.json"))
ids = sorted({r["wikidata_id"] for r in recs if r.get("wikidata_id") and r["wikidata_id"] not in ex})
print("to check", len(ids)); sys.stdout.flush()
for k in range(0, len(ids), 400):
    ch = ids[k:k + 400]
    q = "SELECT ?i ?p ?v WHERE { VALUES ?i { %s } VALUES ?p { %s } ?i ?p ?v }" % (" ".join("wd:" + i for i in ch), " ".join("wdt:" + p for p in PROPS))
    try:
        rs = rows(sparql(q, timeout=120, tries=3))
    except Exception as e:
        print("failed", repr(e)[:120]); continue
    got = {i: {} for i in ch}
    for r in rs:
        got[r["i"].rsplit("/", 1)[1]][PROPS[r["p"].rsplit("/", 1)[1]]] = r["v"]
    ex.update(got)
    json.dump(ex, open(OUT, "w"), ensure_ascii=False)
    print("done", k + len(ch)); sys.stdout.flush()
import collections
c = collections.Counter()
for v in ex.values():
    for k in v: c[k] += 1
print(c.most_common())
