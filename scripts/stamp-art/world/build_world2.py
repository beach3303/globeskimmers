# Deep world list: curated favorites + every place the app can stamp today (world/national/regional rows), minus art already on the server.
import json, re, sys, os, unicodedata, time, urllib.request, threading
from collections import defaultdict, Counter
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import world_data as W1
REPO = "/Users/lobster/Developer/globeskimmers"; COUNTRIES = W1.COUNTRIES
def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "")) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
def grab_obj(path, name):
    t = open(path).read(); i = t.index(name + " = {"); d = 0
    for j in range(i + len(name) + 3, len(t)):
        if t[j] == "{": d += 1
        elif t[j] == "}":
            d -= 1
            if d == 0: break
    return dict(re.findall(r'"([^"]+)"\s*:\s*"([^"]+)"', t[i + len(name) + 3: j + 1]))
ALIAS = grab_obj(f"{REPO}/src/lib/stampArt.js", "const ALIAS"); ART_ALIAS = grab_obj(f"{REPO}/src/lib/stampArtIndex.js", "export const ART_ALIAS")
am = json.load(open(f"{REPO}/scripts/stamp-art/art-matches.json"))["places"]
ART_BY_ID = {i: p["art"] for p in am if p.get("art") for i in (p.get("same") or [])}
inv = json.load(open(f"{S}/uploaded-inventory.json")); LIVE = {i["file"][:-4] for i in inv if i["file"]}
INV_BY_NAME = {slug(i["name"]): i["file"][:-4] for i in inv if i["file"]}
NAMES = {"united states":"US","canada":"CA","japan":"JP","italy":"IT","philippines":"PH","france":"FR","united kingdom":"GB","mexico":"MX","switzerland":"CH","thailand":"TH","turkey":"TR","china":"CN","australia":"AU","spain":"ES","vietnam":"VN","united arab emirates":"AE","south korea":"KR","austria":"AT","malaysia":"MY","germany":"DE","india":"IN","saudi arabia":"SA","netherlands":"NL","singapore":"SG","egypt":"EG","czech republic":"CZ","south africa":"ZA","morocco":"MA","brazil":"BR","taiwan":"TW","new zealand":"NZ","greece":"GR","portugal":"PT","argentina":"AR","poland":"PL","peru":"PE","hong kong":"HK","hong kong (territory)":"HK","indonesia":"ID","croatia":"HR","colombia":"CO","kenya":"KE","tunisia":"TN","ireland":"IE","norway":"NO","ethiopia":"ET","iceland":"IS","algeria":"DZ","namibia":"NA","tanzania":"TZ","chile":"CL","hungary":"HU","belgium":"BE","nepal":"NP","israel":"IL","ghana":"GH","mauritius":"MU","costa rica":"CR","cambodia":"KH","sri lanka":"LK","jordan":"JO","ecuador":"EC","qatar":"QA","rwanda":"RW","macau":"MO","macao":"MO","maldives":"MV","uzbekistan":"UZ","dominican republic":"DO","puerto rico":"PR","guatemala":"GT","jamaica":"JM","cuba":"CU","panama":"PA","bahamas":"BS","uruguay":"UY","bolivia":"BO","zimbabwe":"ZW","fiji":"FJ","french polynesia":"PF","samoa":"WS","cook islands":"CK","vanuatu":"VU","palau":"PW"}
TIER = {"world": "World-famous", "national": "National favorite", "regional": "Regional favorite"}
TOPIC_CITY = re.compile(r"(sites of|cultures of|tombs of|along the|biomes|minority|sacred|imperial tombs|national parks of|castles of)", re.I)
CAT = {"historic": "heritage", "religious": "temple", "nature": "nature", "cultural": "heritage", "entertainment": "theme park", "urban": "district", "scenic": "viewpoint"}

# ---- 1. the app's stampable rows, cleaned and deduped ----
db = json.load(open(f"{REPO}/scripts/film-spots/.cache/attractions_export.json"))["rows"]
tracked = {cc for cs in COUNTRIES.values() for (_, cc, *_r) in cs}
PRIO = {"icon": 0, "curated": 1, "wikidata": 2, "auto": 3, "wv": 4}; SCOPE_RANK = {"world": 0, "national": 1, "regional": 2}
by_cc = defaultdict(list)
for r in db:
    c = str(r.get("country", "")).strip(); cc = c.upper() if len(c) == 2 else NAMES.get(c.lower())
    if cc not in tracked or r.get("scope") not in SCOPE_RANK or r.get("tier") == "secret": continue
    name = re.sub(r"\s+", " ", str(r["name"]).replace("—", "–")).strip()
    if not name or len(name) > 90: continue
    by_cc[cc].append(dict(id=r["id"], name=name, city=("" if TOPIC_CITY.search(str(r.get("city") or "")) else str(r.get("city") or "")), scope=r["scope"], qid=r.get("qid"), category=CAT.get(str(r.get("category") or ""), str(r.get("category") or ""))))
def dedupe(items):
    items.sort(key=lambda x: (SCOPE_RANK[x["scope"]], PRIO.get(x["id"].split(":")[0], 9), x["name"]))
    seen_q, seen_s, out = set(), set(), []
    for x in items:
        k = slug(x["name"])
        if (x["qid"] and x["qid"] in seen_q) or k in seen_s: continue
        if x["qid"]: seen_q.add(x["qid"])
        seen_s.add(k); out.append(x)
    return out
for cc in by_cc: by_cc[cc] = dedupe(by_cc[cc])

# ---- 2. curated favorites: the world lists (probed on 11-15) + the full Philippines and China lists ----
world = json.load(open(f"{S}/world-rows.json"))
ph = json.load(open(f"{REPO}/scripts/stamp-art/philippines/list-2026-11-13.json")); ph_full = ph["top"] + ph["next"]
cn_full = json.load(open(f"{REPO}/scripts/stamp-art/china/list-2026-11-14.json"))
TIERMAP = {"W": "World-famous", "N": "National favorite", "R": "Regional favorite"}
curated = defaultdict(list)
for r in world:
    if r["cc"] in ("PH", "CN"): continue
    curated[r["cc"]].append(dict(name=r["name"], where=r["where"], category=r["category"], file=r["file"], tier=("National favorite" if r["type"] == "Tourist favorite" else "Regional favorite"), dbId="", probed_art=r["art"]))
for cc, lst in (("PH", ph_full), ("CN", cn_full)):
    for p in lst:
        art = p.get("art") or ""
        curated[cc].append(dict(name=p["name"], where=p["where"], category=p["category"], file=p["file"], tier=TIERMAP[p["tier"]], dbId=p.get("dbId") or "", probed_art=("" if art.startswith("shares") else art)))

# ---- 3. merge: curated first, then the app rows they did not cover ----
STRIP = re.compile(r"^(the-)|-(national-park|national-forest|temple|shrine|castle|palace|cathedral|church|mosque|museum|beach|island|lake|falls|waterfall|bridge|tower|square|market|park|gardens|garden|old-town|ancient-town)$")
def core(n): return STRIP.sub("", slug(n))
entries = []
for continent, cs in COUNTRIES.items():
    for rank, (country, cc, *_r) in enumerate(sorted(cs, key=lambda x: -x[3]), 1):
        rows_db = by_cc.get(cc, []); used = set()
        by_id = {x["id"]: x for x in rows_db}; by_slug = {slug(x["name"]): x for x in rows_db}; by_core = defaultdict(list)
        for x in rows_db: by_core[core(x["name"])].append(x)
        out = []
        for c in curated.get(cc, []):
            m = by_id.get(c["dbId"]) or by_slug.get(slug(c["name"]))
            if not m:
                cands = [x for x in by_core.get(core(c["name"]), []) if not c["where"] or not x["city"] or slug(x["city"]) in slug(c["where"]) or slug(c["where"]) in slug(x["city"])]
                m = cands[0] if len(cands) == 1 else None
            if m: used.add(m["id"])
            out.append(dict(continent=continent, rank=rank, country=country, cc=cc, tier=(TIER[m["scope"]] if m else c["tier"]), source=("In the app today" if m else "Needs a database row"), name=c["name"], where=c["where"], category=c["category"], file=c["file"], dbId=(m["id"] if m else c["dbId"]), probed_art=c["probed_art"], curated=True))
        for x in rows_db:
            if x["id"] in used: continue
            out.append(dict(continent=continent, rank=rank, country=country, cc=cc, tier=TIER[x["scope"]], source="In the app today", name=x["name"], where=x["city"], category=x["category"], file=slug(x["name"]) + ".png", dbId=x["id"], probed_art=None, curated=False))
        order = {"World-famous": 0, "National favorite": 1, "Regional favorite": 2}
        out.sort(key=lambda e: (order[e["tier"]], not e["curated"], e["name"]))
        for i, e in enumerate(out, 1): e["n"] = i
        entries += out

# ---- 4. art already on the server: known inventory first, then a live probe of the rest ----
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
BASE = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/"; CACHE = f"{S}/probe-cache.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}; n_done = [0]; LOCK = threading.Lock()
def probe(sl):
    if sl in cache: return cache[sl]
    code = 0
    for _ in range(3):
        try:
            req = urllib.request.Request(BASE + sl + ".png", headers={"User-Agent": UA, "Range": "bytes=0-0"})
            with urllib.request.urlopen(req, timeout=20) as r: code = r.status
        except urllib.error.HTTPError as e: code = e.code
        except Exception: code = 0; time.sleep(1); continue
        break
    with LOCK:
        cache[sl] = code; n_done[0] += 1; snap = dict(cache) if n_done[0] % 500 == 0 else None
    if snap:
        json.dump(snap, open(CACHE + ".tmp", "w")); os.replace(CACHE + ".tmp", CACHE)
    return code
NOT_SAME = {("KR", "Seongsan Ilchulbong"): "jeju-island", ("KH", "Koh Rong Samloem"): "koh-rong", ("FJ", "Yasawa Islands"): "fiji-islands"}
def cands(e):
    s = e["file"][:-4]; c = [s]
    for m in (ALIAS.get(s), ART_ALIAS.get(s), ART_BY_ID.get(e["dbId"]), INV_BY_NAME.get(slug(e["name"]))):
        if m: c.append(m)
    c2 = STRIP.sub("", s)
    if c2 and c2 != s: c.append(c2)
    seen = []; [seen.append(x) for x in c if x and x not in seen]; return seen
for e in entries: e["cands"] = cands(e)
to_probe = sorted({c for e in entries if e["probed_art"] is None for c in e["cands"] if c not in cache and c not in LIVE})
print("entries:", len(entries), "| slugs to probe:", len(to_probe))
with ThreadPoolExecutor(20) as ex: list(ex.map(probe, to_probe))
json.dump(cache, open(CACHE + ".tmp", "w")); os.replace(CACHE + ".tmp", CACHE)
for e in entries:
    if e["probed_art"]: e["art"] = e["probed_art"]; continue
    skip = NOT_SAME.get((e["cc"], e["name"]))
    hit = next((c for c in e["cands"] if c != skip and (c in LIVE or cache.get(c) == 200)), None)
    e["art"] = (hit + ".png") if hit else ""
    del e["probed_art"]
for e in entries: e.pop("probed_art", None); e.pop("cands", None)
json.dump(entries, open(f"{S}/world-rows2.json", "w"), ensure_ascii=False, indent=1)
tot = Counter(); 
for e in entries: tot["all"] += 1; tot["drawn" if e["art"] else "to draw"] += 1; tot[e["source"]] += 1
print(dict(tot))
for continent, cs in COUNTRIES.items():
    sub = [e for e in entries if e["continent"] == continent]
    print(f"  {continent}: {len(sub)} places, {sum(1 for e in sub if not e['art'])} to draw, {sum(1 for e in sub if e['art'])} drawn")
