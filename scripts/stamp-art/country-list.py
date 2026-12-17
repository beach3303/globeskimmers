#!/usr/bin/env python3
"""country list: <Country> — the founder's one-word order (2026-12-16). Builds a country's destination list the way the
Philippines (11-13) and China (11-14) lists were built, and leaves OUT the places already drawn in the first thousand.

    python3 scripts/stamp-art/country-list.py india "India" IN scratch/lists/india.txt

Input: a curated text file — "## Region" headers, then "Name | Where | Area | W/N/R | category" lines (the Area is a state or
prefecture; the header says "Area", never "province"). The world stamp tracker lends database ids by name. Every place is matched to the
attractions DB (status: Stampable today / In the database / Not in the database) and to the first-thousand art (drawn →
numbered but left out of the deliverables). Outputs: scripts/stamp-art/<country>/list-<date>.json, and on the Desktop
Globeskimmers-<Country>-destinations-<date>.xlsx (Summary + All places + one sheet per region) and .pdf.
"""
import json, os, re, sys, html, math, unicodedata, collections, subprocess, datetime
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
folder, COUNTRY, CC, curated_path = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
DAY = datetime.date.today().isoformat(); OUT = REPO / "scripts/stamp-art" / folder; OUT.mkdir(parents=True, exist_ok=True)
DESK = Path.home() / "Desktop"; TIER = {"W": "World-famous", "N": "National favorite", "R": "Regional favorite"}
REGION = {  # area → region, in display order
 "IN": [("Delhi", ["Delhi"]), ("North India", ["Uttar Pradesh", "Uttarakhand", "Himachal Pradesh", "Punjab", "Haryana", "Chandigarh", "Jammu and Kashmir", "Ladakh"]),
        ("Rajasthan", ["Rajasthan"]), ("West India", ["Maharashtra", "Gujarat", "Goa", "Madhya Pradesh", "Chhattisgarh", "Daman and Diu", "Dadra and Nagar Haveli"]),
        ("South India", ["Karnataka", "Kerala", "Tamil Nadu", "Andhra Pradesh", "Telangana", "Puducherry", "Lakshadweep"]),
        ("East India", ["West Bengal", "Odisha", "Bihar", "Jharkhand"]), ("Northeast India", ["Assam", "Meghalaya", "Sikkim", "Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram", "Tripura"]),
        ("Andaman & Nicobar Islands", ["Andaman and Nicobar Islands"])],
 "JP": [("Tokyo", ["Tokyo"]), ("Kanto", ["Kanagawa", "Chiba", "Saitama", "Tochigi", "Gunma", "Ibaraki"]),
        ("Mount Fuji & Chubu", ["Yamanashi", "Shizuoka", "Nagano", "Gifu", "Ishikawa", "Toyama", "Fukui", "Niigata", "Aichi", "Mie"]),
        ("Kyoto", ["Kyoto"]), ("Osaka · Nara · Kansai", ["Osaka", "Nara", "Hyogo", "Wakayama", "Shiga"]), ("Chugoku", ["Hiroshima", "Okayama", "Tottori", "Shimane", "Yamaguchi"]),
        ("Shikoku", ["Kagawa", "Ehime", "Tokushima", "Kochi"]), ("Kyushu", ["Fukuoka", "Nagasaki", "Kumamoto", "Oita", "Miyazaki", "Kagoshima", "Saga"]),
        ("Okinawa", ["Okinawa"]), ("Hokkaido", ["Hokkaido"]), ("Tohoku", ["Aomori", "Iwate", "Miyagi", "Akita", "Yamagata", "Fukushima"])]}[CC]
AREA_REGION = {a: r for r, areas in REGION for a in areas}; REGION_ORDER = [r for r, _ in REGION]
DROP = re.compile(r"stadium|high court|university|college|airport|hospital|railway station|metro|bus stand|mall\b|cinema|synagogue|club\b|office|secretariat|assembly|institute|school|library|cemetery|crematorium|bank\b|hotel|resort|golf|racecourse|cricket|football|arena|headquarters|corporation|municipal|police|court\b", re.I)
def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "")) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
FILLER = {"the", "of", "and", "temple", "shrine", "fort", "fortress", "palace", "park", "national", "beach", "island", "lake", "falls", "garden", "gardens", "museum", "city", "old", "town", "district", "castle", "mount", "mountain", "ji", "jingu", "taisha", "dera", "ruins", "site", "great"}
tokens = lambda s: {t for t in slug(s).split("-") if t and t not in FILLER}
# ── inputs ──────────────────────────────────────────────────────────────────────────────────────────────────────────
S = REPO / "scripts/stamp-art"; LISTS = Path(curated_path).parent
db = json.load(open(LISTS / f"db-{CC}.json"))[0]["results"]; by_id = {r["id"]: r for r in db}
tracker = [r for r in json.load(open(LISTS / "tracker-INJP.json")) if r["cc"] == CC]
world = json.load(open(LISTS / "world-INJP.json"))[CC]
admin1 = [f["properties"] for f in json.load(open(REPO / "site/explore/data/admin1.json"))["features"] if f["properties"].get("cc") == CC]
def nearest_area(lat, lng):
    if lat is None or lng is None or not admin1: return ""
    best = min(admin1, key=lambda a: (a["lat"] - lat) ** 2 + (a["lon"] - lng) ** 2); return best["name"]
# ── the curated file ────────────────────────────────────────────────────────────────────────────────────────────────
places = []; region = None
for line in open(curated_path, encoding="utf-8"):
    line = line.strip()
    if not line: continue
    if line.startswith("## "): region = line[3:].strip(); continue
    parts = [p.strip() for p in line.split("|")]
    if len(parts) != 5: print("bad line:", line); continue
    name, where, area, tier, cat = parts
    places.append({"name": name, "where": where, "area": area, "region": AREA_REGION.get(area, region), "tier": TIER[tier], "category": cat, "slug": slug(name), "source": "curated"})
have = {p["slug"] for p in places}; have_tokens = [(tokens(p["name"]), p) for p in places]
# The world tracker's extra rows are NOT merged in (2026-12-16 trial: nearest-centroid areas put Kyoto temples in Shiga and let
# stations and TV studios through). The curated file is the list; the tracker only lends database ids by name.
added = 0
trk = {slug(r['name']): r for r in tracker}
for p in places:
    t = trk.get(p['slug'])
    if t and t.get('dbId'): p['dbId'] = t['dbId']
# ── match to the attractions DB ─────────────────────────────────────────────────────────────────────────────────────
STAMPABLE = {"world", "national", "regional"}
by_slug = collections.defaultdict(list)
for r in db: by_slug[slug(r["name"])].append(r)
def match(p):
    if p.get("dbId") and p["dbId"] in by_id: return by_id[p["dbId"]]
    cands = by_slug.get(p["slug"]) or []
    if not cands:
        tk = tokens(p["name"])
        if len(tk) >= 2: cands = [r for r in db if tk <= tokens(r["name"]) or (tokens(r["name"]) and tokens(r["name"]) <= tk and len(tokens(r["name"])) >= 2)]
    if not cands: return None
    cands.sort(key=lambda r: (0 if (r.get("founder_scope") or r.get("scope")) in STAMPABLE else 1, 0 if slug(r.get("city") or "") in slug(p["where"]) or slug(p["where"]) in slug(r.get("city") or "") else 1))
    return cands[0]
for p in places:
    r = match(p); p["row"] = r["id"] if r else None
    p["status"] = ("Stampable today" if (r.get("founder_scope") or r.get("scope")) in STAMPABLE else "In the database") if r else "Not in the database"
    if r and r.get("lat") is not None: p["lat"], p["lng"] = r["lat"], r["lng"]
# ── the first thousand: drawn already → numbered, left out of the deliverables ──────────────────────────────────────
ALIAS = {"IN": {"city-palace": "city-palace-udaipur", "meenakshi-temple": "meenakshi-amman-temple", "munnar-tea-gardens": "munnar-tea-gardens", "kerala-backwaters": "kerala-backwaters-alleppey", "ellora-caves": "ellora-caves", "dal-lake": "dal-lake-shikaras"},
         "JP": {"senso-ji-temple": "senso-ji", "great-buddha-of-kamakura": "kamakura-great-buddha", "hakone-lake-ashi": "lake-ashi", "blue-pond": "biei-blue-pond", "kumano-kodo": "kumano-kodo-trail", "todai-ji": "todai-ji", "shurijo-castle": "shuri-castle", "nikko-toshogu": "nikko-toshogu"}}[CC]
NOT_DRAWN = {"sand-museum-tottori", "hakone-shrine-torii", "miyajima-island-mount-misen"}   # near a drawn place, but their own stamps
drawn_slugs = {}
# The tracker also marks art the world list does not carry under this country (Tokyo Skytree, 2026-12-16): trust it only
# when the file is really on the server (one range request each; a handful per country).
import urllib.request
for r in tracker:
    art = (r.get("art") or "")[:-4]
    if not art or art in {w["art"] for w in world}: continue
    try:
        req = urllib.request.Request(f"https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/{art}.png", headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=60) as resp: live = resp.status in (200, 206)
    except Exception: live = False
    if live: world.append({"art": art, "name": r["name"], "same": [r["dbId"]] if r.get("dbId") else []})
for w in world:
    drawn_slugs[w["art"]] = w; drawn_slugs[ALIAS.get(w["art"], w["art"])] = w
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
# ── number: region order, world-famous → national → regional, in the file's order ───────────────────────────────────
rank = {"World-famous": 0, "National favorite": 1, "Regional favorite": 2}
places.sort(key=lambda p: (REGION_ORDER.index(p["region"]) if p["region"] in REGION_ORDER else 99, rank[p["tier"]]))
for i, p in enumerate(places, 1): p["n"] = i; p["file"] = p["slug"] + ".png"
json.dump({"country": COUNTRY, "cc": CC, "date": DAY, "places": places}, open(OUT / f"list-{DAY}.json", "w"), ensure_ascii=False, indent=1)
todo = [p for p in places if not p["drawn"]]; drawn = [p for p in places if p["drawn"]]
print(f"{COUNTRY}: {len(places)} places ({len(places) - added} curated + {added} from the tracker) · {len(drawn)} already drawn in the first thousand → {len(todo)} to draw")
print("  tiers:", dict(collections.Counter(p['tier'] for p in todo)), "· status:", dict(collections.Counter(p['status'] for p in todo)))
print("  left out (drawn):", ", ".join(f"{p['n']:03d} {p['name']}" for p in drawn))
# ── deliverables ────────────────────────────────────────────────────────────────────────────────────────────────────
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
COLS = [("No.", "n", 6), ("Place", "name", 34), ("Where", "where", 22), ("Area", "area", 22), ("Region", "region", 22), ("Tier", "tier", 17), ("Category", "category", 14), ("In our database", "status", 20), ("Database row", "row", 28), ("File", "file", 30)]
thin = Side(style="thin", color="DDDDDD"); HF = PatternFill("solid", fgColor="243447")
def sheet(ws, rows, title):
    ws.append([title]); ws["A1"].font = Font(name="Arial", bold=True, size=13)
    ws.append([f"GlobeSkimmers · {DAY} · places still to draw, numbered within the full series (world-famous first inside each region; numbers already drawn in the first thousand are skipped)"]); ws["A2"].font = Font(name="Arial", italic=True, size=9, color="66717D")
    ws.append([c[0] for c in COLS])
    for i, c in enumerate(COLS, 1):
        cell = ws.cell(row=3, column=i); cell.font = Font(name="Arial", bold=True, color="FFFFFF"); cell.fill = HF; ws.column_dimensions[get_column_letter(i)].width = c[2]
    for r in rows: ws.append([r.get(c[1]) or "" for c in COLS])
    for row in ws.iter_rows(min_row=4, max_row=ws.max_row, max_col=len(COLS)):
        for cell in row: cell.font = Font(name="Arial", size=10); cell.border = Border(bottom=thin)
    ws.freeze_panes = "A4"; ws.auto_filter.ref = f"A3:{get_column_letter(len(COLS))}{ws.max_row}"
wb = Workbook(); s = wb.active; s.title = "Summary"; allname = "All places"
s["A1"] = f"{COUNTRY} destination list — places still to draw"; s["A1"].font = Font(name="Arial", bold=True, size=14)
s["A2"] = f"As of {DAY}. Counts are formulas over the \"{allname}\" sheet. {len(drawn)} places already drawn in the first thousand are left out (their numbers are skipped)."; s["A2"].font = Font(name="Arial", italic=True, size=9, color="66717D")
s.append([]); s.append(["Count", "Formula result"]); s["A4"].font = Font(name="Arial", bold=True); s["B4"].font = Font(name="Arial", bold=True)
last = len(todo) + 3
for k, f in [("Places to draw", f"=COUNTA('{allname}'!B4:B{last})"), ("World-famous", f"=COUNTIF('{allname}'!F4:F{last},\"World-famous\")"), ("National favorites", f"=COUNTIF('{allname}'!F4:F{last},\"National favorite\")"), ("Regional favorites", f"=COUNTIF('{allname}'!F4:F{last},\"Regional favorite\")"),
             ("Stampable today", f"=COUNTIF('{allname}'!H4:H{last},\"Stampable today\")"), ("In the database, to promote", f"=COUNTIF('{allname}'!H4:H{last},\"In the database\")"), ("Not in the database, to insert", f"=COUNTIF('{allname}'!H4:H{last},\"Not in the database\")")]:
    s.append([k, f])
s.append([]); s.append(["By region", "Places"]); s[f"A{s.max_row}"].font = Font(name="Arial", bold=True); s[f"B{s.max_row}"].font = Font(name="Arial", bold=True)
for reg in REGION_ORDER:
    if any(p["region"] == reg for p in todo): s.append([reg, f"=COUNTIF('{allname}'!E4:E{last},A{s.max_row + 1})"])
s.append([]); s.append(["Already drawn in the first thousand (left out)"]); s[f"A{s.max_row}"].font = Font(name="Arial", bold=True)
for p in drawn: s.append([f"{p['n']:03d} {p['name']}", p["drawn"]])
for row in s.iter_rows(min_row=4, max_row=s.max_row):
    for cell in row:
        if not cell.font.bold: cell.font = Font(name="Arial", size=10)
s.column_dimensions["A"].width = 44; s.column_dimensions["B"].width = 30
sheet(wb.create_sheet(allname), todo, f"{COUNTRY} — {len(todo)} places to draw")
for reg in REGION_ORDER:
    sub = [p for p in todo if p["region"] == reg]
    if sub: sheet(wb.create_sheet(reg[:28].replace("/", "-").replace(":", "")), sub, f"{COUNTRY} — {reg} ({len(sub)})")
xlsx = DESK / f"Globeskimmers-{COUNTRY}-destinations-{DAY}.xlsx"; wb.save(xlsx)
esc = lambda v: html.escape(str(v or ""))
trs = "".join(f"<tr><td class=n>{p['n']}</td><td class=b>{esc(p['name'])}</td><td>{esc(p['where'])}</td><td>{esc(p['area'])}</td><td>{esc(p['region'])}</td><td>{esc(p['tier'])}</td><td>{esc(p['category'])}</td><td>{esc(p['status'])}</td></tr>" for p in todo)
tiers = collections.Counter(p["tier"] for p in todo); st = collections.Counter(p["status"] for p in todo)
page = f"""<!doctype html><meta charset="utf-8"><title>{COUNTRY} destinations — GlobeSkimmers</title><style>
@page{{size:letter landscape;margin:12mm 11mm}} body{{font-family:Helvetica,Arial,sans-serif;color:#1d2733;font-size:8.4px}}
h1{{font-size:17px;margin:0 0 4px}} p{{margin:0 0 4px;color:#4a5560}} table{{border-collapse:collapse;width:100%}}
thead th{{background:#243447;color:#fff;text-align:left;padding:4px 5px;font-size:8px}} thead{{display:table-header-group}}
td{{padding:2.5px 5px;border-bottom:.5px solid #ddd;vertical-align:top}} tr:nth-child(even) td{{background:#F6F1E7}}
td.n{{text-align:right;width:26px;color:#66717D}} td.b{{font-weight:700}} tr{{page-break-inside:avoid}}</style>
<h1>{COUNTRY} destination list — places still to draw</h1>
<p>As of {DAY}. {len(todo)} places, numbered within the full series of {len(places)} (world-famous first inside each region, the capital's region first). The {len(drawn)} places already drawn in the first thousand are left out and their numbers skipped: {esc(', '.join(p['name'] for p in drawn))}.</p>
<p>World-famous {tiers.get('World-famous', 0)} · National favorites {tiers.get('National favorite', 0)} · Regional favorites {tiers.get('Regional favorite', 0)} · Stampable today {st.get('Stampable today', 0)} · In the database {st.get('In the database', 0)} · Not in the database {st.get('Not in the database', 0)}</p>
<table><thead><tr><th>No.</th><th>Place</th><th>Where</th><th>Area</th><th>Region</th><th>Tier</th><th>Category</th><th>In our database</th></tr></thead><tbody>{trs}</tbody></table>"""
htmlp = OUT / f"list-{DAY}.html"; htmlp.write_text(page, encoding="utf-8")
pdf = DESK / f"Globeskimmers-{COUNTRY}-destinations-{DAY}.pdf"
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", f"file://{htmlp}"], capture_output=True)
htmlp.unlink(missing_ok=True); print("  →", xlsx.name, "·", pdf.name, f"({pdf.stat().st_size // 1024} KB)")
