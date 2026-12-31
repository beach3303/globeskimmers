"""Second pass: entries whose point is still a doubtful Wikidata coordinate are looked up by name in OpenStreetMap (Nominatim).
A mapped peak / volcano node is taken when it carries the entry's Wikidata id, or has the same name and a height that fits.
-> point_fix.json keyed by Wikidata id (used by build.py as the summit point)."""
import json, os, sys
from nomi import search
from common import norm, dist_km
from classify import num

OUT = "point_fix.json"
fix = json.load(open(OUT)) if os.path.exists(OUT) else {}
# hand entries (found by name search, see the second-pass notes in the README)
HAND = {
 "Q107635": {"lat": 41.99340, "lon": 128.07830, "osm_node": 4121107627, "ele": "2750", "name": "Changgun Peak (Janggun Peak)", "how": "name search: the Wikidata point was about 156 km off"},
 "Q4837287": {"lat": 13.42109, "lon": 75.76070, "osm_node": 1906512258, "ele": "1895", "name": "Baba Budangiri", "how": "name search: the Wikidata point was rounded"},
 "Q1010335": {"lat": 48.76202, "lon": 109.01083, "osm_node": 3295201282, "ele": "2362", "name": "Burkhan Khaldun", "how": "name search: node carries the Wikidata id"},
 "Q483528": {"lat": 35.62323, "lon": 126.58253, "osm_node": 7972716252, "ele": "429", "name": "Kwaneumbong (Gwaneumbong)", "how": "name search: the walkers' top of Byeonsan; the Wikidata point was on the coast"},
}
fix.update(HAND)
out = json.load(open("summits.json"))
todo = [o for o in out if o["coordinate_source"] == "Wikidata" and (o.get("point_check") or "").startswith("doubtful") and o["wikidata_id"] and o["wikidata_id"] not in fix]
print("doubtful Wikidata points to look up:", len(todo)); sys.stdout.flush()
tried = json.load(open("point_fix_tried.json")) if os.path.exists("point_fix_tried.json") else {}
n_ok = 0
for o in todo:
    q = o["wikidata_id"]
    if q in tried:
        continue
    hit = None
    names = [x for x in (o["name"], o.get("local_name")) if x]
    keys = {norm(x) for x in names} - {""}
    for nm in names[:2]:
        res = search(nm, hint=(o["wikidata_lat"] or o["lat"], o["wikidata_lon"] or o["lon"]), d=0.6)
        for x in res:
            if not (x.get("category") == "natural" and x.get("type") in ("peak", "volcano")):
                continue
            et = x.get("extratags") or {}
            ele = num(et.get("ele"))
            nd = x.get("namedetails") or {}
            xn = {norm(v) for v in nd.values()} | {norm(x.get("name") or "")}
            same_id = et.get("wikidata") == q
            same_name = bool(keys & xn)
            fits = ele is None or o["elevation_m"] is None or abs(ele - o["elevation_m"]) <= 100
            if same_id or (same_name and fits):
                hit = {"lat": float(x["lat"]), "lon": float(x["lon"]), "osm_node": int(x["osm_id"]) if x.get("osm_type") == "node" else None, "ele": et.get("ele"),
                       "name": x.get("name"), "how": "name search: " + ("node carries the Wikidata id" if same_id else "same name, height fits"),
                       "moved_km": round(dist_km(o["lat"], o["lon"], float(x["lat"]), float(x["lon"])), 2)}
                break
        if hit:
            break
    tried[q] = bool(hit)
    if hit and hit["osm_node"]:
        fix[q] = hit; n_ok += 1
        print("  fixed", o["name"], "->", hit["name"], hit["ele"], "moved", hit["moved_km"], "km"); sys.stdout.flush()
    json.dump(fix, open(OUT, "w"), ensure_ascii=False, indent=0)
    json.dump(tried, open("point_fix_tried.json", "w"))
print("ALL DONE fixed", n_ok, "of", len(todo), "| total fixes", len(fix))
