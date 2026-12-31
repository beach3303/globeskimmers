"""Stage 5: build the final records, choose what goes in, write summits.json / summits.csv / debug files."""
import json, os, sys, re, csv, collections, datetime
from pool import load_all
from common import *
from nonsummit import hard_reason
from classify import *
from geo import continent
import curated_world as CW

TODAY = "2026-12-30"
TIER_A = {"PH", "JP", "KR", "TW", "HK", "MY", "ID", "TH", "VN", "SG"}
RCODE = {"W": "walk-up", "T": "trek", "S": "scramble", "R": "ride", "X": "technical"}
SCODE = {"O": "open", "P": "permit-or-cap", "Se": "seasonal", "C": "closed-now", "B": "banned-or-sacred"}

def jload(p, d=None):
    try:
        return json.load(open(p))
    except Exception:
        return {} if d is None else d

def parse_overrides():
    ov = {}
    for line in CW.OVERRIDES.strip().split("\n"):
        if not line.strip():
            continue
        t, r, s, note = [x.strip() for x in line.split("|", 3)]
        ov[t] = (RCODE.get(r), SCODE.get(s), note)
    ex = {x.strip() for x in CW.EXCLUDE.replace("\n", "").split("|") if x.strip()}
    keep = {x.strip() for x in CW.KEEP.replace("\n", "").split("|") if x.strip()}
    return ov, ex, keep

def main():
    from assemble import build as assemble_build
    items, lists, page_counts, unresolved, by_title = assemble_build()
    cs = jload("clickstream_cands.json").get("data", {})
    pvrest = jload("pageviews.json")
    sl = jload("shortlist.json")
    allc = jload("shortlist_classes.json")
    sig = jload("wikitext_signals.json")
    acc = jload("osm_access.json")
    cpts = jload("curated_points.json", []) + jload("gap_points.json", [])
    pfix = jload("point_fix.json")
    det2 = jload("details2.json")
    dem = jload("dem.json")
    dew = jload("dewiki.json").get("ib", {})
    repair = jload("point_repair.json")
    extids = jload("extids.json")
    osmp = jload("osm_peaks.json")
    countries = {}
    for r in jload("wd_pool_raw.json").get("_countries", []):
        countries.setdefault(r["iso"], r.get("cLabel"))
    countries.update({"HK": "Hong Kong", "TW": "Taiwan", "XK": "Kosovo", "CN": "China", "US": "United States", "GB": "United Kingdom", "KR": "South Korea", "KP": "North Korea"})
    ov, EXC, KEEP = parse_overrides()
    from gap_list import RESCUE
    rescue_titles = set()
    for t_, (r_, s_, n_) in RESCUE.items():
        ov[t_] = (RCODE.get(r_), SCODE.get(s_), n_)
        rescue_titles.add(t_)
    cp_by_key = {p["key"]: p for p in cpts}

    keys = list(dict.fromkeys(list(cp_by_key) + list(sl)))
    # override titles that are not in the shortlist but exist in the pool
    extra = 0
    for t in ov:
        q = by_title.get(t)
        if q and q not in sl and q not in cp_by_key and "lat" in items[q]:
            keys.append(q); extra += 1
    ov_missing = sorted(t for t in ov if t not in by_title)

    recs, dropped = [], []
    for key in keys:
        cp = cp_by_key.get(key)
        qid = key if key.startswith("Q") else (cp or {}).get("qid")
        it = items.get(qid) if qid else None
        title = it.get("en") if it else None
        gapcp = bool(cp and cp.get("gap"))
        rescue = bool(title and title in rescue_titles and not gapcp)
        name = (cp or {}).get("name") or (it.get("lab") if it else None) or title
        if it and not cp:
            name = it.get("lab") or title
            if title and (not name or re.match(r"^Q\d+$", name)):
                name = re.sub(r"\s*\([^)]*\)$", "", title)
        iso = list(it["iso"]) if it else []
        if cp:
            iso = [cp["cc"]] + [i for i in iso if i != cp["cc"]]
        if it and inbox(it, 22.14, 113.82, 22.58, 114.46):
            iso = ["HK"] + [i for i in iso if i not in ("CN", "HK")]
        s = sig.get(title) if title else None
        if s and (s.get("missing") or s.get("failed")):
            s = None
        o = ov.get(title) if title else None
        classes = allc.get(qid, it["classes"] if it else []) if qid else []
        ls = list(lists.get(qid, [])) if qid else []
        if cp:
            ls.append(cp.get("list") or "Philippine hiking staples (curator's list)")
            if cp.get("requester_named"):
                ls.append("Named by the requester")
        # ---------- page views
        pv, pvb = None, None
        if title:
            r = pvrest.get(title)
            if r and r.get("views"):
                pv, pvb = r["views"], "exact (Wikimedia page-view service)"
            elif title in cs:
                pv, pvb = sum(cs[title]), "lower bound (sum of monthly clickstream dumps)"
            else:
                pv, pvb = 0, "below the clickstream floor in every month (under about 500 a year)"
        links = it["links"] if it else 0
        related = None
        if gapcp:
            if not title and cp.get("pv_title"):
                t2 = cp["pv_title"]; r2 = pvrest.get(t2)
                if r2 and r2.get("views"):
                    pv, pvb = r2["views"], "exact (Wikimedia page-view service) - article '%s', which covers more than this top" % t2
                elif t2 in cs:
                    pv, pvb = sum(cs[t2]), "lower bound (sum of monthly clickstream dumps) - article '%s', which covers more than this top" % t2
            if cp.get("related_title"):
                related = cp["related_title"]
            if title and pv == 0 and title not in cs:
                pv, pvb = None, "not measured (the article was outside the first pass's page-view extract)"
            if title and not cp.get("own_item") and pvb:
                pvb += " - the article is about the whole mountain; this entry is the top visitors stand on"
        # ---------- drop: hand excludes and non-summit classes
        if (title in EXC and not gapcp) or (name or "").startswith("Taumatawhakatangi"):
            dropped.append((name, title, "hand exclusion (not one summit / not a hike)")); continue
        a = acc.get(key)
        wd_pt = (it["lat"], it["lon"]) if it and "lat" in it else None
        names = [name, title] + ((cp or {}).get("alts") or [])
        sn = snap(qid, names, it["elevs"] if it else [], a)
        if cp and cp.get("osm_node"):
            sn = {"id": cp["osm_node"], "lat": cp["lat"], "lon": cp["lon"], "ele": cp.get("osm_ele"), "name": cp.get("osm_name"),
                  "how": ("name search in OpenStreetMap (second pass)" if gapcp else "name match in the country's peak harvest"), "d": 0}
        elif gapcp and cp.get("osm_obj") and cp.get("lat"):
            sn = {"id": None, "obj": cp["osm_obj"], "lat": cp["lat"], "lon": cp["lon"], "ele": cp.get("osm_ele"), "name": cp.get("osm_name"), "how": "name search in OpenStreetMap (second pass)", "d": 0}
        elif gapcp:
            sn = None       # the point is the Wikidata point of the entry's own item
        elif qid in pfix and not cp:
            f_ = pfix[qid]
            sn = {"id": f_["osm_node"], "lat": f_["lat"], "lon": f_["lon"], "ele": f_.get("ele"), "name": f_.get("name"), "how": "second pass - " + f_["how"], "d": 0}
        elif not sn and qid:
            # node carrying this Wikidata id in the bulk harvest
            best = None
            for nid in OSM_BY_QID.get(qid, []):
                v = osmp[nid]
                d = dist_km(wd_pt[0], wd_pt[1], v["lat"], v["lon"]) if wd_pt else 0
                if d < 25 and (best is None or d < best[0]):
                    best = (d, nid, v)
            if best:
                sn = {"id": int(best[1]), "lat": best[2]["lat"], "lon": best[2]["lon"], "ele": best[2]["t"].get("ele"), "name": best[2]["t"].get("name"), "how": "wikidata tag (bulk harvest)", "d": 0}
        hr = hard_reason(classes)
        if hr and title not in KEEP and not cp and not (sn and sn.get("how", "").startswith("wikidata tag")):
            dropped.append((name, title, "Wikidata class '%s' and no OpenStreetMap peak node carries its id" % hr)); continue
        # ---------- point
        if sn:
            lat, lon, csrc = sn["lat"], sn["lon"], "OpenStreetMap peak node"
            osm_id = ("node/%s" % sn["id"]) if sn.get("id") else sn.get("obj")
            if gapcp and cp.get("point_kind"):
                csrc = "OpenStreetMap %s (the place visitors stand)" % cp["point_kind"]
        elif wd_pt:
            lat, lon, csrc, osm_id = wd_pt[0], wd_pt[1], "Wikidata", None
        else:
            dropped.append((name, title, "no coordinates")); continue
        # doubtful point searched again with the elevation model (see point_repair.py)
        rp = repair.get(key)
        point_repair = None
        # a mapped node is given up only for a clearly higher place (100 m in the model); a Wikidata point for 40 m
        if not gapcp and rp and rp.get("accepted") and abs(rp["old_lat"] - lat) < 1e-5 and abs(rp["old_lon"] - lon) < 1e-5 and \
                (rp["found_model_m"] - rp["old_model_m"]) >= (100 if csrc.startswith("OpenStreetMap") else 40):
            point_repair = {"from_lat": round(lat, 6), "from_lon": round(lon, 6), "from_source": csrc, "from_osm_id": osm_id, "moved_m": rp["moved_m"],
                            "model_m_before": rp["old_model_m"], "model_m_after": rp["found_model_m"]}
            if rp.get("node"):
                lat, lon, osm_id = rp["node_lat"], rp["node_lon"], "node/%s" % rp["node"]
                csrc = "OpenStreetMap peak node"
                point_repair["how"] = "another mapped peak node %d m from the highest model cell (the first-matched point sat lower: crater node or imprecise point)" % rp["node_d_m"]
                sn = dict(sn or {}, id=rp["node"], lat=lat, lon=lon, ele=rp.get("node_ele"), name=rp.get("node_name"), how="node next to the highest elevation-model cell")
            else:
                lat, lon, osm_id = rp["found_lat"], rp["found_lon"], None
                csrc = "elevation model (derived)"
                point_repair["how"] = "highest elevation-model cell within about 1 km whose height fits the stated height; no mapped peak node within 200 m of it"
                sn = None
        gap = round(dist_km(lat, lon, wd_pt[0], wd_pt[1]) * 1000) if (csrc != "Wikidata" and wd_pt) else None
        # is the surroundings look-up valid for the final point?
        fresh = bool(a) and dist_km(a["lat"], a["lon"], lat, lon) <= 0.06
        # ---------- height
        e_wd = sorted(it["elevs"]) if it else []
        e_osm = num(sn.get("ele")) if sn else None
        e_ib = ib_elev(s)
        cand = [x for x in ([e_ib] + e_wd + [e_osm]) if x is not None and -500 < x < 9000]
        if e_ib is not None:
            elev_m, esrc = e_ib, "English Wikipedia infobox"
        elif e_wd:
            ref = e_osm if e_osm is not None else e_wd[-1]
            elev_m = min(e_wd, key=lambda x: abs(x - ref)); esrc = "Wikidata"
        elif e_osm is not None:
            elev_m, esrc = e_osm, "OpenStreetMap ele tag"
        else:
            elev_m, esrc = None, None
        if gapcp:
            exp_ = cp.get("expected_m")
            if not cp.get("own_item"):
                # the entry is one top of a bigger mountain: only the point's own height counts, never the article's
                e_ib, e_wd = None, []
            agree = e_osm is not None and any(abs(e_osm - x) <= 30 for x in ([e_ib] if e_ib is not None else []) + list(e_wd))
            if e_osm is not None and (agree or exp_ is None or abs(e_osm - exp_) <= 100):
                elev_m, esrc = e_osm, "OpenStreetMap ele tag of the point"
            elif exp_ is not None and (elev_m is None or abs(elev_m - exp_) > 100):
                elev_m, esrc = float(exp_), "curator's figure (from memory)"
            if not cp.get("own_item"):
                cand = [x for x in (e_osm,) if x is not None]
            else:
                cand = [x for x in cand if elev_m is None or abs(x - elev_m) <= 400]   # drops values stored in feet
                e_wd = [x for x in e_wd if elev_m is None or abs(x - elev_m) <= 400]
                if e_ib is not None and elev_m is not None and abs(e_ib - elev_m) > 400:
                    e_ib = None
        spread = round(max(cand) - min(cand)) if len(cand) >= 2 else None
        # ---------- how reached
        # a point moved by the repair step keeps the ways measured around the earlier point (same mountain top area), marked as such
        stale_ok = bool(a) and not fresh and point_repair is not None
        r_osm, ev = osm_reach(a if (fresh or stale_ok) else None, elev_m, loose=(csrc == "Wikidata" or stale_ok))
        if stale_ok:
            ev["measured_around_earlier_point_m"] = point_repair["moved_m"]
            if r_osm == "ride":
                r_osm = None
        if r_osm == "ride" and csrc == "Wikidata" and "road" in ev.get("ride_by", ""):
            # the Wikidata point may sit on a road below the top: a road next to an unconfirmed point proves nothing
            ev["ignored"] = "road beside a Wikidata point that no OpenStreetMap peak node confirms"
            r_osm = None
        r_txt, txt_basis = text_reach(s)
        r_de, de_basis = de_reach(dew.get(qid)) if qid else (None, None)
        if r_de and (r_txt is None or (txt_basis or "").startswith("article key words") and (de_basis or "").startswith("German Wikipedia infobox")):
            r_txt, txt_basis = r_de, de_basis
        xi = extids.get(qid, {}) if qid else {}
        hikedb = [k for k in ("AllTrails", "Hiking Project", "Washington Trails Association", "Komoot", "Hiking Note (Taiwan)", "IGNrando") if k in xi]
        basis = None
        if o and o[0] and not gapcp:
            reach, basis = o[0], "curator's judgement (own knowledge / research notes)"
        elif cp:
            reach, basis = RCODE[cp["reach"]], "curator's judgement (own knowledge)"
            if gapcp:
                if r_osm and r_osm == reach:
                    basis = "curator's judgement, and the map agrees (OpenStreetMap: %s)" % (ev.get("ride_by") or ("path %s m from the point" % ev.get("nearest_path_m")))
                elif fresh and ev.get("nearest_path_m") is not None:
                    basis = "curator's judgement (own knowledge); OpenStreetMap shows a path %s m from the point" % ev.get("nearest_path_m")
                elif fresh:
                    basis = "curator's judgement (own knowledge); OpenStreetMap shows no path within 250 m of the point"
                else:
                    basis = "curator's judgement (own knowledge); the point was not looked up on the map"
        elif r_osm == "ride":
            reach, basis = "ride", "OpenStreetMap: " + ev.get("ride_by", "")
        elif r_txt == "technical" and not (r_osm in ("walk-up",) and ev.get("sac_scale_easiest") in (1, 2, 3)):
            reach, basis = "technical", txt_basis
        elif r_osm:
            reach = r_osm
            basis = "OpenStreetMap: path %s m from the top%s" % (ev.get("nearest_path_m"), (", easiest sac_scale T%d" % ev["sac_scale_easiest"]) if ev.get("sac_scale_easiest") else ", difficulty not tagged")
            if stale_ok:
                basis = "OpenStreetMap: path %s m from the point first listed (the point was then moved %d m by the elevation-model repair)" % (ev.get("nearest_path_m"), point_repair["moved_m"])
            if r_osm == "technical":
                basis = "OpenStreetMap: glacier at the top and no easier path"
            if r_txt == "trek":
                reach, basis = "trek", txt_basis
            elif r_txt == "scramble" and reach == "walk-up" and not ev.get("sac_scale_easiest"):
                reach, basis = "scramble", txt_basis
        elif r_txt:
            reach, basis = r_txt, txt_basis
        elif hikedb:
            reach, basis = "walk-up", "listed as a hike in %s (identifier in Wikidata); route not checked" % hikedb[0]
        elif "DoBIH (British and Irish hills)" in xi and set(iso) & {"GB", "IE", "IM"}:
            reach, basis = "walk-up", "entry in the Database of British and Irish Hills (hill-walkers' database); route not checked"
        else:
            reach, basis = None, None
        # very high tops called a walk or scramble by a machine rule: not believable without a hand check
        if reach in ("walk-up", "scramble") and not (o and o[0]) and not cp and "Alpine 4000ers" in ls:
            reach, basis = "technical", "on the list of Alpine 4,000 m peaks and no hand check: treated as a glacier climb (machine rule said '%s')" % reach
        if reach in ("walk-up", "scramble") and not (o and o[0]) and not cp and (elev_m or 0) >= 5500 and not ((basis or "").startswith("OpenStreetMap") and ev.get("sac_scale_easiest") in (1, 2, 3)):
            reach, basis = "technical", "over 5,500 m and no hand check: treated as an expedition peak (machine rule said '%s')" % reach
        # ---------- status
        st_src, st_date, st_note = None, None, None
        if o and o[1] and not gapcp:
            status, st_basis = o[1], "curator (own knowledge / research notes)"
            st_note = o[2] or None
        elif cp:
            status, st_basis, st_note = SCODE[cp["status"]], "curator (own knowledge)", cp.get("note") or None
        else:
            status, st_basis = "open", "assumed: nothing found against it in the sources used"
            if o and o[2]:
                st_note = o[2]
        if cp and cp.get("note") and not st_note:
            st_note = cp["note"]
        if title in CW.STATUS_SRC and not (gapcp and not cp.get("own_item")):
            st_date, st_src = CW.STATUS_SRC[title]
        if gapcp and cp.get("status_source"):
            st_date, st_src = cp.get("status_date"), cp["status_source"]
        st_text = None
        if not gapcp and status in ("closed-now", "banned-or-sacred", "permit-or-cap", "seasonal") and not st_src and s and title and title not in ("Devils Tower", "Sunset Crater", "Mount Beerwah", "Gangkhar Puensum"):
            # a hand flag with no link: does the English Wikipedia article (read today) say something of the kind? then cite it
            key_ = "ban_snip" if status in ("closed-now", "banned-or-sacred") else ("permit_snip" if status == "permit-or-cap" else "season_snip")
            if s.get(key_):
                st_src = "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")
                st_date = "article text read 2026-12-30"
                st_text = "..." + s[key_][0][40:300].strip() + "..."
        hint = None
        if s:
            if s.get("ban_snip"):
                hint = "article text: '..." + s["ban_snip"][0][60:260].strip() + "...'"
            elif s.get("permit_snip") and status == "open":
                hint = "article text: '..." + s["permit_snip"][0][60:260].strip() + "...'"
        # ---------- evidence level
        core = [l for l in ls if l.split(":")[0] in CORE or l in CORE]
        rec = {
            "name": name, "wikipedia_title": title, "wikidata_id": qid, "osm_id": osm_id, "iso": iso,
            "country": " / ".join(countries.get(i, i) for i in iso[:3]) if iso else ("Antarctica" if lat < -60 else None),
            "lat": round(lat, 6), "lon": round(lon, 6), "coordinate_source": csrc, "osm_match": sn.get("how") if sn else None,
            "wikidata_to_osm_m": gap, "wikidata_lat": round(wd_pt[0], 6) if wd_pt else None, "wikidata_lon": round(wd_pt[1], 6) if wd_pt else None,
            "elevation_m": round(elev_m) if elev_m is not None else None, "elevation_source": esrc,
            "elevation_values": {"wikipedia_infobox": e_ib, "wikidata": e_wd or None, "osm": e_osm}, "elevation_spread_m": spread,
            "reach": reach, "reach_basis": basis, "status": status, "status_basis": st_basis, "status_note": st_note, "status_date": st_date, "status_source": st_src,
            "status_hint": hint, "status_source_text": st_text,
            "pageviews_12mo": pv, "pageviews_basis": pvb, "sitelinks": links, "lists": ls, "core_lists": core,
            "osm_evidence": ev if (fresh or stale_ok) else None, "osm_checked": fresh,
            "text_reach": r_txt, "osm_reach": r_osm, "curated": bool(o) or bool(cp),
            "region_hint": (cp or {}).get("region"), "classes": classes, "key": key, "peak_databases": sorted(xi) or None, "point_repair": point_repair,
            "access_stale": bool(a) and not fresh,
            "gap": gapcp, "rescue": rescue, "related_article": related, "point_wikidata_id": (cp or {}).get("point_wikidata_id") if gapcp else None,
            "visited_point": bool(gapcp and (cp.get("point_kind") or not cp.get("own_item"))),
        }
        if title in CW.HIKERS:
            n, what, url = CW.HIKERS[title]
            rec["hikers_per_year"] = n; rec["hikers_note"] = what; rec["hikers_source"] = url
        recs.append(rec)
    return recs, dropped, ov_missing, extra, items

CORE = ("100 Famous Japanese Mountains", "Korea Forest Service 100 Noted Mountains", "Colorado 14ers", "California 14ers", "Adirondack 46ers",
        "New England 4000-footers", "Catskill High Peaks", "Southern Sixers", "US state high point", "UK country high point", "Yorkshire Three Peaks",
        "National Three Peaks (UK)", "Welsh 3000s", "Seven Summits", "Volcanic Seven Summits", "Taiwan Baiyue (100 Peaks)", "Canadian province/territory high point",
        "Australian state/territory high point", "Crown of Polish Mountains", "Lake Placid Nine", "Bulgaria", "Philippine hiking staples (curator's list)",
        "Vietnam hiking staples (curator's list)", "Thailand hiking staples (curator's list)", "Malaysia hiking staples (curator's list)", "Indonesia hiking staples (curator's list)",
        "Taiwan Xiao Baiyue (small 100)", "Three Holy Mountains of Japan", "200 Famous Japanese Mountains")

OSM_BY_QID = {}

if __name__ == "__main__":
    osmp = jload("osm_peaks.json")
    for nid, v in osmp.items():
        q = v["t"].get("wikidata")
        if q:
            OSM_BY_QID.setdefault(q, []).append(nid)
    recs, dropped, ov_missing, extra, items = main()
    json.dump(recs, open("records_all.json", "w"), ensure_ascii=False)
    json.dump(dropped, open("dropped_stage1.json", "w"), ensure_ascii=False, indent=0)
    print("records", len(recs), "dropped at stage 1:", len(dropped), "override titles added from the pool:", extra)
    print("override titles not found in the pool (%d):" % len(ov_missing), ov_missing)
    c = collections.Counter(r["reach"] for r in recs)
    print("reach:", dict(c))
    print("osm checked:", sum(1 for r in recs if r["osm_checked"]), "coordinate source:", dict(collections.Counter(r["coordinate_source"] for r in recs)))
    print("reach basis kinds:", dict(collections.Counter((r["reach_basis"] or "none").split(":")[0].split("(")[0].strip() for r in recs)))
