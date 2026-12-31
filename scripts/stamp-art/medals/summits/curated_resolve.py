"""Match the hand lists (Philippines + South-East Asia) to OpenStreetMap peak nodes and Wikidata items -> curated_points.json"""
import json, re, sys, collections
from curated_ph import PH
from curated_sea import SEA
from common import *
from classify import num
from pool import load_all

items, _ = load_all()
osm = json.load(open("osm_peaks.json"))
BOX = {"PH": (4.5, 116.5, 21.5, 127.0), "VN": (8.3, 102.1, 23.5, 109.5), "TH": (5.5, 97.3, 20.5, 105.7), "MY": (0.8, 99.5, 7.5, 119.3), "ID": (-11, 95, 6, 141.1)}
by_cc_osm = {cc: [(k, v) for k, v in osm.items() if b[0] <= v["lat"] <= b[2] and b[1] <= v["lon"] <= b[3]] for cc, b in BOX.items()}
by_cc_wd = {cc: [v for v in items.values() if cc in v["iso"] and "lat" in v and is_mtn(v)] for cc in BOX}
LIST = {"PH": "Philippine hiking staples (curator's list)", "VN": "Vietnam hiking staples (curator's list)", "TH": "Thailand hiking staples (curator's list)",
        "MY": "Malaysia hiking staples (curator's list)", "ID": "Indonesia hiking staples (curator's list)"}
entries = [(n, "PH", alts, r, s, note, hint, region, req) for n, region, alts, r, s, note, hint, req in PH] + \
          [(n, cc, alts, r, s, note, hint, None, False) for n, cc, alts, r, s, note, hint in SEA]
pts, miss = [], []
for name, cc, alts, reach, status, note, hint, region, req in entries:
    keys = {norm(n) for n in [name] + alts} - {""}
    om = []
    for k, v in by_cc_osm[cc]:
        nn = set()
        for x in ("name", "name:en", "alt_name", "loc_name", "official_name", "int_name", "name:vi", "name:th", "name:id", "name:ms", "name:tl"):
            if v["t"].get(x):
                for part in re.split(r"[;/,]", v["t"][x]):
                    nn.add(norm(part))
        if keys & nn:
            d = dist_km(hint[0], hint[1], v["lat"], v["lon"])
            if d < 60:
                om.append((0 if norm(v["t"].get("name", "")) in keys else 1, d, k, v))
    wm = []
    for v in by_cc_wd[cc]:
        if norm(v.get("lab", "")) in keys or norm(v.get("en", "")) in keys:
            d = dist_km(hint[0], hint[1], v["lat"], v["lon"])
            if d < 60:
                wm.append((0 if "en" in v else 1, -v["links"], d, v))
    om.sort(key=lambda x: (x[1] > 8, x[0], x[1])); wm.sort(key=lambda x: x[:3])
    rec = {"name": name, "cc": cc, "region": region, "alts": alts, "reach": reach, "status": status, "note": note, "requester_named": req, "list": LIST[cc]}
    wd = wm[0][3] if wm else None
    if wd:
        rec["qid"] = wd["qid"]
    o = om[0] if om else None
    if o and wd:
        # reject a far-away namesake when the Wikidata item sits near the hint
        e_o = num(o[3]["t"].get("ele")); e_w = max(wd["elevs"]) if wd["elevs"] else None
        if o[1] > 8 and (o[1] > 40 or (e_o is not None and e_w is not None and abs(e_o - e_w) > 300)) and wm[0][2] < 15:
            o = None
    if o:
        _, d, k, v = o
        rec.update({"osm_node": int(k), "lat": v["lat"], "lon": v["lon"], "osm_ele": v["t"].get("ele"), "osm_name": v["t"].get("name"), "osm_wikidata": v["t"].get("wikidata")})
        tq = v["t"].get("wikidata")
        if not rec.get("qid") and tq in items and is_mtn(items[tq]):
            rec["qid"] = tq
    elif wd:
        rec.update({"lat": wd["lat"], "lon": wd["lon"]})
    if "lat" not in rec:
        miss.append(name); continue
    rec["key"] = rec.get("qid") or ("osm:%d" % rec["osm_node"])
    pts.append(rec)
# two hand entries may land on one item: keep the first
seen, out = set(), []
for p in pts:
    if p["key"] in seen:
        continue
    seen.add(p["key"]); out.append(p)
json.dump(out, open("curated_points.json", "w"), ensure_ascii=False, indent=0)
print("curated points", len(out), dict(collections.Counter(p["cc"] for p in out)), "| with OSM node", sum(1 for p in out if p.get("osm_node")), "| with Wikidata id", sum(1 for p in out if p.get("qid")))
print("not matched to any open-data point:", miss)
json.dump(miss, open("curated_unmatched.json", "w"), ensure_ascii=False)
