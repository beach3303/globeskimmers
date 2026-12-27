#!/usr/bin/env python3
"""The founder's country art series beyond the Philippines and China (Japan and India first, 2026-12-20) → the app.

  python3 scripts/stamp-art/country-art.py register <folder> <CC> [--rename slug=file …]
      Writes scripts/stamp-art/<folder>/art-index.json: every list place whose art is on the server (squared in
      Claude outputs/stamp-ready/, not in its hold.json, answering 200 on the worker), the database row that IS the
      place, and any same-named rows within 10 km. A place's row is the list's own `row`, else the row its country SQL
      inserts (source_id = the list slug). --rename gives a place a file name that is not its slug (a generic name like
      national-museum would otherwise hand India's art to every National Museum on Earth until phones have the guard).
  python3 scripts/stamp-art/country-art.py build
      Reads every scripts/stamp-art/*/art-index.json and writes src/lib/stampArtCountries.js:
        XS_BY_ID  row id → file      XS_ALIAS  name slug → file      XS_ONLY  file → [row ids]      XS_CC  file → [CC]
      src/lib/stampArt.js consults these after the Philippine, China and world indexes, so nothing that works today moves.
"""
import glob, hashlib, json, math, os, re, sys, unicodedata, urllib.request
from concurrent.futures import ThreadPoolExecutor

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
S = os.path.join(REPO, "scripts", "stamp-art")
READY = os.path.join(REPO, "Claude outputs", "stamp-ready")
OUT = os.path.join(REPO, "src", "lib", "stampArtCountries.js")
SERVE = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"

# France's overseas regions: a stamp there carries the territory's own code (src/lib/countries.js: "french polynesia" → PF)
OVERSEAS = {"French Polynesia": "PF", "Réunion": "RE", "Guadeloupe": "GP", "Martinique": "MQ", "New Caledonia": "NC", "French Guiana": "GF"}

def slug(s):  # same rule as src/lib/stampArt.js
    s = unicodedata.normalize("NFKD", str(s or "")); s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "").replace("œ", "oe").replace("æ", "ae").strip()
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))

def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))

def live(file):
    try:
        # GET, not HEAD: the worker answers HEAD with 404 (2026-12-20); one byte is enough
        req = urllib.request.Request(SERVE + file + ".png", headers={"User-Agent": UA, "Range": "bytes=0-0"})
        return urllib.request.urlopen(req, timeout=20).status in (200, 206)
    except Exception:
        return False

def register(folder, cc, renames):
    here = os.path.join(S, folder)
    doc = json.load(open(sorted(glob.glob(os.path.join(here, "list-*.json")))[-1]))
    db = json.load(open(sorted(glob.glob(os.path.join(here, "db-*.json")))[-1]))
    db = db if isinstance(db, list) else db.get("rows", [])
    sql = "\n".join(open(f).read() for f in sorted(glob.glob(os.path.join(here, "d1-*.sql"))))
    # every row the country SQL inserts: source_id (the list slug) → [(id, lat, lng)]. A list can name two places alike
    # (the US has two State Streets); each place takes the inserted row nearest to its own pin, never a row 10 km off.
    inserted = {}
    for m in re.finditer(r"INSERT OR IGNORE INTO attractions .*? VALUES \('([^']+)','(?:[^']|'')*','[^']*',(-?[\d.]+),(-?[\d.]+),.*?'stamp_art','([^']+)'", sql):
        inserted.setdefault(m.group(4), []).append((m.group(1), float(m.group(2)), float(m.group(3))))
    hold = set(json.load(open(os.path.join(READY, "hold.json")))) if os.path.exists(os.path.join(READY, "hold.json")) else set()
    # --rename takes slug=file, or n:<list number>=file when the list uses one slug for two places
    file_of = lambda p: renames.get(f"n:{p['n']}") or renames.get(p["slug"]) or p["slug"]
    # row-doubts.json (an audit of the list's pins and rows): a place whose matched row is another place's never takes a row id;
    # its art is found by name only, until the pins are fixed
    dpath = os.path.join(here, "row-doubts.json")
    dj = json.load(open(dpath)) if os.path.exists(dpath) else {}
    doubt = set(dj.get("doubt_rows", {}))
    badpin = set(dj.get("pin_outside_state", []))   # never look for same-named rows around a pin that is in the wrong state
    # rows the DB holds with no country (wikidata:Q482423 Hwaseong Fortress beside the list's own icon:Q482423) never reach a
    # country's snapshot; they join the same-name scan below, which only takes them within 10 km of the place
    seen = {r.get("id") for r in db}
    for snap in glob.glob(os.path.join(S, "*", "db-*.json")):
        sj = json.load(open(snap)); sj = sj if isinstance(sj, list) else sj.get("rows", [])
        for r in sj:
            if not r.get("country") and r.get("id") not in seen: seen.add(r.get("id")); db.append(r)
    # first-thousand rows (art-matches.json "same" + "insert") keep their own art: the same-name scan never claims one
    # (2026-12-26: the US Thousand Islands drawing took icon:Q1050549, the Canadian first-thousand row, 9 km off)
    am = json.load(open(os.path.join(S, "art-matches.json")))["places"]
    first = {i for m in am if m.get("art") for i in (m.get("same") or []) + ([m["insert"]["id"]] if isinstance(m.get("insert"), dict) and m["insert"].get("id") else [])}
    todo = [p for p in doc["places"] if not p.get("drawn") and p["slug"] not in hold and file_of(p) not in hold]
    files = {p["n"]: file_of(p) for p in todo}
    with ThreadPoolExecutor(12) as ex: up = dict(zip(files.values(), ex.map(live, files.values())))
    index, missing = {}, []
    for p in todo:
        f = files[p["n"]]
        if not up.get(f): missing.append(f); continue
        rid = None if str(p["n"]) in doubt else p.get("row")
        if str(p["n"]) in doubt: pass
        elif not rid and p.get("lat") is not None:
            near = [(km(float(p["lat"]), float(p["lng"]), la, lo), i) for i, la, lo in inserted.get(p["slug"], [])]
            near = sorted(x for x in near if x[0] <= 10)
            rid = near[0][1] if near else None
        elif not rid and len(inserted.get(p["slug"], [])) == 1:
            rid = inserted[p["slug"]][0][0]
        ids = {rid} if rid else set()
        row = next((r for r in db if r.get("id") == rid), None)
        # a re-pinned place (pin_src repin-…) is searched around its corrected pin, never around the row snapshot's old spot
        repinned = str(p.get("pin_src") or "").startswith("repin")
        lat, lng = (row.get("lat"), row.get("lng")) if row and not repinned else (p.get("lat"), p.get("lng"))
        names = {slug(p["name"]), p["slug"], f} | ({slug(row["name"])} if row else set())
        if lat is not None and str(p["n"]) not in doubt and str(p["n"]) not in badpin:
            for r in db:
                if r.get("id") in ids or r.get("id") in first or r.get("lat") is None or slug(r.get("name")) not in names: continue
                if km(float(lat), float(lng), float(r["lat"]), float(r["lng"])) <= 10: ids.add(r["id"])
        rownames = sorted({r["name"] for r in db if r.get("id") in ids and r.get("name")})
        src = os.path.join(READY, f + ".png")   # the uploaded bytes (the server's etag equals this md5) — the protected record
        md5 = hashlib.md5(open(src, "rb").read()).hexdigest() if os.path.exists(src) else None
        index[f] = {"slug": p["slug"], "n": p["n"], "name": p["name"], "id": rid, "ids": sorted(ids), "rownames": rownames, "art_md5": md5,
                    # a file that carries its city (union-station-los-angeles) names a place that shares its name:
                    # the app finds it by row id or by name + city, never by the bare name
                    **({"renamed": True, "city": p.get("where") or "", "area": p.get("area") or ""} if f != p["slug"] else {}),
                    # an overseas region (Tahiti, Réunion…) reads as its own country on a phone: accept both codes
                    **({"ccs": [cc, OVERSEAS[p.get("area")]]} if p.get("area") in OVERSEAS else {})}
    out = {"cc": cc, "country": doc.get("country"), "list": os.path.basename(sorted(glob.glob(os.path.join(here, "list-*.json")))[-1]), "files": index}
    json.dump(out, open(os.path.join(here, "art-index.json"), "w"), ensure_ascii=False, indent=1)
    noid = [f for f, v in index.items() if not v["ids"]]
    print(f"{folder}: {len(index)} files registered · {len(missing)} not live yet · {len(noid)} without a row id")
    if missing: print("  not live:", " ".join(missing[:40]))
    if noid: print("  no row (art by name, inside the country only):", " ".join(noid[:40]))

def build():
    BY_ID, ALIAS, ONLY, CC, taken = {}, {}, {}, {}, {}
    for path in sorted(glob.glob(os.path.join(S, "*", "art-index.json"))):
        doc = json.load(open(path)); cc = doc["cc"]
        for f, v in doc["files"].items():
            for i in v["ids"]: BY_ID.setdefault(i, f)
            if v["ids"]: ONLY[f] = v["ids"]   # an empty list would refuse every row (the guard reads it as "none of these")
            CC[f] = v.get("ccs") or [cc]
            if v.get("renamed"): continue   # a shared name (Union Station, Hôtel de Ville) never points at one city's art
            for nm in {slug(v["name"]), v["slug"], *[slug(x) for x in v["rownames"]]}:
                if nm and nm != f: taken.setdefault(nm, set()).add(f)
            ALIAS[f] = f
    # a name that is already another series' art file (eiffel-tower: a Paris, Texas row is named "Eiffel Tower") never points
    # here — the app reads this index last, so such an alias would beat nothing but could refuse the real one by country
    older = set()
    for js in ("stampArtIndex.js", "stampArtChina.js", "stampArtPhilippines.js"):
        src = open(os.path.join(REPO, "src", "lib", js)).read()
        for block in re.findall(r"export const \w+_(?:CC|ONLY) = \{(.*?)\n\};", src, re.S):
            older |= set(re.findall(r'^\s*"([^"]+)":', block, re.M))
    # a name two places share (two Jama Masjids) points at neither; the row id still finds each one. Nor does a name the
    # world's rows share (Cathedral, Aquarium, Chinatown: 3+ rows in the database snapshots) — only a row id finds those
    common = {}
    for snap in glob.glob(os.path.join(S, "*", "db-*.json")):
        sj = json.load(open(snap)); sj = sj if isinstance(sj, list) else sj.get("rows", [])
        for r in sj: common.setdefault(slug(r.get("name")), set()).add(r.get("id"))
    for nm, fs in taken.items():
        if len(fs) == 1 and nm not in ALIAS and nm not in older and len(common.get(nm, ())) < 3: ALIAS[nm] = next(iter(fs))
    fmt = lambda o: "\n".join(f"  {json.dumps(k)}: {json.dumps(o[k], ensure_ascii=False)}," for k in sorted(o))
    series = sorted({json.load(open(p))["country"] for p in glob.glob(os.path.join(S, "*", "art-index.json"))})
    js = f"""// GENERATED by scripts/stamp-art/country-art.py build from scripts/stamp-art/*/art-index.json
// (the founder's country series after the Philippines and China: {", ".join(series)}; {len(CC)} files). Do not edit by hand.
export const XS_BY_ID = {{
{fmt(BY_ID)}
}};
export const XS_ALIAS = {{
{fmt(ALIAS)}
}};
export const XS_ONLY = {{
{fmt(ONLY)}
}};
export const XS_CC = {{
{fmt(CC)}
}};
"""
    open(OUT, "w").write(js)
    print(f"{os.path.relpath(OUT, REPO)}: {len(CC)} files · {len(BY_ID)} row ids · {len(ALIAS)} names")

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "register":
        renames = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--rename") + 1:]) if "--rename" in sys.argv else {}
        register(sys.argv[2], sys.argv[3].upper(), renames)
    elif cmd == "build": build()
