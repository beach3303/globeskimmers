#!/usr/bin/env python3
"""The database side of the Philippines stamp series (2026-11-27): every stamp the founder drew needs a row in the LIVE
attractions D1 that is stampable (founder_scope / scope in world · national · regional), so the stamp can be earned.
Same method as scripts/stamp-art/china/resolve_rows.py, with the Philippines' own inputs.

    python3 scripts/stamp-art/philippines/resolve_rows.py      # reads ~/Desktop/Stamp inbox/philippines (STAMP_INBOX)

Reads  list-2026-11-13.json (Top 300 + Next 139 and their 11-20 database match) + list-extra.json (places she drew that
the list later dropped), numbering-2026-11-13.json (her numbered PDF: the number printed on each stamp), db-ph-2026-11-27.json
(every Philippine row of the live D1, pulled with `wrangler d1 execute … --json`), aliases.json (name → row id, "" = no row),
hand-pins.json ({"qid"} or {"lat","lng","force","radius"}), ../world/d1-world-rows.sql, and the PNGs in the inbox.

For each drawn stamp:
  · the matched row is checked against geography (within 120 km of the place's town — located from the database's own
    rows, else Nominatim — or 300 km of its province); a row in the wrong place is a mismatch,
  · a good row that is not stampable → UPDATE founder_scope,
  · no row (or a mismatch) → the world SQL's INSERT if it has one, else Wikidata (P17 = Philippines, P625 coordinates,
    nearest to the town), else Nominatim (OpenStreetMap), else "HAND PIN" in the review file,
  · a resolved place that already has a row (same QID, or same name within 2 km) is promoted instead of inserted.

Writes  d1-philippines-stamps.sql (idempotent: UPDATE + INSERT OR IGNORE, plus the Top-10 grounds from 2026-11-13),
review-rows.txt and ph-art-index.json (file slug → row id, for src/lib/stampArtPhilippines.js). Nothing touches the server:
    npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/philippines/d1-philippines-stamps.sql
"""
import json, math, os, re, statistics, sys, threading, time, unicodedata, urllib.parse, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent; REPO = HERE.parents[2]
INBOX = Path(os.environ.get("STAMP_INBOX") or Path.home() / "Desktop" / "Stamp inbox" / "philippines")
LIST = HERE / "list-2026-11-13.json"; EXTRA = HERE / "list-extra.json"; NUMBERING = HERE / "numbering-2026-11-13.json"
DB = HERE / "db-ph-2026-11-27.json"; ALIASES = HERE / "aliases.json"; PINS_FILE = HERE / "hand-pins.json"
WORLD_SQL = HERE.parent / "world" / "d1-world-rows.sql"; WORLD_PY = HERE.parent / "world" / "resolve_rows2.py"
OUT_SQL = HERE / "d1-philippines-stamps.sql"; OUT_REVIEW = HERE / "review-rows.txt"; OUT_INDEX = HERE / "ph-art-index.json"
CACHE = HERE / ".resolve-cache.json"
UA = "GlobeSkimmers-stamp-rows/1.0 (+https://globeskimmers.io; passport stamp art)"
COUNTRY, CC = "Philippines", "ph"; COUNTRY_QIDS = {"Q928"}
SCOPE = {"W": "world", "N": "national", "R": "regional"}; POP = {"world": 500000, "national": 200000, "regional": 100000}
STAMPABLE = ("world", "national", "regional")
CITY_KM, PROVINCE_KM, SAME_KM = 120, 300, 2.0     # an archipelago: towns are small and provinces are islands
_src = WORLD_PY.read_text()
RADIUS = eval(re.search(r"^RADIUS = (\{.*\})$", _src, re.M).group(1)); NAME_HINT = eval(re.search(r"^NAME_HINT = (\[.*\])$", _src, re.M).group(1))
RADIUS.setdefault("diving", 1500); RADIUS.setdefault("surf", 1500); RADIUS.setdefault("lagoon", 1500); RADIUS.setdefault("church", 300); RADIUS.setdefault("museum", 300)

def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "")) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
def sq(s): return "'" + str(s).replace("'", "''") + "'"
def in_country(lat, lng): return lat is not None and 4.0 <= lat <= 21.5 and 116.0 <= lng <= 127.5

# ---- inputs -----------------------------------------------------------------------------------------------------
_list = json.load(open(LIST)); rows = list(_list["top"]) + list(_list["next"]) + (json.load(open(EXTRA)) if EXTRA.exists() else [])
numbering = json.load(open(NUMBERING)) if NUMBERING.exists() else {}
for x in rows:
    f = re.sub(r"\.png$", "", x["file"]); x["n"] = (numbering.get(f) or {}).get("n", 0)
db = json.load(open(DB)); aliases = json.load(open(ALIASES)) if ALIASES.exists() else {}
PINS = json.load(open(PINS_FILE)) if PINS_FILE.exists() else {}
drawn = {p.stem for p in INBOX.iterdir() if p.suffix.lower() == ".png"} if INBOX.exists() else set()
stamps = [x for x in rows if re.sub(r"\.png$", "", x["file"]) in drawn]
world_inserts = {}
for line in (WORLD_SQL.read_text() if WORLD_SQL.exists() else "").splitlines():
    m = re.match(r"INSERT OR IGNORE INTO attractions .*?VALUES \('([^']+)',('(?:[^']|'')*'),('(?:[^']|'')*'),([-\d.]+),([-\d.]+),('(?:[^']|'')*'),'" + COUNTRY + r"','stamp_art','([^']+)'", line)
    if m: world_inserts[m.group(7)] = line
by_id = {r["id"]: r for r in db}; by_qid = defaultdict(list); city_pts = defaultdict(list)
for r in db:
    if r.get("qid"): by_qid[r["qid"]].append(r)
    if r.get("city") and r.get("lat") is not None: city_pts[slug(r["city"])].append((float(r["lat"]), float(r["lng"])))
def stampable(r): return (r.get("founder_scope") or r.get("scope")) in STAMPABLE

# ---- the web, politely ------------------------------------------------------------------------------------------
cache = json.load(open(CACHE)) if CACHE.exists() else {}
LOCK = threading.Lock(); PACE_WD = threading.Semaphore(2); last_nom = [0.0]
def api(url, key):
    if key in cache: return cache[key]
    for attempt in range(4):
        try:
            if "nominatim" in url:
                with LOCK:
                    wait = 1.1 - (time.time() - last_nom[0])
                    if wait > 0: time.sleep(wait)
                    last_nom[0] = time.time()
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=40) as r: j = json.load(r)
            else:
                with PACE_WD:
                    req = urllib.request.Request(url, headers={"User-Agent": UA})
                    with urllib.request.urlopen(req, timeout=40) as r: j = json.load(r)
                    time.sleep(0.2)
            with LOCK:
                cache[key] = j
                if len(cache) % 25 == 0: json.dump(cache, open(str(CACHE) + ".tmp", "w")); os.replace(str(CACHE) + ".tmp", CACHE)
            return j
        except urllib.error.HTTPError as e:
            ra = e.headers.get("Retry-After") if e.headers else None; time.sleep(float(ra) if ra and ra.isdigit() else 4 * (attempt + 1))
        except Exception: time.sleep(2 * (attempt + 1))
    return None
WD = "https://www.wikidata.org/w/api.php?"
def wd_search(q):
    j = api(WD + urllib.parse.urlencode({"action": "wbsearchentities", "search": q, "language": "en", "type": "item", "limit": 8, "format": "json"}), "wds|" + q)
    ids = [x["id"] for x in (j or {}).get("search", [])]
    j2 = api(WD + urllib.parse.urlencode({"action": "query", "list": "search", "srsearch": q, "srlimit": 8, "format": "json"}), "wdf|" + q)
    ids += [x["title"] for x in (j2 or {}).get("query", {}).get("search", []) if re.match(r"^Q\d+$", x.get("title", ""))]
    return list(dict.fromkeys(ids))
def wd_entities(ids):
    out = {}
    for i in range(0, len(ids), 20):
        chunk = ids[i:i + 20]
        j = api(WD + urllib.parse.urlencode({"action": "wbgetentities", "ids": "|".join(chunk), "props": "labels|claims", "languages": "en|tl", "format": "json"}), "wde|" + "|".join(chunk))
        for qid, e in ((j or {}).get("entities") or {}).items():
            cl = e.get("claims") or {}
            def vals(p): return [c.get("mainsnak", {}).get("datavalue", {}).get("value") for c in cl.get(p, [])]
            co = [v for v in vals("P625") if isinstance(v, dict)]
            area = next((float(v["amount"]) for v in vals("P2046") if isinstance(v, dict) and v.get("unit", "").endswith("Q712226")), None)
            out[qid] = {"label": (e.get("labels", {}).get("en") or e.get("labels", {}).get("tl") or {}).get("value", ""), "countries": {v.get("id") for v in vals("P17") if isinstance(v, dict)},
                        "lat": co[0]["latitude"] if co else None, "lng": co[0]["longitude"] if co else None, "area": area,
                        "instance": {v.get("id") for v in vals("P31") if isinstance(v, dict)}}
    return out
def nominatim(q):
    j = api("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "jsonv2", "countrycodes": CC, "limit": 5, "accept-language": "en"}), "nom|" + q)
    return j or []

# ---- where is the town / province ----------------------------------------------------------------------------
# Philippine town names repeat across provinces (Burgos, San Juan, Santa Cruz, Talisay, San Jose …), so the town is
# always located relative to its province: the database's own rows for that town within 150 km of the province, else
# Nominatim's hit for "town, province" that sits within 300 km of the province.
PROVINCE_C = {}
def province_centroid(province):
    if not province: return None
    if province not in PROVINCE_C:
        c = None
        for x in nominatim(f"{province}, {COUNTRY}"):
            if x.get("category") in ("place", "boundary") or x.get("addresstype") in ("state", "province", "region", "administrative", "county"):
                c = (float(x["lat"]), float(x["lon"]), f"osm {x.get('addresstype')}"); break
        PROVINCE_C[province] = c
    return PROVINCE_C[province]
def centroid_db(name, near=None, within=150):
    pts = city_pts.get(slug(name)) or []
    if near: pts = [p for p in pts if km(near[0], near[1], p[0], p[1]) <= within]
    if len(pts) >= 3: return (statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts), f"{len(pts)} rows")
    return None
def centroid_web(name, province, near=None):
    for q in ([f"{name}, {province}, {COUNTRY}", f"{name}, {COUNTRY}"] if province else [f"{name}, {COUNTRY}"]):
        for x in nominatim(q):
            if x.get("addresstype") in ("city", "county", "town", "state", "district", "municipality", "province", "village", "suburb", "administrative") or x.get("category") in ("place", "boundary"):
                c = (float(x["lat"]), float(x["lon"]), f"osm {x.get('addresstype')}")
                if near and km(near[0], near[1], c[0], c[1]) > 300: continue
                return c
    return None
def place_centroid(where, province):
    where = re.split(r"[/,]", where or "")[0].strip()
    near = province_centroid(province)
    c = (centroid_db(where, near) or centroid_web(where, province, near)) if where else None
    if c: return c, CITY_KM, where
    if near: return near, PROVINCE_KM, province
    return None, None, where

# ---- resolving one stamp ---------------------------------------------------------------------------------------
ADMIN = {"Q515", "Q3957", "Q532", "Q486972", "Q1549591", "Q15284", "Q5119", "Q1093829", "Q13220204", "Q6256", "Q35657", "Q24698", "Q29946056", "Q17361443", "Q1500350", "Q2345203", "Q24764"}  # cities, towns, villages, barangays, municipalities, provinces, regions … never a place to stamp
NOT_A_PLACE = {"Q13442814", "Q27686", "Q4830453", "Q783794", "Q5", "Q5633421", "Q16917", "Q3918", "Q7889", "Q11424", "Q571", "Q41298", "Q2085381", "Q4167410", "Q13406463"}
def toks(s): return {t for t in slug(s).split("-") if t and len(t) > 2 and t not in {"the", "and", "of", "town", "city", "mount", "mountain", "park", "lake", "island", "beach", "falls", "church", "national", "san", "santa", "santo"}}
def resolve_wikidata(x, cen, radius_km):
    name, where = x["name"], re.split(r"[/,]", x["where"] or "")[0].strip()
    ids = wd_search(name) + wd_search(f"{name} {where}") + ([] if not x.get("province") else wd_search(f"{name} {x['province']}"))
    ids = list(dict.fromkeys(ids))[:32]
    if not ids: return None
    ents = wd_entities(ids); best = None
    for qid, e in ents.items():
        if e["lat"] is None or e["instance"] & ADMIN or e["instance"] & NOT_A_PLACE: continue
        if e["countries"]:
            if not e["countries"] & COUNTRY_QIDS: continue
        elif not in_country(e["lat"], e["lng"]): continue
        d = km(cen[0], cen[1], e["lat"], e["lng"]) if cen else None
        if cen and d > radius_km: continue
        lt = toks(e["label"]); overlap = len(toks(name) & lt) / max(1, len(toks(name))); extra = len(lt - toks(name))
        score = overlap * 100 - extra * 12 - (d or 0) / 10 + (10 if slug(e["label"]) == slug(name) else 0)
        if overlap == 0 and not (cen and d <= 5): continue
        if not best or score > best[0]: best = (score, qid, e, d)
    if not best: return None
    _, qid, e, d = best
    return {"qid": qid, "lat": e["lat"], "lng": e["lng"], "label": e["label"], "area": e["area"], "d": d, "method": "wikidata"}
def resolve_osm(x, cen, radius_km):
    name, where, prov = x["name"], re.split(r"[/,]", x["where"] or "")[0].strip(), x.get("province") or ""
    for q in [f"{name}, {where}", f"{name}, {prov}", f"{name}, {COUNTRY}"]:
        for h in nominatim(q):
            lat, lng = float(h["lat"]), float(h["lon"])
            if h.get("addresstype") in ("city", "town", "village", "hamlet", "county", "state", "province", "municipality") and h.get("category") == "place" \
               and (x.get("category") or "") not in ("village", "old town", "town", "district"): continue
            if h.get("category") in ("amenity", "shop", "office", "building", "craft", "emergency") and h.get("type") not in ("theatre", "place_of_worship", "university", "zoo", "aquarium", "theme_park", "ferry_terminal", "grave_yard", "monastery", "planetarium", "fountain", "marketplace"): continue
            d = km(cen[0], cen[1], lat, lng) if cen else None
            if cen and d > radius_km: continue
            return {"qid": None, "lat": lat, "lng": lng, "label": h.get("name") or h["display_name"].split(",")[0], "area": None, "d": d, "method": f"osm {h.get('category')}/{h.get('type')}"}
    return None
def radius_for(x, res):
    cat = (x.get("category") or "landmark").lower(); base = RADIUS.get(cat, 250)
    for pat, r in NAME_HINT:
        if re.search(pat, x["name"].lower()): base = max(base, r)
    if res and res.get("area"): base = max(base, min(8000, int(math.sqrt(res["area"] / math.pi) * 1000)))
    if res and res.get("pin_radius"): base = max(base, int(res["pin_radius"]))
    return base
BAD_ROWS = []
def same_row(res, x):
    if res.get("qid"):
        for r in by_qid.get(res["qid"], []):
            if r.get("lat") is None: continue
            d = km(res["lat"], res["lng"], float(r["lat"]), float(r["lng"]))
            if d <= 10: return r
            BAD_ROWS.append(f"{r['id']} ({r['name']}, {r.get('city') or '?'}) carries {res['qid']} but sits {d:.0f} km from it — {x['n']:03d} {x['name']} gets its own icon row")
    want = {slug(x["name"]), slug(res.get("label") or "")}
    for r in db:
        if r.get("lat") is None: continue
        if slug(r["name"]) in want and km(res["lat"], res["lng"], float(r["lat"]), float(r["lng"])) <= SAME_KM: return r
    return None

def work(x):
    file = re.sub(r"\.png$", "", x["file"]); scope = SCOPE.get(x.get("tier") or "R", "regional"); out = {"n": x["n"], "name": x["name"], "where": x["where"], "file": file, "scope": scope}
    cen, radius_km, anchor = place_centroid(x["where"], x.get("province")); out["anchor"] = anchor; out["anchor_km"] = radius_km
    alias = aliases.get(x["name"]); row = None; note = ""
    if alias: row = by_id.get(alias); note = "hand alias"
    elif alias == "": note = "hand: no row"
    elif x.get("dbId"): row = by_id.get(x["dbId"]); note = x.get("how") or "list match"
    if row and row.get("lat") is not None:
        d = km(cen[0], cen[1], float(row["lat"]), float(row["lng"])) if cen else None
        if cen and d > radius_km and note != "hand alias":
            out["rejected"] = f"{row['id']} ({row['name']}, {row.get('city') or '?'}) is {d:.0f} km from {anchor}"; row = None
        else: out["d"] = d
    if row:
        out.update(row_id=row["id"], row_name=row["name"], via=note)
        out["action"] = "ok" if stampable(row) else "promote"
        return out
    if file in world_inserts:
        line = world_inserts[file]; rid = re.search(r"VALUES \('([^']+)'", line).group(1)
        if rid in by_id:
            out.update(row_id=rid, row_name=by_id[rid]["name"], via="world row (live)"); out["action"] = "ok" if stampable(by_id[rid]) else "promote"; return out
        out.update(row_id=rid, row_name=x["name"], via="world SQL", insert=line); out["action"] = "insert"; return out
    res = None
    pin = PINS.get(x["name"])
    if pin and pin.get("qid"):
        e = wd_entities([pin["qid"]]).get(pin["qid"])
        if e and e["lat"] is not None: res = {"qid": pin["qid"], "lat": e["lat"], "lng": e["lng"], "label": e["label"] or x["name"], "area": e["area"], "d": km(cen[0], cen[1], e["lat"], e["lng"]) if cen else None, "method": "hand pin (wikidata)"}
    if not res and pin and pin.get("lat") is not None and pin.get("force"):
        res = {"qid": None, "lat": pin["lat"], "lng": pin["lng"], "label": x["name"], "area": None, "d": km(cen[0], cen[1], pin["lat"], pin["lng"]) if cen else None, "method": "hand pin (forced, verify)"}
    res = res or resolve_wikidata(x, cen, radius_km or PROVINCE_KM) or resolve_osm(x, cen, radius_km or PROVINCE_KM)
    if not res and pin and pin.get("lat") is not None:
        res = {"qid": None, "lat": pin["lat"], "lng": pin["lng"], "label": x["name"], "area": None, "d": km(cen[0], cen[1], pin["lat"], pin["lng"]) if cen else None, "method": "hand pin (approximate, verify)"}
    if res and pin and pin.get("radius"): res["pin_radius"] = pin["radius"]
    if not res:
        out["action"] = "hand pin"; out["via"] = "nothing found" + (f" (rejected {out['rejected']})" if out.get("rejected") else ""); return out
    out["d"] = res["d"]; out["via"] = f"{res['method']} · {res['label']}"
    r = same_row(res, x)
    if r:
        out.update(row_id=r["id"], row_name=r["name"]); out["via"] += f" → existing row {r['id']}"; out["action"] = "ok" if stampable(r) else "promote"; return out
    rid = f"icon:{res['qid']}" if res.get("qid") else f"icon:{file}"
    city = re.split(r"[/,]", x["where"] or "")[0].strip(); cat = (x.get("category") or "landmark").replace(" ", "_")
    radius = radius_for(x, res); qid_sql = sq(res["qid"]) if res.get("qid") else "NULL"
    out["insert"] = (f"INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) "
                     f"VALUES ({sq(rid)},{sq(x['name'])},{sq(cat)},{res['lat']:.5f},{res['lng']:.5f},{sq(city)},{sq(COUNTRY)},'stamp_art',{sq(file)},{radius},'page',{sq(scope)},{sq(scope)},{qid_sql},{POP[scope]}); "
                     f"-- {x['n']:03d} {res['method']} · {res['label']}" + (f" · {res['d']:.0f} km from {anchor}" if res["d"] is not None else ""))
    out.update(row_id=rid, row_name=x["name"]); out["action"] = "insert"; return out

# The Top-10 grounds decided 2026-11-13 (scripts/stamp-art/philippines/d1-top10.sql, never run) — folded in here so one file does it all.
GROUNDS = [
    ("icon:Q772211", 900, "#1 Intramuros: the walls run ~1.2 km; Fort Santiago is 760 m from the pin (700 refused it)"),
    ("wikidata:Q478181", 400, "#2 Fort Santiago: the fort + Plaza Moriones (700 let anyone in Intramuros stamp it)"),
    ("wikidata:Q1306513", 300, "#3 San Agustin Church: church + museum block"),
    ("icon:Q2306339", 750, "#5 Rizal Park: ~1 km, Quirino Grandstand to Agrifina Circle"),
    ("wikidata:Q123815605", 300, "#6 National Museum of Fine Arts"),
    ("wikidata:Q28451570", 300, "#7 National Museum of Natural History (was 200)"),
    ("icon:binondo-chinatown", 700, "#8 Binondo: Ongpin St end to end + the arch"),
    ("wikidata:Q1899439", 300, "#9 Quiapo Church + Plaza Miranda"),
]

def main():
    print(f"stamps drawn: {len(stamps)} of {len(rows)}; live {COUNTRY} rows: {len(db)}; world SQL inserts: {len(world_inserts)}", flush=True)
    not_listed = sorted(drawn - {re.sub(r"\.png$", "", x["file"]) for x in rows})
    if not_listed: print(f"in the inbox but on no list ({len(not_listed)}): {', '.join(not_listed)}")
    with ThreadPoolExecutor(max_workers=3) as ex: results = list(ex.map(work, stamps))
    json.dump(cache, open(CACHE, "w"))
    ok = [r for r in results if r["action"] == "ok"]; promote = [r for r in results if r["action"] == "promote"]
    insert = [r for r in results if r["action"] == "insert"]; hand = [r for r in results if r["action"] == "hand pin"]
    date = time.strftime("%Y-%m-%d")
    sql = [f"-- Philippines stamp series · rows for the stamps the founder drew ({len(stamps)} stamps) · built {date} by scripts/stamp-art/philippines/resolve_rows.py",
           f"-- Idempotent: UPDATEs set founder_scope on rows that exist; INSERT OR IGNORE adds the missing places (Wikidata P625 / OpenStreetMap / the world tracker's rows).",
           f"-- Already stampable: {len(ok)} · promote: {len(promote)} · insert: {len(insert)} · still need a hand pin: {len(hand)} (see review-rows.txt)",
           f"-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/philippines/d1-philippines-stamps.sql", ""]
    for b in BAD_ROWS: sql.append(f"-- live row to look at: {b}")
    if BAD_ROWS: sql.append("")
    for r in sorted(promote, key=lambda r: r["n"]):
        sql.append(f"UPDATE attractions SET founder_scope={sq(r['scope'])}, updated_at=datetime('now') WHERE id={sq(r['row_id'])}; -- {r['n']:03d} {r['name']} (row named {r['row_name']})")
    sql.append("")
    for r in sorted(insert, key=lambda r: r["n"]): sql.append(r["insert"])
    sql += ["", "-- The Top-10 grounds (2026-11-13): 'you are here' circles sized to the real grounds plus the entrance plazas.",
            "-- Grace already in the worker on top of these: GPS slack up to 100 m, and an 'I'm here' report is always granted within 1,500 m."]
    for rid, m, why in GROUNDS: sql.append(f"UPDATE attractions SET footprint_radius_m={m}, updated_at=datetime('now') WHERE id={sq(rid)}; -- {why}")
    sql.append("UPDATE attractions SET name='Manila Cathedral', updated_at=datetime('now') WHERE id='wikidata:Q773443'; -- #4: the row was named 'Minor Basilica of the Immaculate Conception (Manila Cathedral)'; the short name is the one on the stamp")
    OUT_SQL.write_text("\n".join(sql) + "\n")
    rev = [f"# review of the database side · {date} · ok {len(ok)} · promote {len(promote)} · insert {len(insert)} · hand pin {len(hand)}", ""]
    for r in sorted(results, key=lambda r: r["n"]):
        d = f"{r['d']:.0f} km" if r.get("d") is not None else "—"
        rev.append(f"{r['n']:03d}  {r['action']:<8} {r['name']} · {r['where']}  →  {r.get('row_id') or '—'} ({r.get('row_name') or '—'})  ·  {r.get('via') or ''}  ·  {d} from {r.get('anchor')}" + (f"  ·  REJECTED {r['rejected']}" if r.get("rejected") else ""))
    OUT_REVIEW.write_text("\n".join(rev) + "\n")
    json.dump({r["file"]: {"id": r["row_id"], "name": r["row_name"], "n": r["n"]} for r in results if r.get("row_id")}, open(OUT_INDEX, "w"), ensure_ascii=False, indent=0)
    print(f"ok {len(ok)} · promote {len(promote)} · insert {len(insert)} · hand pin {len(hand)}")
    for r in hand: print(f"  HAND PIN {r['n']:03d} {r['name']} · {r['where']} · {r['via']}")
    print(f"wrote {OUT_SQL.name}, {OUT_REVIEW.name}, {OUT_INDEX.name}")

if __name__ == "__main__": main()
