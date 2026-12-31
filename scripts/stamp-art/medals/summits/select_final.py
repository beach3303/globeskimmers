"""Stage 6: decide what goes into the list, and write summits.json / summits.csv (+ dropped.json with the reason for every drop)."""
import json, sys, csv, collections, re
from geo import continent
from shortlist import REGION_THR

TIER_A = {"PH", "JP", "KR", "TW", "HK", "MY", "ID", "TH", "VN", "SG"}
FAMOUS_TECH_LISTS = ("Seven Summits", "Volcanic Seven Summits", "Eight-thousanders", "US state high point", "Colorado 14ers", "California 14ers", "US 14ers",
                     "100 Famous Japanese Mountains", "Korea Forest Service 100 Noted Mountains", "Taiwan Baiyue (100 Peaks)", "Canadian province/territory high point",
                     "Australian state/territory high point", "UK country high point", "Decade Volcanoes")
HIKING_LISTS = ("100 Famous Japanese Mountains", "200 Famous Japanese Mountains", "300 Famous Japanese Mountains", "New 100 Famous Japanese Mountains",
                "Hana no Hyakumeizan (100 flower mountains)", "100 Famous Kanto Mountains", "100 Famous Kansai Mountains", "Tama 100 Mountains", "100 Famous Kyushu Mountains",
                "100 Famous Tohoku Mountains", "100 Famous Shikoku Mountains", "100 Famous Chugoku Mountains", "Korea Forest Service 100 Noted Mountains",
                "Taiwan Baiyue (100 Peaks)", "Taiwan Xiao Baiyue (small 100)", "Munros", "Wainwrights", "Welsh 3000s", "FEEC 100 Cims (Catalonia)", "Crown of Polish Mountains",
                "Adirondack 46ers", "New England 4000-footers", "Catskill High Peaks", "Southern Sixers", "Colorado 14ers", "California 14ers", "Lake Placid Nine", "Bulgaria")
LOCAL_LANG = {"JP": ["ja"], "KR": ["ko"], "KP": ["ko"], "TW": ["zh-tw", "zh-hant", "zh"], "HK": ["zh-hk", "zh-hant", "zh"], "CN": ["zh"], "PH": ["tl", "ceb"], "ID": ["id"],
              "MY": ["ms"], "TH": ["th"], "VN": ["vi"], "DE": ["de"], "AT": ["de"], "CH": ["de", "fr", "it"], "LI": ["de"], "FR": ["fr"], "IT": ["it"], "ES": ["es", "ca", "eu", "gl"],
              "GR": ["el"], "TR": ["tr"], "NO": ["nb", "nn"], "SE": ["sv"], "FI": ["fi", "smn", "se"], "IS": ["is"], "PT": ["pt"], "BR": ["pt"], "RU": ["ru"], "NP": ["ne"],
              "IN": ["hi"], "LK": ["si", "ta"], "PL": ["pl"], "CZ": ["cs"], "SK": ["sk"], "SI": ["sl"], "HR": ["hr"], "RS": ["sr"], "BG": ["bg"], "RO": ["ro"], "HU": ["hu"],
              "UA": ["uk"], "IL": ["he"], "IR": ["fa"], "NZ": ["mi"], "GE": ["ka"], "AM": ["hy"], "MA": ["ar"], "EG": ["ar"], "SA": ["ar"], "JO": ["ar"], "MX": ["es"], "AR": ["es"],
              "CL": ["es"], "PE": ["es", "qu"], "BO": ["es"], "EC": ["es"], "CO": ["es"], "VE": ["es"], "GT": ["es"], "CR": ["es"], "PA": ["es"], "SV": ["es"], "HN": ["es"], "NI": ["es"],
              "DK": ["da"], "NL": ["nl"], "BE": ["nl", "fr"], "AL": ["sq"], "MK": ["mk"], "ME": ["sr"], "BA": ["hr", "sr"], "MM": ["my"], "KH": ["km"], "LA": ["lo"], "MN": ["mn"],
              "ET": ["am"], "TZ": ["sw"], "KE": ["sw"], "GB": ["cy", "gd"], "IE": ["ga"], "PK": ["ur"], "BD": ["bn"], "AD": ["ca"], "FO": ["da"], "CU": ["es"], "DO": ["es"]}

NAME_FIX = {"松柏坑山": "Songbaikeng Shan", "聚興山": "Juxing Shan", "天上山": "Tianshang Shan", "大巴六九山": "Dabaliujiu Shan"}
NOTE_ADD = {
    "Q10514459": "the 20 m height is right: a low headland hill in Penghu that is on Taiwan's Xiao Baiyue list",
    "Q483528": "the point is Gwaneumbong (about 425 m), the top walkers reach from Naeso-sa temple; the range's high point, Uisangbong (509 m), is a closed military site (curator's memory)",
}

def pop_ok(r):
    pv, links, ls, iso = r["pageviews_12mo"] or 0, r["sitelinks"] or 0, r["lists"], r["iso"]
    core = r["core_lists"]
    if r.get("gap") or r.get("rescue"):
        return "gap check 2026-12-30"
    if r.get("curated_staple"):
        return "curator's staple list"
    if core:
        return "named list: " + core[0]
    if set(iso) & TIER_A:
        if pv >= 1000 or links >= 10:
            return "priority country: page views %d, sitelinks %d" % (pv, links)
        if ls and (pv >= 300 or links >= 5):
            return "priority country, on a list, page views %d, sitelinks %d" % (pv, links)
        return None
    thr = REGION_THR.get(next((i for i in iso if i in REGION_THR), None), (4000, 20))
    if pv >= thr[0]:
        return "page views %d (regional bar %d)" % (pv, thr[0])
    if links >= thr[1]:
        return "sitelinks %d (regional bar %d)" % (links, thr[1])
    if ls and (pv >= 1500 or links >= 15):
        return "on a list, page views %d, sitelinks %d" % (pv, links)
    return None

def decide(r):
    """returns (include, reason, reach, basis, confidence)"""
    why = pop_ok(r)
    if not why:
        return False, "popularity evidence below the bar", None, None, None
    reach, basis = r["reach"], r["reach_basis"]
    pv = r["pageviews_12mo"] or 0
    conf = "medium"
    if r["curated"]:
        conf = "high"
    elif r["osm_reach"] and r["text_reach"] and r["osm_reach"] == r["text_reach"]:
        conf = "high"
    elif basis and basis.startswith("article key words"):
        conf = "low"
    flagged = r["status"] in ("closed-now", "banned-or-sacred")
    if reach == "ride" and (basis or "").startswith("OpenStreetMap: public road") and not r["curated"] and not r["core_lists"] and (r["elevation_m"] is None or r["elevation_m"] < 250) and pv < 20000:
        return False, "low hill with a public road over the top (town hill, not a summit outing)", None, None, None
    if reach == "technical" and not flagged:
        famous = pv >= 30000 or any(l.split(":")[0] in FAMOUS_TECH_LISTS for l in r["lists"]) or \
            (any(l.startswith("Country high point") for l in r["lists"]) and pv >= 5000) or ("Alpine 4000ers" in r["lists"] and pv >= 8000) or r.get("gap") or r.get("rescue")
        if not famous:
            return False, "technical and not famous enough to keep (page views %d)" % pv, None, None, None
        return True, why, reach, basis, conf
    if reach is None:
        if r["core_lists"] or r.get("curated_staple") or any(l in HIKING_LISTS or l.split(":")[0] in HIKING_LISTS for l in r["lists"]):
            return True, why, "walk-up", "assumed from membership of a hiking list; not checked against a map or text", "low"
        return False, "no evidence found of a path, road or lift to the top (not yet checked on the map, and the article does not say)", None, None, None
    return True, why, reach, basis, conf

def region_of(r, d2):
    d = d2.get(r["wikidata_id"] or "", {})
    parts = []
    if r.get("region_hint"):
        parts.append(r["region_hint"])
    elif d.get("admin"):
        parts.append(" / ".join(d["admin"][:3]))
    if d.get("range"):
        parts.append(d["range"][0])
    return "; ".join(parts) if parts else None

def local_name(r, d2):
    d = d2.get(r["wikidata_id"] or "", {})
    if not d:
        return None
    en = (r["name"] or "").strip().lower()
    for val, lang in d.get("native", []):
        if val and val.strip().lower() != en:
            return val
    for i in r["iso"]:
        for lg in LOCAL_LANG.get(i, []):
            v = d.get("labels", {}).get(lg)
            if v and v.strip().lower() != en:
                return v
    return None

def main():
    recs = json.load(open("records_all.json"))
    d2 = json.load(open("details2.json")) if __import__("os").path.exists("details2.json") else {}
    dem = json.load(open("dem.json")) if __import__("os").path.exists("dem.json") else {}
    out, dropped = [], []
    for r in recs:
        r["curated_staple"] = any("hiking staples (curator's list)" in l for l in r["lists"])
        inc, why, reach, basis, conf = decide(r)
        if not inc:
            dropped.append({"name": r["name"], "wikidata_id": r["wikidata_id"], "country": r["country"], "pageviews_12mo": r["pageviews_12mo"], "sitelinks": r["sitelinks"],
                            "lists": r["lists"], "reason": why, "osm_checked": r["osm_checked"]})
            continue
        pv = r["pageviews_12mo"] or 0
        ev = r["osm_evidence"] or {}
        if pv >= 20000 or r["core_lists"]:
            level = "A"
        elif pv >= 3000 or (r["sitelinks"] or 0) >= 15 or ev.get("hiking_routes"):
            level = "B"
        else:
            level = "C"
        o = {
            "name": r["name"], "local_name": local_name(r, d2),
            "country": r["country"], "country_code": r["iso"][0] if r["iso"] else None,
            "continent": continent(r["iso"], r["lat"], r["lon"]), "region": region_of(r, d2),
            "lat": r["lat"], "lon": r["lon"], "coordinate_source": r["coordinate_source"], "osm_match": r["osm_match"],
            "wikidata_lat": r["wikidata_lat"], "wikidata_lon": r["wikidata_lon"], "wikidata_to_osm_m": r["wikidata_to_osm_m"],
            "elevation_m": r["elevation_m"], "elevation_source": r["elevation_source"], "elevation_values": r["elevation_values"], "elevation_spread_m": r["elevation_spread_m"],
            "wikidata_id": r["wikidata_id"], "osm_id": r["osm_id"],
            "wikipedia": ("https://en.wikipedia.org/wiki/" + r["wikipedia_title"].replace(" ", "_")) if r["wikipedia_title"] else None,
            "reach": reach, "reach_basis": basis, "reach_confidence": conf,
            "status": r["status"], "status_note": r["status_note"], "status_date": r["status_date"], "status_source": r["status_source"], "status_basis": r["status_basis"],
            "status_source_text": r.get("status_source_text"),
            "status_hint_unreviewed": r["status_hint"] if not r.get("status_source_text") else None,
            "flagged_no_medal": r["status"] in ("closed-now", "banned-or-sacred"),
            "pageviews_12mo": r["pageviews_12mo"], "pageviews_basis": r["pageviews_basis"], "sitelinks": r["sitelinks"], "lists": r["lists"],
            "hikers_per_year": r.get("hikers_per_year"), "hikers_per_year_note": r.get("hikers_note"), "hikers_per_year_source": r.get("hikers_source"),
            "peak_databases": r.get("peak_databases"),
            "osm_checked": r["osm_checked"],
            "osm_hiking_routes": ev.get("hiking_routes") if ev else None, "osm_route_names": ev.get("route_names") if ev else None,
            "osm_nearest_path_m": ev.get("nearest_path_m") if ev else None, "osm_summit_features": ev.get("summit_features") if ev else None,
            "osm_measured_around_earlier_point_m": ev.get("measured_around_earlier_point_m") if ev else None,
            "included_because": why, "evidence_level": level,
            "gap_check": ("named by the coordinator" if r.get("gap") else "rescued by the curator from the first pass's dropped list") if (r.get("gap") or r.get("rescue")) else None,
            "related_article": ("https://en.wikipedia.org/wiki/" + r["related_article"].replace(" ", "_")) if r.get("related_article") else None,
            "point_wikidata_id": r.get("point_wikidata_id"),
        }
        dm = dem.get(r["key"])
        pr = r.get("point_repair")
        # ---- height: let the elevation model settle a disagreement between sources, or stand in when no source has a height
        mdl = None
        if pr:
            mdl = pr["model_m_after"]
        elif dm and abs(dm["lat"] - r["lat"]) < 1e-5 and abs(dm["lon"] - r["lon"]) < 1e-5 and (dm.get("highest_neighbour_250m_minus_point_m") or 0) <= 40:
            mdl = dm.get("model_m")
        ev_ = r["elevation_values"]
        vals = [x for x in ([ev_.get("wikipedia_infobox")] + (ev_.get("wikidata") or []) + [ev_.get("osm")]) if x is not None]
        if mdl is not None and not vals:
            o["elevation_m"] = int(mdl)
            o["elevation_source"] = "elevation model at the point (approximate: real tops are usually 0-60 m higher)"
        elif mdl is not None and len(vals) >= 2 and max(vals) - min(vals) > 50:
            best = min(vals, key=lambda x: abs(x - (mdl + 15)))
            if abs(best - (o["elevation_m"] or -9999)) > 1:
                o["elevation_m"] = round(best)
                o["elevation_source"] = "the source value nearest the elevation model (sources disagree by %d m)" % round(max(vals) - min(vals))
        r = dict(r, elevation_m=o["elevation_m"])
        if dm and r["elevation_m"] is not None and dm.get("model_m") is not None:
            dm = dict(dm, model_minus_stated_m=round(dm["model_m"] - r["elevation_m"]))
        st = r["elevation_m"]
        if pr:
            o["point_repair"] = pr
            o["dem_check"] = {"model_m": pr["model_m_after"], "model_minus_stated_m": (pr["model_m_after"] - st) if (st is not None and pr["model_m_after"] is not None) else None}
            o["point_check"] = "repaired: moved %d m with the elevation model (%s)" % (pr["moved_m"], pr["how"])
        elif dm and abs(dm["lat"] - r["lat"]) < 1e-5 and abs(dm["lon"] - r["lon"]) < 1e-5:
            o["dem_check"] = {k: v for k, v in dm.items() if k not in ("lat", "lon")}
            ms, nb = dm.get("model_minus_stated_m"), dm.get("highest_neighbour_250m_minus_point_m")
            if nb is not None and nb > 40:
                o["point_check"] = "doubtful: the elevation model has ground %d m higher within 250 m of this point" % nb
            elif ms is not None and ms < -150:
                o["point_check"] = "doubtful: the elevation model is %d m under the stated height here (a very sharp top, or a point off the top)" % (-ms)
            elif ms is not None and ms > 60:
                o["point_check"] = "doubtful: the elevation model is %d m above the stated height here (wrong height or wrong point)" % ms
            elif ms is None:
                o["point_check"] = "unchecked: no stated height to compare"
            else:
                o["point_check"] = "ok"
        else:
            o["point_check"] = "unchecked"
        if r.get("visited_point") and (o.get("point_check") or "").startswith("doubtful") and "higher within 250 m" in o["point_check"]:
            o["point_check"] = "ok: this is the place visitors stand, below the mountain's true top (higher ground close by is expected)"
        if not o["name"]:
            o["name"] = NAME_FIX.get(o["local_name"]) or o["local_name"]
        if o["wikidata_id"] in NOTE_ADD:
            o["status_note"] = ((o["status_note"] + "; ") if o["status_note"] else "") + NOTE_ADD[o["wikidata_id"]]
        out.append(o)
    # ---- one summit, two records (two Wikidata items, or a hand-list name and an article): keep one, fold the other in
    from common import dist_km
    import collections as _c
    grid = _c.defaultdict(list)
    for i, o in enumerate(out):
        grid[(round(o["lat"], 2), round(o["lon"], 2))].append(i)
    kill = set()
    for (a, b), idx in grid.items():
        cand = []
        for da in (-0.01, 0, 0.01):
            for db in (-0.01, 0, 0.01):
                cand += grid.get((round(a + da, 2), round(b + db, 2)), [])
        for i in idx:
            for j in cand:
                if i < j and i not in kill and j not in kill and dist_km(out[i]["lat"], out[i]["lon"], out[j]["lat"], out[j]["lon"]) < 0.1:
                    A, B = out[i], out[j]
                    sa = any("curator's list" in l for l in A["lists"]); sb = any("curator's list" in l for l in B["lists"])
                    if (sb and not sa) or (sa == sb and (B["pageviews_12mo"] or 0) > (A["pageviews_12mo"] or 0)):
                        A, B, i, j = B, A, j, i
                    for l in B["lists"]:
                        if l not in A["lists"]:
                            A["lists"].append(l)
                    if not A["wikipedia"] and B["wikipedia"]:
                        for k in ("wikipedia", "pageviews_12mo", "pageviews_basis"):
                            A[k] = B[k]
                    if not A["wikidata_id"] and B["wikidata_id"]:
                        A["wikidata_id"] = B["wikidata_id"]
                    A["sitelinks"] = max(A["sitelinks"] or 0, B["sitelinks"] or 0)
                    A.setdefault("also_listed_as", []).append(B["name"])
                    kill.add(j)
                    dropped.append({"name": B["name"], "wikidata_id": B["wikidata_id"], "country": B["country"], "pageviews_12mo": B["pageviews_12mo"], "sitelinks": B["sitelinks"],
                                    "lists": B["lists"], "reason": "same summit as '%s' (points under 100 m apart): folded into it" % A["name"], "osm_checked": B["osm_checked"]})
    out = [o for i, o in enumerate(out) if i not in kill]
    FIX = {"Mount Scenery": ("Netherlands (Saba)", "BQ", "North America"), "The Quill": ("Netherlands (Sint Eustatius)", "BQ", "North America")}
    for o in out:
        if o["name"] in FIX and not o["country"]:
            o["country"], o["country_code"], o["continent"] = FIX[o["name"]]
        if o["continent"] == "Unknown" and o["lat"] < -60:
            o["continent"] = "Antarctica"
    out.sort(key=lambda x: -(x["pageviews_12mo"] or 0))
    for i, o in enumerate(out):
        o["popularity_rank"] = i + 1
    return out, dropped

if __name__ == "__main__":
    out, dropped = main()
    json.dump(out, open("summits.json", "w"), ensure_ascii=False, indent=1)
    json.dump(dropped, open("dropped.json", "w"), ensure_ascii=False, indent=0)
    cols = ["popularity_rank", "name", "local_name", "country", "country_code", "continent", "region", "lat", "lon", "coordinate_source", "point_check", "elevation_m", "elevation_source",
            "wikidata_id", "osm_id", "reach", "reach_confidence", "reach_basis", "status", "status_note", "status_date", "status_source", "flagged_no_medal",
            "pageviews_12mo", "pageviews_basis", "sitelinks", "lists", "hikers_per_year", "hikers_per_year_source", "osm_checked", "osm_hiking_routes", "osm_nearest_path_m",
            "evidence_level", "included_because", "wikipedia", "wikidata_lat", "wikidata_lon", "wikidata_to_osm_m", "elevation_spread_m"]
    with open("summits.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for o in out:
            w.writerow(["; ".join(o[c]) if isinstance(o.get(c), list) else ("" if o.get(c) is None else o[c]) for c in cols])
    print("INCLUDED", len(out), "dropped", len(dropped))
    print("reach:", dict(collections.Counter(o["reach"] for o in out)))
    print("status:", dict(collections.Counter(o["status"] for o in out)))
    print("continent:", dict(collections.Counter(o["continent"] for o in out)))
    print("confidence:", dict(collections.Counter(o["reach_confidence"] for o in out)), "evidence:", dict(collections.Counter(o["evidence_level"] for o in out)))
    print("point check:", dict(collections.Counter((o.get("point_check") or "").split(":")[0] for o in out)))
    print("coordinate source:", dict(collections.Counter(o["coordinate_source"] for o in out)), "osm checked:", sum(1 for o in out if o["osm_checked"]))
    print("countries:", collections.Counter(o["country_code"] for o in out).most_common(70))
    print("drop reasons:", collections.Counter(d["reason"].split("(")[0].strip() for d in dropped).most_common())
