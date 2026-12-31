"""Turn the matched gap names into point records (gap_points.json) + hand corrections after reading the matches; fetch Wikidata details
for new ids; list the article titles that still need page views."""
import json, sys
from pool import load_all
import details

raw = json.load(open("gap_resolved_raw.json"))
by = {r["name"]: r for r in raw}

def setp(name, **kw):
    by[name].update(kw)

# ---- hand corrections after reading the matches
setp("Mount Wudang - Tianzhu Peak (Golden Hall)", osm_node=747005144, lat=32.40076, lon=111.00445, osm_ele="1613", osm_name="Mount Wudang", osm_wikidata="Q4034")
setp("Mount Usu - ropeway top", osm_node=3080011773, lat=42.54028, lon=140.84436, osm_ele=None, osm_name="有珠山ロープウェイ 有珠山頂駅 (ropeway summit station)", osm_wikidata=None, point_kind="aerialway station")
lv = by["Lovćen - Jezerski vrh"]
if "lat" not in lv and lv.get("other_obj"):
    o = lv["other_obj"]
    t, i = o["osm"].split("/")
    lv.update({"lat": o["lat"], "lon": o["lon"], "osm_obj": o["osm"], "osm_node": int(i) if t == "node" else None, "osm_name": o["name"] + " (viewpoint)", "osm_ele": o.get("ele"), "point_kind": "tourism viewpoint"})
tm = by["Mount Tres Marias"]
tm.update({"name": "Mount Tres Marias (Biliran)", "osm_node": 320129573, "lat": 11.65000, "lon": 124.46179, "osm_ele": "1346", "osm_name": "Mount Naliwatan (Tres Marias Peak 3)", "osm_wikidata": "Q31481995", "same_named_nodes": 1})
by["Mount Sapari"]["region"] = "Tanay, Rizal"
by["Mount Dayungan"]["region"] = "Subic, Zambales"
by["Mount Bira-bira"]["region"] = "Subic, Zambales"
c = by["Mount Coot-tha"]
c["name"] = "Mount Coot-tha (lookout hill)"
c["note"] = "road to the lookout on One Tree Hill (226 m), the visited top; the mountain's high point (287 m, transmitter towers) is close by"
k = by["Kitzsteinhorn - Gipfelstation (Top of Salzburg)"]
k["name"] = "Kitzsteinhorn"
k["reach"] = "S"
k["note"] = "lifts reach the Gipfelstation platform at 3,029 m (the lift station was not found in the map data reached, so the point is the true top, 3,203 m); from the platform the top is a secured alpine climb of about an hour, often on snow"
k["own_item"] = True

items, _ = load_all()
used = {o["wikidata_id"] for o in json.load(open("summits.json")) if o["wikidata_id"]}
EXC_TITLES = {"Three Sisters (Oregon)"}
out, need, titles, notfound = [], set(), [], []
for r in raw:
    if "lat" not in r:
        notfound.append(r["name"]); continue
    pq, pt = r.get("part_of_qid"), r.get("part_of_title")
    nodeq = r.get("osm_wikidata")
    if r.get("qid"):
        r["own_item"] = True
    elif pq and pq not in used and pt not in EXC_TITLES and not any(x.get("qid") == pq for x in out):
        # the article about the whole mountain stands for this entry (no other entry uses it)
        r["qid"] = pq
        r["own_item"] = r.get("own_item", False)
    else:
        if nodeq and nodeq not in used and not any(x.get("qid") == nodeq for x in out):
            r["qid"] = nodeq
            r["own_item"] = True
        if pt:
            r["related_title"] = pt
            if pt in EXC_TITLES:
                r["pv_title"] = pt      # South Sister: the article covers the three peaks
    if nodeq and nodeq != r.get("qid"):
        r["point_wikidata_id"] = nodeq
    if r.get("qid") and r["qid"] not in items:
        need.add(r["qid"])
    r["key"] = r.get("qid") or ("osm:%s" % (r.get("osm_node") or r.get("osm_obj", "x").replace("/", "")))
    out.append(r)
if need:
    details.fetch_details(sorted(need), verbose=False)
    items, _ = load_all()
cs = json.load(open("clickstream_cands.json"))["data"]
pv = json.load(open("pageviews.json"))
for r in out:
    it = items.get(r.get("qid") or "")
    for t in ([it.get("en")] if it and it.get("en") else []) + ([r["pv_title"]] if r.get("pv_title") else []):
        if t not in pv:
            titles.append(t)
json.dump(out, open("gap_points.json", "w"), ensure_ascii=False, indent=0)
json.dump(notfound, open("gap_notfound.json", "w"), ensure_ascii=False)
json.dump(sorted(set(titles)), open("gap_pv_titles.json", "w"), ensure_ascii=False)
print("gap points", len(out), "| not found:", notfound)
print("page-view titles to fetch:", len(set(titles)))
for r in out:
    it = items.get(r.get("qid") or "", {})
    print("%-50s key=%-12s item=%s en=%s own=%s related=%s" % (r["name"][:50], r["key"], r.get("qid"), it.get("en"), r.get("own_item"), r.get("related_title")))
