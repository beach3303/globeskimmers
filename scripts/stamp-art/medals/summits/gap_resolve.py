"""Second pass, 30 December 2026: match the gap-check names to OpenStreetMap (Nominatim name search, then the Philippine peak
download) and to Wikidata (by English article title). Writes gap_points.json (same shape as the hand-list points) and gap_report.json."""
import json, re, sys, os
from gap_list import GAP, GAP_PH, STATUS_SRC_GAP
from common import norm, dist_km
from classify import num
from polite import sparql, rows
from nomi import search
from pool import load_all
import details

def log(*a):
    print(*a); sys.stdout.flush()

items, _ = load_all()
by_title = {v["en"]: q for q, v in items.items() if "en" in v}

# ---- 1. article titles -> Wikidata ids
titles = sorted({g[8] for g in GAP if g[8]})
miss = [t for t in titles if t not in by_title]
cache_f = "gap_titles.json"
tq = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
todo = [t for t in miss if t not in tq]
if todo:
    vals = " ".join('"%s"@en' % t.replace('"', '\\"') for t in todo)
    r = rows(sparql("SELECT ?t ?i WHERE { VALUES ?t { %s } ?a schema:name ?t ; schema:isPartOf <https://en.wikipedia.org/> ; schema:about ?i }" % vals, timeout=120))
    got = {x["t"]: x["i"].rsplit("/", 1)[1] for x in r}
    for t in todo:
        tq[t] = got.get(t)
    json.dump(tq, open(cache_f, "w"), ensure_ascii=False)
for t in miss:
    if tq.get(t):
        by_title[t] = tq[t]
need = [q for q in tq.values() if q and q not in items]
if need:
    details.fetch_details(need, verbose=False)
    items, _ = load_all()
log("articles without a Wikidata match:", [t for t in titles if t not in by_title])

def pick(res, hint, want_ele):
    best = None
    for x in res:
        cat, typ = x.get("category"), x.get("type")
        la, lo = float(x["lat"]), float(x["lon"])
        d = dist_km(hint[0], hint[1], la, lo) if hint else 0.0
        et = x.get("extratags") or {}
        ele = num(et.get("ele"))
        natural = cat == "natural" and typ in ("peak", "volcano", "hill")
        score = (0 if natural else 1, 0 if (ele is None or want_ele is None or abs(ele - want_ele) <= 80) else 1, d)
        if best is None or score < best[0]:
            best = (score, x, d, ele, natural)
    return best

out, report = [], []
for name, cc, searches, hint, want, reach, status, note, article, own in GAP:
    found = None
    for s in searches[:4]:
        res = search(s, cc=cc if cc not in ("SY",) else None, hint=hint, d=0.25)
        b = pick(res, hint, want)
        if b and b[4]:
            found = b; break
        if b and found is None:
            found = b
    qid = by_title.get(article)
    rec = {"name": name, "cc": cc, "region": None, "alts": searches, "reach": reach, "status": status, "note": note, "requester_named": False,
           "list": "Gap check 2026-12-30 (named by the coordinator)", "gap": True, "expected_m": want}
    if name in STATUS_SRC_GAP:
        rec["status_date"], rec["status_source"] = STATUS_SRC_GAP[name]
    if own and qid:
        rec["qid"] = qid
    elif qid:
        rec["part_of_qid"] = qid
        rec["part_of_title"] = article
    line = "%-52s" % name[:52]
    if found and found[4]:
        _, x, d, ele, natural = found
        et = x.get("extratags") or {}
        rec.update({"osm_node": int(x["osm_id"]) if x.get("osm_type") == "node" else None, "osm_obj": "%s/%s" % (x.get("osm_type"), x.get("osm_id")),
                    "lat": float(x["lat"]), "lon": float(x["lon"]), "osm_ele": et.get("ele"), "osm_name": x.get("name"), "osm_wikidata": et.get("wikidata")})
        line += " OSM %s/%s '%s' ele=%s wd=%s d=%.1fkm" % (x.get("osm_type"), x.get("osm_id"), x.get("name"), et.get("ele"), et.get("wikidata"), d)
    else:
        if found:
            x = found[1]
            line += " (no peak node; nearest other object: %s=%s '%s' d=%.1fkm)" % (x.get("category"), x.get("type"), x.get("name"), found[2])
            rec["other_obj"] = {"cat": x.get("category"), "type": x.get("type"), "name": x.get("name"), "lat": float(x["lat"]), "lon": float(x["lon"]), "osm": "%s/%s" % (x.get("osm_type"), x.get("osm_id")), "ele": (x.get("extratags") or {}).get("ele")}
        it = items.get(qid) if qid else None
        if own and it and "lat" in it:
            rec.update({"lat": it["lat"], "lon": it["lon"]})
            line += " -> Wikidata point of %s" % qid
        else:
            line += " -> NO POINT"
    line += " | article=%s qid=%s own=%s" % (article, qid, own)
    log(line)
    out.append(rec)
    report.append(line)

# ---- Philippine extras: the peak download first, Nominatim second
osm = json.load(open("osm_peaks.json"))
ph_osm = [(k, v) for k, v in osm.items() if 4.5 <= v["lat"] <= 21.5 and 116.5 <= v["lon"] <= 127]
ph_wd = [v for v in items.values() if "PH" in v["iso"] and "lat" in v]
for name, alts, reach, status, region, note in GAP_PH:
    keys = {norm(n) for n in [name] + alts} - {""}
    om = []
    for k, v in ph_osm:
        nn = set()
        for x in ("name", "name:en", "alt_name", "loc_name", "official_name"):
            if v["t"].get(x):
                for part in re.split(r"[;/,]", v["t"][x]):
                    nn.add(norm(part))
        if keys & nn:
            om.append((k, v))
    rec = {"name": name, "cc": "PH", "region": region, "alts": alts, "reach": reach, "status": status, "note": note, "requester_named": False,
           "list": "Gap check 2026-12-30 (named by the coordinator)", "gap": True, "expected_m": None}
    line = "%-28s" % name
    if len(om) >= 1:
        if len(om) > 1:
            line += " (%d same-named nodes in the download; first with a height taken)" % len(om)
            om.sort(key=lambda kv: 0 if kv[1]["t"].get("ele") else 1)
        k, v = om[0]
        rec.update({"osm_node": int(k), "lat": v["lat"], "lon": v["lon"], "osm_ele": v["t"].get("ele"), "osm_name": v["t"].get("name"), "osm_wikidata": v["t"].get("wikidata")})
        line += " OSM node/%s '%s' ele=%s (%.4f, %.4f)" % (k, v["t"].get("name"), v["t"].get("ele"), v["lat"], v["lon"])
        rec["same_named_nodes"] = len(om)
    else:
        res = []
        for s in [name] + alts[:2]:
            res = [x for x in search(s, cc="ph") if x.get("category") == "natural" and x.get("type") in ("peak", "volcano", "hill")]
            if res:
                break
        if res:
            x = res[0]
            et = x.get("extratags") or {}
            rec.update({"osm_node": int(x["osm_id"]) if x.get("osm_type") == "node" else None, "lat": float(x["lat"]), "lon": float(x["lon"]), "osm_ele": et.get("ele"), "osm_name": x.get("name"), "osm_wikidata": et.get("wikidata")})
            line += " Nominatim %s/%s '%s' ele=%s %s" % (x.get("osm_type"), x.get("osm_id"), x.get("name"), et.get("ele"), x.get("display_name", "")[:60])
            rec["same_named_nodes"] = len(res)
        else:
            wm = [v for v in ph_wd if norm(v.get("lab", "")) in keys or norm(v.get("en", "")) in keys]
            if wm:
                v = sorted(wm, key=lambda v: -v["links"])[0]
                rec.update({"qid": v["qid"], "lat": v["lat"], "lon": v["lon"]})
                line += " Wikidata only %s '%s'" % (v["qid"], v.get("lab"))
            else:
                line += " NOT FOUND"
    log(line)
    out.append(rec)
    report.append(line)
json.dump(out, open("gap_resolved_raw.json", "w"), ensure_ascii=False, indent=0)
json.dump(report, open("gap_report.json", "w"), ensure_ascii=False, indent=0)
log("resolved", len(out), "with a point", sum(1 for r in out if "lat" in r))
