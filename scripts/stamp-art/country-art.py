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
    inserted = {m.group(2): m.group(1) for m in re.finditer(r"INSERT OR IGNORE INTO attractions .*? VALUES \('([^']+)',.*?'stamp_art','([^']+)'", sql)}
    hold = set(json.load(open(os.path.join(READY, "hold.json")))) if os.path.exists(os.path.join(READY, "hold.json")) else set()
    todo = [p for p in doc["places"] if not p.get("drawn") and p["slug"] not in hold]
    files = {p["slug"]: renames.get(p["slug"], p["slug"]) for p in todo}
    with ThreadPoolExecutor(12) as ex: up = dict(zip(files.values(), ex.map(live, files.values())))
    index, missing = {}, []
    for p in todo:
        f = files[p["slug"]]
        if not up.get(f): missing.append(f); continue
        rid = p.get("row") or inserted.get(p["slug"])
        ids = {rid} if rid else set()
        row = next((r for r in db if r.get("id") == rid), None)
        lat, lng = (row.get("lat"), row.get("lng")) if row else (p.get("lat"), p.get("lng"))
        names = {slug(p["name"]), p["slug"], f} | ({slug(row["name"])} if row else set())
        if lat is not None:
            for r in db:
                if r.get("id") in ids or r.get("lat") is None or slug(r.get("name")) not in names: continue
                if km(float(lat), float(lng), float(r["lat"]), float(r["lng"])) <= 10: ids.add(r["id"])
        rownames = sorted({r["name"] for r in db if r.get("id") in ids and r.get("name")})
        src = os.path.join(READY, f + ".png")   # the uploaded bytes (the server's etag equals this md5) — the protected record
        md5 = hashlib.md5(open(src, "rb").read()).hexdigest() if os.path.exists(src) else None
        index[f] = {"slug": p["slug"], "n": p["n"], "name": p["name"], "id": rid, "ids": sorted(ids), "rownames": rownames, "art_md5": md5}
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
            CC[f] = [cc]
            for nm in {slug(v["name"]), v["slug"], *[slug(x) for x in v["rownames"]]}:
                if nm and nm != f: taken.setdefault(nm, set()).add(f)
            ALIAS[f] = f
    # a name two places share (two Jama Masjids) points at neither; the row id still finds each one
    for nm, fs in taken.items():
        if len(fs) == 1 and nm not in ALIAS: ALIAS[nm] = next(iter(fs))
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
