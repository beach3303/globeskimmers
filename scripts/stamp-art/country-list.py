#!/usr/bin/env python3
"""country list: <Country> — the founder's one-word order (2026-12-16), now a program for every country.

    python3 scripts/stamp-art/country-list.py build <folder> "<Country>" <CC> <curated.txt | prior-list.json> [--xlsx]
    python3 scripts/stamp-art/country-list.py pins  <folder>            # coordinates for every place with no database row → d1-<folder>-stamps.sql
    python3 scripts/stamp-art/country-list.py pdf   <folder>            # the PDF again, from the saved list ("show me the X list")

build: a curated text file ("## Region" headers, then "Name | Where | Area | W/N/R | category"; the Area is a state or
prefecture, the header word is always "Area", never "province") — or a prior list JSON (the US list) — is matched to the
attractions DB (Stampable today / In the database / Not in the database), to the first-thousand art (drawn → numbered,
left out of the deliverables), numbered by region (capital first) and tier, and saved: scripts/stamp-art/<folder>/list-<date>.json
(+ the DB snapshot) and ~/Desktop/Globeskimmers-<Country>-destinations-<date>.pdf (xlsx only with --xlsx).
pins: Wikidata (search → P625), then OpenStreetMap, for every place without a row; the pin must fall inside the country's
own box. Writes pins.json, d1-<folder>-stamps.sql (INSERT OR IGNORE rows + founder_scope promotions, for the founder to run),
and puts lat/lng into the list so the globe can place every place before the SQL runs. Places with no pin are listed for a hand pin.
Every build updates scripts/stamp-art/COUNTRIES.json, the registry of every list made.
"""
import json, os, re, sys, html, time, unicodedata, collections, subprocess, datetime, urllib.request, urllib.parse
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]; S = REPO / "scripts/stamp-art"; DESK = Path.home() / "Desktop"
DAY = datetime.date.today().isoformat(); TIER = {"W": "World-famous", "N": "National favorite", "R": "Regional favorite"}
STAMPABLE = {"world", "national", "regional"}; UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"
PIN_UA = "place-pins-script/1.0 (small travel-list research; one request a second)"   # the free map services ask robots to say so
COUNTRY_QID = {"US": "Q30", "IN": "Q668", "JP": "Q17", "PH": "Q928", "CN": "Q148", "TH": "Q869", "KR": "Q884", "VN": "Q881", "FR": "Q142", "ES": "Q29", "MX": "Q96", "AE": "Q878", "BR": "Q155", "IT": "Q38", "GB": "Q145", "DE": "Q183", "ID": "Q252", "MY": "Q833", "SG": "Q334", "TW": "Q865", "TR": "Q43", "GR": "Q41", "PT": "Q45", "CH": "Q39", "AT": "Q40", "NL": "Q55", "EG": "Q79", "MA": "Q1028", "AU": "Q408", "NZ": "Q664", "CA": "Q16", "PE": "Q419", "AR": "Q414", "SA": "Q851", "IE": "Q27", "PL": "Q36", "CZ": "Q213", "HR": "Q224", "HU": "Q28", "IS": "Q189", "NO": "Q20", "SE": "Q34", "DK": "Q35", "FI": "Q33", "BE": "Q31", "KH": "Q424", "NP": "Q837", "LK": "Q854", "MV": "Q826", "ZA": "Q258", "KE": "Q114", "TZ": "Q924", "CO": "Q739", "CL": "Q298", "CU": "Q241", "CR": "Q800", "JM": "Q766", "JO": "Q810", "IL": "Q801", "QA": "Q846", "OM": "Q842"}
# True bounds (lat_min, lat_max, lng_min, lng_max) where the database's own rows would clip a coast or a far region.
COUNTRY_BOX = {"SA": (16.3, 32.2, 34.5, 55.7), "AR": (-55.1, -21.7, -73.6, -53.6), "NZ": (-47.4, -34.3, 166.3, 178.6), "CO": (-4.3, 13.6, -82.0, -66.8), "ID": (-11.1, 6.1, 95.0, 141.1), "MY": (0.8, 7.4, 99.6, 119.3), "CL": (-56.0, -17.4, -109.5, -66.4), "PH": (4.5, 21.2, 116.9, 126.7), "NO": (57.9, 81.0, 4.0, 31.5), "DK": (54.5, 57.8, 8.0, 15.3), "PT": (29.5, 42.2, -31.5, -6.1), "ES": (27.5, 43.9, -18.3, 4.4), "EC": (-5.1, 1.7, -92.1, -75.1), "US": (17.5, 71.5, -179.9, -64.5)}
REGION = {  # area → region, in display order, for countries whose file lists areas without regions
 "IN": [("Delhi", ["Delhi"]), ("North India", ["Uttar Pradesh", "Uttarakhand", "Himachal Pradesh", "Punjab", "Haryana", "Chandigarh", "Jammu and Kashmir", "Ladakh"]),
        ("Rajasthan", ["Rajasthan"]), ("West India", ["Maharashtra", "Gujarat", "Goa", "Madhya Pradesh", "Chhattisgarh", "Daman and Diu", "Dadra and Nagar Haveli"]),
        ("South India", ["Karnataka", "Kerala", "Tamil Nadu", "Andhra Pradesh", "Telangana", "Puducherry", "Lakshadweep"]),
        ("East India", ["West Bengal", "Odisha", "Bihar", "Jharkhand"]), ("Northeast India", ["Assam", "Meghalaya", "Sikkim", "Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram", "Tripura"]),
        ("Andaman & Nicobar Islands", ["Andaman and Nicobar Islands"])],
 "JP": [("Tokyo", ["Tokyo"]), ("Kanto", ["Kanagawa", "Chiba", "Saitama", "Tochigi", "Gunma", "Ibaraki"]),
        ("Mount Fuji & Chubu", ["Yamanashi", "Shizuoka", "Nagano", "Gifu", "Ishikawa", "Toyama", "Fukui", "Niigata", "Aichi", "Mie"]),
        ("Kyoto", ["Kyoto"]), ("Osaka · Nara · Kansai", ["Osaka", "Nara", "Hyogo", "Wakayama", "Shiga"]), ("Chugoku", ["Hiroshima", "Okayama", "Tottori", "Shimane", "Yamaguchi"]),
        ("Shikoku", ["Kagawa", "Ehime", "Tokushima", "Kochi"]), ("Kyushu", ["Fukuoka", "Nagasaki", "Kumamoto", "Oita", "Miyazaki", "Kagoshima", "Saga"]),
        ("Okinawa", ["Okinawa"]), ("Hokkaido", ["Hokkaido"]), ("Tohoku", ["Aomori", "Iwate", "Miyagi", "Akita", "Yamagata", "Fukushima"])]}
NOT_DRAWN = {"sand-museum-tottori", "luxor-museum", "hakone-shrine-torii", "miyajima-island-mount-misen", "lotte-world", "erawan-shrine", "erawan-museum", "plaza-mayor-of-salamanca", "little-adams-peak", "wroclaw-market-square"}   # near a drawn place, but their own stamps (Lotte World ≠ Lotte World Tower)
TRACKER_ART_IGNORE = {"FR": {"pantheon", "notre-dame"}, "TR": {"roman-baths"}, "GR": {"hagia-sophia", "roman-forum", "st-marks-basilica", "blue-lagoon"}, "AU": {"st-pauls-cathedral"}}   # tracker art that is NOT this country's: pantheon.png is Rome's (IT); notre-dame.png is a loose
                                                            # duplicate of the Paris cathedral hung on Dijon's "Notre Dame" — its two tokens would mark every Notre-Dame-… drawn
ALIAS = {"IN": {"city-palace": "city-palace-udaipur", "meenakshi-temple": "meenakshi-amman-temple", "kerala-backwaters": "kerala-backwaters-alleppey", "dal-lake": "dal-lake-shikaras"},
         "JP": {"senso-ji-temple": "senso-ji", "great-buddha-of-kamakura": "kamakura-great-buddha", "hakone-lake-ashi": "lake-ashi", "blue-pond": "biei-blue-pond", "kumano-kodo": "kumano-kodo-trail", "shurijo-castle": "shuri-castle"}}
COUNTRY_NAMES = {"HK": ["HK", "Hong Kong", "Hong Kong (territory)"], "MO": ["MO", "Macau", "Macao", "Macau (territory)"], "TR": ["TR", "Türkiye", "Turkey"], "US": ["US", "United States", "USA"], "IN": ["IN", "India"], "JP": ["JP", "Japan"], "PH": ["PH", "Philippines"], "CN": ["CN", "China"], "CZ": ["CZ", "Czechia", "Czech Republic"], "GB": ["GB", "United Kingdom", "UK"], "KR": ["KR", "South Korea", "Korea"], "VN": ["VN", "Vietnam", "Viet Nam"], "AE": ["AE", "United Arab Emirates", "UAE"], "FI": ["FI", "Finland", "AX"], "DK": ["DK", "Denmark"], "NO": ["NO", "Norway", "SJ"], "FR": ["FR", "France", "PF", "NC", "GP", "MQ", "RE", "YT", "GF"], "NL": ["NL", "Netherlands", "CW", "AW", "SX", "BQ"], "US": ["US", "United States", "USA", "PR", "VI", "GU"], "AU": ["AU", "Australia", "NF", "CX"], "PT": ["PT", "Portugal"], "ES": ["ES", "Spain"]}
PLAIN = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "Ø": "O", "đ": "d", "Đ": "D", "ß": "ss", "æ": "ae", "Æ": "AE", "œ": "oe", "Œ": "OE", "þ": "th", "Þ": "TH", "ð": "d", "Ð": "D", "ı": "i"})  # letters NFKD cannot decompose
def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "").translate(PLAIN)) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
FILLER = {"the", "of", "and", "temple", "shrine", "fort", "fortress", "palace", "park", "national", "beach", "island", "lake", "falls", "garden", "gardens", "museum", "city", "old", "town", "village", "district", "castle", "mount", "mountain", "ji", "jingu", "taisha", "dera", "ruins", "site", "great", "state", "historic", "historical", "memorial"}
tokens = lambda s: {t for t in slug(s).split("-") if t and t not in FILLER}
class RateLimited(Exception): pass
_last_call = [0.0]; _cool = {}   # host → time until which we leave it alone (it answered 429)
def get(url, tries=3, pace=1.0):
    """One polite request a second to the free services. A 429 puts that host on a ten-minute rest and the caller moves to
    the next service; only when every service is resting does a run stop (RateLimited) to resume later."""
    host = urllib.parse.urlparse(url).netloc
    if _cool.get(host, 0) > time.time(): return None
    for i in range(tries):
        wait = pace - (time.time() - _last_call[0])
        if wait > 0: time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": PIN_UA, "Accept": "application/json"}), timeout=25) as r:
                _last_call[0] = time.time(); return json.load(r)
        except urllib.error.HTTPError as e:
            _last_call[0] = time.time()
            if e.code == 429:
                _cool[host] = time.time() + 600; print(f"  429 from {host} — resting it ten minutes", flush=True); return None
            if i == tries - 1: return None
            time.sleep(2 * (i + 1))
        except Exception:
            _last_call[0] = time.time()
            if i == tries - 1: return None
            time.sleep(2 * (i + 1))
def all_resting():
    now = time.time(); return all(_cool.get(h, 0) > now for h in ("photon.komoot.io", "www.wikidata.org", "nominatim.openstreetmap.org"))

# ── inputs shared by the commands ────────────────────────────────────────────────────────────────────────────────────
def db_rows(folder, cc, country):
    """The attractions rows for this country, fetched from D1 once a day into the folder."""
    out = S / folder / f"db-{DAY}.json"
    if not out.exists():
        names = COUNTRY_NAMES.get(cc, [cc, country]); w = ",".join(f"'{n}'" for n in names)
        r = subprocess.run(["npx", "wrangler", "d1", "execute", "globeskimmers-attractions", "--remote", "--json", "--command",
                            f"SELECT id,name,city,lat,lng,qid,scope,founder_scope,category FROM attractions WHERE country IN ({w}) ORDER BY id LIMIT 12000"], capture_output=True, text=True)
        try: rows = json.loads(r.stdout)[0]["results"]
        except Exception: rows = []
        json.dump(rows, open(out, "w"), ensure_ascii=False)
    return json.load(open(out))
def world_drawn(cc):
    w = [p for p in json.load(open(S / "art-matches.json"))["places"] if p.get("cc") == cc]
    tracker = [r for r in json.load(open(S / "world/world-rows3.json")) if r.get("cc") == cc]
    have = {x["art"] for x in w}
    for r in tracker:   # art the tracker marks under this country that the world list does not carry: trust it only when the file is live
        art = (r.get("art") or "")[:-4]
        if not art or art in have or art in TRACKER_ART_IGNORE.get(cc, set()): continue
        try:
            req = urllib.request.Request(f"https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/{art}.png", headers={"User-Agent": UA, "Range": "bytes=0-0"})
            with urllib.request.urlopen(req, timeout=60) as resp: live = resp.status in (200, 206)
        except Exception: live = False
        if live: w.append({"art": art, "name": r["name"], "same": [r["dbId"]] if r.get("dbId") else []}); have.add(art)
    return w, tracker
# ── build ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def read_curated(path, cc):
    region_map = {a: r for r, areas in REGION.get(cc, []) for a in areas}; order = [r for r, _ in REGION.get(cc, [])]
    places = []; region = None
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line: continue
        if line.startswith("## "): region = line[3:].strip(); continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 5: print("bad line:", line); continue
        name, where, area, tier, cat = parts; reg = region_map.get(area, region)
        if reg not in order: order.append(reg)
        places.append({"name": name, "where": where, "area": area, "region": reg, "tier": TIER[tier], "category": cat, "slug": slug(name), "source": "curated"})
    return places, order
def read_prior_json(path):
    """A list made before this tool (the US list of 2026-11-22): same places, this tool's shape."""
    rows = json.load(open(path)); rows = rows if isinstance(rows, list) else [r for v in rows.values() for r in (v if isinstance(v, list) else [])]
    places = []; order = []
    for r in rows:
        reg = r.get("region") or r.get("stateName") or ""
        if reg not in order: order.append(reg)
        kind = r.get("kind") or ""; tier = "World-famous" if r.get("dbScope") == "world" and r.get("art") else ("National favorite" if kind == "Tourist" else "Regional favorite")
        places.append({"name": r["name"], "where": r.get("where") or "", "area": r.get("stateName") or r.get("state") or "", "region": reg, "tier": tier, "category": r.get("category") or "",
                       "slug": (r.get("file") or slug(r["name"]) + ".png")[:-4], "source": "prior", "dbId": r.get("dbId") or None, "visitors": r.get("visitors") or ""})
    return places, order
def build(folder, country, cc, src, xlsx):
    OUT = S / folder; OUT.mkdir(parents=True, exist_ok=True)
    places, order = read_prior_json(src) if src.endswith(".json") else read_curated(src, cc)
    db = db_rows(folder, cc, country); by_id = {r["id"]: r for r in db}
    world, tracker = world_drawn(cc)
    trk = {slug(r["name"]): r for r in tracker}
    for p in places:
        t = trk.get(p["slug"])
        if t and t.get("dbId") and not p.get("dbId"): p["dbId"] = t["dbId"]
    by_slug = collections.defaultdict(list)
    for r in db: by_slug[slug(r["name"])].append(r)
    def match(p):
        if p.get("dbId") and p["dbId"] in by_id: return by_id[p["dbId"]]
        cands = by_slug.get(p["slug"]) or []
        if not cands:
            tk = tokens(p["name"])
            # a longer place name may take a shorter row name; when that row name is generic (several rows share it: "Plaza Mayor", "Cathedral") the extra words must be the row's own town
            generic = lambda r: len(by_slug.get(slug(r["name"])) or []) > 1
            town = lambda r: slug(r.get("city") or "") and (slug(r["city"]) in slug(p["where"]) or slug(p["where"]) in slug(r["city"]))
            if len(tk) >= 2: cands = [r for r in db if tk <= tokens(r["name"]) or (tokens(r["name"]) and tokens(r["name"]) <= tk and len(tokens(r["name"])) >= 2 and (not generic(r) or town(r) or tk <= tokens(r["name"]) | tokens(r.get("city"))))]
        if not cands and len(tk) >= 2:   # "Alcázar of Segovia" → the row "Alcázar" in Segovia
            cands = [r for r in db if tokens(r["name"]) and tokens(r["name"]) <= tk <= tokens(r["name"]) | tokens(r.get("city"))]
        if not cands: return None
        cands.sort(key=lambda r: (0 if (r.get("founder_scope") or r.get("scope")) in STAMPABLE else 1, 0 if slug(r.get("city") or "") in slug(p["where"]) or slug(p["where"]) in slug(r.get("city") or "") else 1))
        return cands[0]
    for p in places:
        r = match(p); p["row"] = r["id"] if r else None
        p["status"] = ("Stampable today" if (r.get("founder_scope") or r.get("scope")) in STAMPABLE else "In the database") if r else "Not in the database"
        if r and r.get("lat") is not None: p["lat"], p["lng"] = r["lat"], r["lng"]
        if r and r.get("qid"): p["qid"] = r["qid"]
    alias = ALIAS.get(cc, {}); drawn_slugs = {}
    for w in world:
        drawn_slugs[w["art"]] = w; drawn_slugs[alias.get(w["art"], w["art"])] = w
        for i in w.get("same", []): drawn_slugs["id:" + i] = w
    for p in places:
        w = None if p["slug"] in NOT_DRAWN else (drawn_slugs.get(p["slug"]) or drawn_slugs.get("id:" + str(p.get("row"))))
        if not w and p["slug"] not in NOT_DRAWN:
            tk = tokens(p["name"])
            for art, ww in drawn_slugs.items():
                if art.startswith("id:"): continue
                at = tokens(ww["name"])
                if tk and at and (tk == at or (len(tk) >= 2 and tk <= at) or (len(at) >= 2 and at <= tk)): w = ww; break
        p["drawn"] = w["art"] if w else None
    rank = {"World-famous": 0, "National favorite": 1, "Regional favorite": 2}
    places.sort(key=lambda p: (order.index(p["region"]) if p["region"] in order else 99, rank[p["tier"]]))
    prev = OUT / "pins.json"; pins = json.load(open(prev)) if prev.exists() else {}
    for i, p in enumerate(places, 1):
        p["n"] = i; p["file"] = p["slug"] + ".png"
        if "lat" not in p and p["slug"] in pins and pins[p["slug"]].get("lat") is not None: p["lat"], p["lng"] = pins[p["slug"]]["lat"], pins[p["slug"]]["lng"]; p["pin"] = pins[p["slug"]]["src"]
    doc = {"country": country, "cc": cc, "folder": folder, "date": DAY, "regions": order, "places": places}
    json.dump(doc, open(OUT / f"list-{DAY}.json", "w"), ensure_ascii=False, indent=1)
    todo = [p for p in places if not p["drawn"]]; drawn = [p for p in places if p["drawn"]]
    print(f"{country}: {len(places)} places · {len(drawn)} already drawn in the first thousand → {len(todo)} to draw")
    print("  tiers:", dict(collections.Counter(p['tier'] for p in todo)), "· status:", dict(collections.Counter(p['status'] for p in todo)))
    deliver(doc, xlsx); registry(doc)
def deliver(doc, xlsx):
    country, places, order = doc["country"], doc["places"], doc["regions"]
    todo = [p for p in places if not p["drawn"]]; drawn = [p for p in places if p["drawn"]]
    esc = lambda v: html.escape(str(v or ""))
    nopin = sum(1 for p in todo if p["status"] == "Not in the database" and "lat" not in p)
    trs = "".join(f"<tr><td class=n>{p['n']}</td><td class=b>{esc(p['name'])}</td><td>{esc(p['where'])}</td><td>{esc(p['area'])}</td><td>{esc(p['region'])}</td><td>{esc(p['tier'])}</td><td>{esc(p['category'])}</td><td>{esc(p['status'])}{' · pin ready' if p['status']=='Not in the database' and 'lat' in p else ''}</td></tr>" for p in todo)
    tiers = collections.Counter(p["tier"] for p in todo); st = collections.Counter(p["status"] for p in todo)
    page = f"""<!doctype html><meta charset="utf-8"><title>{country} destinations — GlobeSkimmers</title><style>
@page{{size:letter landscape;margin:12mm 11mm}} body{{font-family:Helvetica,Arial,sans-serif;color:#1d2733;font-size:8.4px}}
h1{{font-size:17px;margin:0 0 4px}} p{{margin:0 0 4px;color:#4a5560}} table{{border-collapse:collapse;width:100%}}
thead th{{background:#243447;color:#fff;text-align:left;padding:4px 5px;font-size:8px}} thead{{display:table-header-group}}
td{{padding:2.5px 5px;border-bottom:.5px solid #ddd;vertical-align:top}} tr:nth-child(even) td{{background:#F6F1E7}}
td.n{{text-align:right;width:26px;color:#66717D}} td.b{{font-weight:700}} tr{{page-break-inside:avoid}}</style>
<h1>{country} destination list — places still to draw</h1>
<p>As of {doc['date']}. {len(todo)} places, numbered within the full series of {len(places)} (world-famous first inside each region, the capital's region first). {len(drawn)} places already drawn in the first thousand are left out and their numbers skipped: {esc(', '.join(p['name'] for p in drawn)) or 'none'}.</p>
<p>World-famous {tiers.get('World-famous', 0)} · National favorites {tiers.get('National favorite', 0)} · Regional favorites {tiers.get('Regional favorite', 0)} · Stampable today {st.get('Stampable today', 0)} · In the database {st.get('In the database', 0)} · Not in the database {st.get('Not in the database', 0)}{f' ({nopin} still need a pin)' if nopin else ''}</p>
<table><thead><tr><th>No.</th><th>Place</th><th>Where</th><th>Area</th><th>Region</th><th>Tier</th><th>Category</th><th>In our database</th></tr></thead><tbody>{trs}</tbody></table>"""
    htmlp = S / doc["folder"] / f"list-{doc['date']}.html"; htmlp.write_text(page, encoding="utf-8")
    pdf = DESK / f"Globeskimmers-{country.replace(' ', '-')}-destinations-{doc['date']}.pdf"
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", f"file://{htmlp}"], capture_output=True)
    htmlp.unlink(missing_ok=True); print("  →", pdf.name, f"({pdf.stat().st_size // 1024} KB)" if pdf.exists() else "(PDF failed)")
    if xlsx: deliver_xlsx(doc, todo, drawn, st)
def deliver_xlsx(doc, todo, drawn, st):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter
    COLS = [("No.", "n", 6), ("Place", "name", 34), ("Where", "where", 22), ("Area", "area", 22), ("Region", "region", 22), ("Tier", "tier", 17), ("Category", "category", 14), ("In our database", "status", 20), ("Database row", "row", 28), ("File", "file", 30)]
    thin = Side(style="thin", color="DDDDDD"); HF = PatternFill("solid", fgColor="243447")
    def sheet(ws, rows, title):
        ws.append([title]); ws["A1"].font = Font(name="Arial", bold=True, size=13); ws.append([f"GlobeSkimmers · {doc['date']} · places still to draw"]); ws.append([c[0] for c in COLS])
        for i, c in enumerate(COLS, 1):
            cell = ws.cell(row=3, column=i); cell.font = Font(name="Arial", bold=True, color="FFFFFF"); cell.fill = HF; ws.column_dimensions[get_column_letter(i)].width = c[2]
        for r in rows: ws.append([r.get(c[1]) or "" for c in COLS])
        for row in ws.iter_rows(min_row=4, max_row=ws.max_row, max_col=len(COLS)):
            for cell in row: cell.font = Font(name="Arial", size=10); cell.border = Border(bottom=thin)
        ws.freeze_panes = "A4"
    wb = Workbook(); s = wb.active; s.title = "Summary"; last = len(todo) + 3
    s["A1"] = f"{doc['country']} — places still to draw"; s["A1"].font = Font(name="Arial", bold=True, size=14); s.append([]); s.append(["Count", "Formula result"])
    for k, f in [("Places to draw", f"=COUNTA('All places'!B4:B{last})"), ("Stampable today", f"=COUNTIF('All places'!H4:H{last},\"Stampable today\")"), ("In the database", f"=COUNTIF('All places'!H4:H{last},\"In the database\")"), ("Not in the database", f"=COUNTIF('All places'!H4:H{last},\"Not in the database\")")]: s.append([k, f])
    sheet(wb.create_sheet("All places"), todo, f"{doc['country']} — {len(todo)} places to draw")
    for reg in doc["regions"]:
        sub = [p for p in todo if p["region"] == reg]
        if sub: sheet(wb.create_sheet(reg[:28].replace("/", "-").replace(":", "")), sub, f"{reg} ({len(sub)})")
    out = DESK / f"Globeskimmers-{doc['country'].replace(' ', '-')}-destinations-{doc['date']}.xlsx"; wb.save(out); print("  →", out.name)
def registry(doc):
    p = S / "COUNTRIES.json"; reg = json.load(open(p)) if p.exists() else {}
    todo = [x for x in doc["places"] if not x["drawn"]]
    reg[doc["cc"]] = {"country": doc["country"], "folder": doc["folder"], "list": f"list-{doc['date']}.json", "date": doc["date"], "places": len(doc["places"]), "to_draw": len(todo),
                      "stampable_today": sum(1 for x in todo if x["status"] == "Stampable today"), "to_promote": sum(1 for x in todo if x["status"] == "In the database"),
                      "to_insert": sum(1 for x in todo if x["status"] == "Not in the database"), "pinned": sum(1 for x in todo if x["status"] == "Not in the database" and "lat" in x)}
    json.dump(dict(sorted(reg.items())), open(p, "w"), ensure_ascii=False, indent=1)
def latest(folder):
    files = sorted((S / folder).glob("list-*.json")); return json.load(open(files[-1])) if files else None
# ── pins ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
PLACEY = {"attraction", "park", "museum", "castle", "temple", "beach", "peak", "island", "viewpoint", "place_of_worship", "garden", "zoo", "theme_park", "ruins",
          "monument", "memorial", "fort", "waterfall", "lake", "bay", "cave_entrance", "volcano", "archaeological_site", "palace", "shrine", "monastery", "church",
          "mosque", "cathedral", "national_park", "nature_reserve", "protected_area", "aquarium", "gallery", "artwork", "tower", "bridge", "lighthouse", "square",
          "pedestrian", "marketplace", "hot_spring", "spring", "glacier", "reef", "cliff", "canyon", "valley", "dune", "wetland", "forest", "wood", "water", "river",
          "stadium", "city", "town", "village", "suburb", "neighbourhood", "quarter", "locality", "islet", "cape", "strait", "mountain_range", "saddle", "resort", "pier", "marina", "harbour"}
def photon_pin(name, where, cc):
    """komoot's Photon geocoder (OpenStreetMap data): fast, one call. The hit must be in the country and look like a place, not a path to one."""
    want = tokens(name)
    for q in (f"{name} {where}".strip(), name):
        d = get(f"https://photon.komoot.io/api/?q={urllib.parse.quote(q)}&limit=6&lang=en", pace=0.5) or {}
        best = None
        for f in d.get("features") or []:
            pr = f.get("properties") or {}
            if pr.get("countrycode") != cc: continue
            lab = pr.get("name") or ""; lt = tokens(lab); kind = pr.get("osm_value") or ""
            overlap = len(want & lt) if want and lt else 0
            locality = " ".join(str(pr.get(k) or "") for k in ("city", "county", "state", "district", "locality", "name")).lower()
            near = 1 if where and (slug(where).replace("-", " ") in locality or any(t in locality for t in tokens(where) if len(t) > 3)) else 0
            score = overlap * 2 + near * 2 + (1 if kind in PLACEY else 0) - (2 if kind in ("footway", "path", "steps", "bus_stop", "platform", "yes") else 0)
            if overlap == 0 and kind not in PLACEY: continue
            if best is None or score > best[0]: best = (score, pr, f["geometry"]["coordinates"])
        if best and best[0] >= 1:
            _, pr, (lng, lat) = best
            return {"lat": round(lat, 5), "lng": round(lng, 5), "qid": None, "src": "photon", "label": (pr.get("name") or "")[:60]}
    return None
def wikidata_pin(name, where, country, cc=None):
    want = tokens(name); cq = COUNTRY_QID.get(cc or "")
    for q in (f"{name} {where}".strip(), name):
        d = get(f"https://www.wikidata.org/w/api.php?action=wbsearchentities&search={urllib.parse.quote(q)}&language=en&type=item&format=json&limit=7") or {}
        ids = [h["id"] for h in d.get("search") or []][:7]
        if not ids: continue
        e = get(f"https://www.wikidata.org/w/api.php?action=wbgetentities&ids={'|'.join(ids)}&props=claims|labels&languages=en&format=json") or {}
        for i in ids:
            ent = (e.get("entities") or {}).get(i) or {}; cl = ent.get("claims") or {}
            c = (cl.get("P625") or [{}])[0].get("mainsnak", {}).get("datavalue", {}).get("value")
            if not c: continue
            countries = [x.get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id") for x in cl.get("P17", [])]
            if cq and countries and cq not in countries: continue
            lab = ((ent.get("labels") or {}).get("en") or {}).get("value", ""); lt = tokens(lab)
            if want and lt and not (want & lt): continue
            return {"lat": round(c["latitude"], 5), "lng": round(c["longitude"], 5), "qid": i, "src": "wikidata", "label": lab}
    return None
import fcntl
def osm_pin(name, where, area, country):
    q = urllib.parse.quote(", ".join(x for x in (name, where, area, country) if x))
    lock = open("/tmp/claude-501/osm.lock", "a+"); fcntl.flock(lock, fcntl.LOCK_EX)   # one request a second, Mac-wide
    try:
        try: last = float(open("/tmp/claude-501/osm.last").read())
        except Exception: last = 0
        wait = 1.1 - (time.time() - last)
        if wait > 0: time.sleep(wait)
        d = get(f"https://nominatim.openstreetmap.org/search?format=json&limit=1&q={q}")
        open("/tmp/claude-501/osm.last", "w").write(str(time.time()))
    finally: fcntl.flock(lock, fcntl.LOCK_UN); lock.close()
    if d: return {"lat": round(float(d[0]["lat"]), 5), "lng": round(float(d[0]["lon"]), 5), "qid": None, "src": "osm", "label": d[0].get("display_name", "")[:80]}
    return None
def pins(folder):
    doc = latest(folder); assert doc, "build first"
    cc, country = doc["cc"], doc["country"]; db = db_rows(folder, cc, country)
    lats = [r["lat"] for r in db if r.get("lat") is not None]; lngs = [r["lng"] for r in db if r.get("lng") is not None]
    box = COUNTRY_BOX.get(cc) or ((min(lats) - 1.5, max(lats) + 1.5, min(lngs) - 1.5, max(lngs) + 1.5) if lats else None)
    inside = lambda p: not box or (box[0] <= p["lat"] <= box[1] and box[2] <= p["lng"] <= box[3])
    pp = S / folder / "pins.json"; cache = json.load(open(pp)) if pp.exists() else {}
    need = [p for p in doc["places"] if p["status"] == "Not in the database" and not p["drawn"]]
    if "--retry" in sys.argv: cache = {k: v for k, v in cache.items() if v.get("lat") is not None}
    print(f"{country}: {len(need)} places need a pin · {sum(1 for p in need if p['slug'] in cache)} cached")
    for k, p in enumerate(need, 1):
        if p["slug"] in cache: continue
        try:
            if all_resting(): raise RateLimited("every map service is resting")
            pin = photon_pin(p["name"], p["where"], cc)
            if pin and not inside(pin): pin = None
            if not pin: pin = wikidata_pin(p["name"], p["where"], country, cc)
        except RateLimited:
            json.dump(cache, open(pp, "w"), ensure_ascii=False, indent=0); print(f"  the map service is still blocking us after {k - 1} of {len(need)} — saved, try again later", flush=True); sys.exit(3)
        if pin and not inside(pin): pin = None
        if not pin:
            pin = osm_pin(p["name"], p["where"], p["area"], country)
            if pin and not inside(pin): pin = None
        if pin or not any(_cool.get(h, 0) > time.time() for h in ("photon.komoot.io", "www.wikidata.org", "nominatim.openstreetmap.org")):
            cache[p["slug"]] = pin or {"lat": None, "lng": None, "src": None}
        if k % 25 == 0: json.dump(cache, open(pp, "w"), ensure_ascii=False, indent=0); print(f"  {k}/{len(need)}", flush=True)
    json.dump(cache, open(pp, "w"), ensure_ascii=False, indent=0)
    for p in doc["places"]:
        c = cache.get(p["slug"])
        if "lat" not in p and c and c.get("lat") is not None: p["lat"], p["lng"], p["pin"] = c["lat"], c["lng"], c["src"]; p["qid"] = c.get("qid") or p.get("qid")
    # a pin that resolved to a Wikidata item the database already holds under another name is that row, not a new one
    dbids = {r["id"] for r in db}
    for p in doc["places"]:
        if p["status"] == "Not in the database" and p.get("qid"):
            twin = next((f"{pre}:{p['qid']}" for pre in ("wikidata", "icon") if f"{pre}:{p['qid']}" in dbids), None)
            if twin: p["status"], p["row"], p["twin"] = "In the database", twin, True
    json.dump(doc, open(S / folder / doc_file(folder), "w"), ensure_ascii=False, indent=1)
    # the SQL: rows for the pinned places, promotions for the ones in the database but not stampable
    scope = {"World-famous": "world", "National favorite": "national", "Regional favorite": "regional"}; pop = {"world": 500000, "national": 200000, "regional": 100000}
    wide = {"national_park", "mountain", "island", "lake", "district", "beach", "trail", "viewpoint", "village", "gorge", "national park", "preserve", "scenic", "valley"}
    lines = [f"-- {country}: the destination list of {doc['date']} made stampable (founder program, 2026-12-16). Idempotent. Run once:",
             f"--   npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/{folder}/d1-{folder}-stamps.sql",
             "-- Pins: Wikidata P625 where found, else OpenStreetMap, always inside the country's own box. A row with no pin is left out (hand pin)."]
    ins = promo = nopin = 0; missing = []
    for p in doc["places"]:
        if p["drawn"]: continue
        sc = scope[p["tier"]]
        if p["status"] == "In the database" and p.get("row"):
            lines.append(f"UPDATE attractions SET founder_scope='{sc}' WHERE id='{p['row']}' AND (founder_scope IS NULL OR founder_scope='local'); -- {p['n']:03d} {p['name']}"); promo += 1
        elif p["status"] == "Not in the database":
            if "lat" not in p: nopin += 1; missing.append(f"{p['n']:03d} {p['name']} · {p['where']}"); continue
            rid = f"icon:{p['qid']}" if p.get("qid") else f"icon:{p['slug']}"; esc = lambda v: str(v or "").replace("'", "''")
            cat = (p.get("category") or "landmark").replace(" ", "_"); rad = 3000 if cat in wide else 400
            qid = "'" + p["qid"] + "'" if p.get("qid") else "NULL"
            lines.append(f"INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('{rid}','{esc(p['name'])}','{esc(cat)}',{p['lat']:.5f},{p['lng']:.5f},'{esc(p['where'])}','{esc(country)}','stamp_art','{p['slug']}',{rad},'page','{sc}','{sc}',{qid},{pop[sc]}); -- {p['n']:03d} pin ({p.get('pin')}) · {esc(p['name'])}"); ins += 1
    if missing: lines.append("-- Still need a hand pin: " + "; ".join(missing))
    (S / folder / f"d1-{folder}-stamps.sql").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  SQL: {ins} rows to insert · {promo} promotions · {nopin} without a pin → scripts/stamp-art/{folder}/d1-{folder}-stamps.sql")
    if missing: print("  no pin:", "; ".join(missing[:30]), "…" if len(missing) > 30 else "")
    registry(doc)
def doc_file(folder): return sorted((S / folder).glob("list-*.json"))[-1].name
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build": build(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], "--xlsx" in sys.argv)
    elif cmd == "pins": pins(sys.argv[2])
    elif cmd == "pdf": d = latest(sys.argv[2]); deliver(d, "--xlsx" in sys.argv)
    else: print(__doc__)
