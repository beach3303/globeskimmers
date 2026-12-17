import json, re, sys, os, unicodedata, shutil, time
from collections import defaultdict, Counter
from concurrent.futures import ThreadPoolExecutor
import urllib.request
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import world_data as W1, world_data2 as W2
REPO = "/Users/lobster/Developer/globeskimmers"
COUNTRIES = W1.COUNTRIES; PLACES = dict(W1.PLACES); PLACES.update(W2.PLACES)

# ---------- slug + aliases (same rules as src/lib/stampArt.js) ----------
def slug(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode()
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
def grab_obj(path, name):
    t = open(path).read(); i = t.index(name + " = {")
    d = 0; j = i + len(name) + 3
    for j in range(j, len(t)):
        if t[j] == "{": d += 1
        elif t[j] == "}":
            d -= 1
            if d == 0: break
    body = t[i + len(name) + 3: j + 1]
    return dict(re.findall(r'"([^"]+)"\s*:\s*"([^"]+)"', body))
ALIAS = grab_obj(f"{REPO}/src/lib/stampArt.js", "const ALIAS")
ART_ALIAS = grab_obj(f"{REPO}/src/lib/stampArtIndex.js", "export const ART_ALIAS")
art_matches = json.load(open(f"{REPO}/scripts/stamp-art/art-matches.json"))["places"]
ART_BY_CC = defaultdict(list)
for p in art_matches: ART_BY_CC[p.get("cc")].append(p)

# ---------- resolve PH / CN names from the curated lists ----------
ph = json.load(open(f"{REPO}/scripts/stamp-art/philippines/list-2026-11-13.json"))
ph_all = {p["name"]: p for k in ("top", "next", "beyond") for p in ph[k]}
cn_all = {p["name"]: p for p in json.load(open(f"{REPO}/scripts/stamp-art/china/list-2026-11-14.json"))}
def resolve(cc, items):
    out = []
    for it in items:
        if isinstance(it, tuple): name, where, cat = it; file = slug(name) + ".png"
        else:
            src = (ph_all if cc == "PH" else cn_all).get(it)
            if not src: raise SystemExit(f"{cc}: '{it}' not in the curated list")
            name, where, cat, file = src["name"], src["where"], src["category"], src["file"]
        out.append(dict(name=name, where=where, category=cat, file=file))
    return out

# ---------- what is on the server: probe every candidate slug ----------
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
BASE = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/"
CACHE = f"{S}/probe-cache.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def probe(sl):
    if sl in cache: return cache[sl]
    for attempt in range(3):
        try:
            req = urllib.request.Request(BASE + sl + ".png", headers={"User-Agent": UA, "Range": "bytes=0-0"})
            with urllib.request.urlopen(req, timeout=20) as r: code = r.status
        except urllib.error.HTTPError as e: code = e.code
        except Exception: code = 0; time.sleep(1); continue
        break
    cache[sl] = code; return code
def candidates(cc, name, file):
    s = file[:-4]; c = [s]
    for m in (ALIAS.get(s), ART_ALIAS.get(s)):
        if m: c.append(m)
    core = re.sub(r"-(national-park|national-forest|historical-park|temple|shrine|palace|castle|beach|island|lake|cathedral|church|mosque|museum)$", "", s)
    if core != s: c.append(core)
    if "national-park" not in s and ("park" not in s): c.append(s + "-national-park")
    # the 1,000-list entry for the same place in the same country (its art slug may differ from the name)
    for p in ART_BY_CC.get(cc, []):
        if slug(p["name"]) == s or slug(p["name"]).startswith(s + "-") or s.startswith(slug(p["name"]) + "-") and len(slug(p["name"])) > 5:
            c.append(p["art"])
    seen = []; [seen.append(x) for x in c if x and x not in seen]
    return seen

rows = []
for continent, cs in COUNTRIES.items():
    for rank, (country, cc, sub, arr, year, basis, approx) in enumerate(sorted(cs, key=lambda x: -x[3]), 1):
        spec = PLACES[cc]
        for typ, key in (("Tourist favorite", "t"), ("Local favorite", "l")):
            for n, pl in enumerate(resolve(cc, spec[key]), 1):
                rows.append(dict(continent=continent, rank=rank, country=country, cc=cc, type=typ, n=n, **pl, cands=candidates(cc, pl["name"], pl["file"])))
all_slugs = sorted({c for r in rows for c in r["cands"]})
print("places:", len(rows), "| slugs to probe:", len(all_slugs), "| cached:", sum(1 for s in all_slugs if s in cache))
with ThreadPoolExecutor(16) as ex: list(ex.map(probe, [s for s in all_slugs if s not in cache]))
json.dump(cache, open(CACHE, "w"))
# Reviewed 2026-11-15: these server files are a DIFFERENT place that merely shares a name root — keep the place in the to-draw list.
NOT_SAME = {("KR", "Seongsan Ilchulbong"): "jeju-island", ("KH", "Koh Rong Samloem"): "koh-rong", ("FJ", "Yasawa Islands"): "fiji-islands"}
for r in rows:
    skip = NOT_SAME.get((r["cc"], r["name"]))
    hit = next((c for c in r["cands"] if cache.get(c) == 200 and c != skip), None)
    r["art"] = (hit + ".png") if hit else ""
print("already on the server:", sum(1 for r in rows if r["art"]), "| still to draw:", sum(1 for r in rows if not r["art"]))
json.dump(rows, open(f"{S}/world-rows.json", "w"), ensure_ascii=False, indent=1)
