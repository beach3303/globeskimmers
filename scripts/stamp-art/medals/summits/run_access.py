"""Build the queue for the OpenStreetMap surroundings look-up (priority order) and run it."""
import json, sys, re
from common import *
import osm_access

def osm_by_qid():
    osm = json.load(open("osm_peaks.json"))
    by = {}
    for nid, v in osm.items():
        q = v["t"].get("wikidata")
        if q:
            by.setdefault(q, []).append((nid, v))
    return osm, by

def queue():
    sl = json.load(open("shortlist.json"))
    from pool import load_all
    items, _ = load_all()
    osm, by = osm_by_qid()
    TIER_A = {"PH", "JP", "KR", "TW", "HK", "MY", "ID", "TH", "VN", "SG"}
    q = []
    for qid, s in sl.items():
        it = items[qid]
        la, lo = it["lat"], it["lon"]
        cand = by.get(qid, [])
        if cand:
            # the tagged node nearest to the Wikidata point (some items have several tagged nodes)
            nid, v = min(cand, key=lambda c: dist_km(la, lo, c[1]["lat"], c[1]["lon"]))
            if dist_km(la, lo, v["lat"], v["lon"]) < 8:
                la, lo = v["lat"], v["lon"]
        pr = (0 if set(it["iso"]) & TIER_A else 1, -s["pv_cs"])
        q.append((pr, qid, la, lo))
    q.sort()
    out = [(k, la, lo) for _, k, la, lo in q]
    # curated OSM-only points
    try:
        extra = json.load(open("curated_points.json"))
        out = [(e["key"], e["lat"], e["lon"]) for e in extra if e["key"] not in sl] + out
    except Exception:
        pass
    return out

if __name__ == "__main__":
    qu = queue()
    print("queue", len(qu)); sys.stdout.flush()
    osm_access.run(qu, B=int(sys.argv[1]) if len(sys.argv) > 1 else 40)
    print("ALL DONE")
