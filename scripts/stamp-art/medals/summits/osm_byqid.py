"""OpenStreetMap peak / volcano nodes that carry the Wikidata id of a candidate, looked up world-wide by id (a few big requests).
Fills the hole left by the unfinished tile download (north of 30 N). Results are merged into osm_peaks.json."""
import json, os, sys
from polite import fetch

EP = "https://overpass.openstreetmap.fr/api/interpreter"
DONE = "osm_byqid_done.json"
done = json.load(open(DONE)) if os.path.exists(DONE) else []
peaks = json.load(open("osm_peaks.json"))
have = {v["t"].get("wikidata") for v in peaks.values()}
recs = json.load(open("records_all.json"))
from select_final import pop_ok
want = []
for r in recs:
    q = r.get("wikidata_id")
    if not q or q in have or q in done or r["coordinate_source"] != "Wikidata":
        continue
    r["curated_staple"] = any("hiking staples (curator's list)" in l for l in r["lists"])
    want.append((0 if pop_ok(r) else 1, -(r["pageviews_12mo"] or 0), q))
want.sort()
ids = [q for _, _, q in want]
print("ids to look up:", len(ids)); sys.stdout.flush()
KEEP = ("name", "name:en", "alt_name", "natural", "ele", "wikidata", "wikipedia", "summit:cross", "summit:register", "tourism", "man_made", "prominence")
B = 350
for k in range(0, len(ids), B):
    ch = ids[k:k + B]
    rx = "^(" + "|".join(ch) + ")$"
    q = '[out:json][timeout:600];\n(node["natural"="peak"]["wikidata"~"%s"];node["natural"="volcano"]["wikidata"~"%s"];);\nout;' % (rx, rx)
    try:
        d = json.loads(fetch(EP, data={"data": q}, timeout=700, tries=6))
    except Exception as ex:
        print("  failed", k, repr(ex)[:160]); sys.stdout.flush(); continue
    els = d.get("elements", [])
    for e in els:
        peaks[str(e["id"])] = {"lat": e["lat"], "lon": e["lon"], "t": {x: y for x, y in e.get("tags", {}).items() if x in KEEP}}
    done += ch
    json.dump(done, open(DONE, "w"))
    tmp = "osm_peaks.json.tmp"; json.dump(peaks, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, "osm_peaks.json")
    print("  looked up", k + len(ch), "/", len(ids), "nodes found in this batch:", len(els), d.get("remark") or ""); sys.stdout.flush()
print("ALL DONE")
