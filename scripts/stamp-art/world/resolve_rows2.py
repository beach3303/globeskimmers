# Pass 2: resolve the "Needs a database row" places. Wikidata (polite: 2 threads, Retry-After, failures not
# cached), stricter candidate filters, robust city centroids, tighter "same row" rules, Nominatim fallback,
# area-based "you are here" radii. Writes d1-world-rows.sql, resolution2.json, review.txt.
import json, os, sys, re, math, time, threading, unicodedata, urllib.request, urllib.parse
from collections import defaultdict, Counter
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
import world_data as W1
REPO = "/Users/lobster/Developer/globeskimmers"; COUNTRIES = W1.COUNTRIES
def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "")) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
CC_Q = {"US":"Q30","GB":"Q145","FR":"Q142","DE":"Q183","IT":"Q38","ES":"Q29","PT":"Q45","NL":"Q55","BE":"Q31","CH":"Q39","AT":"Q40","CZ":"Q213","PL":"Q36","HU":"Q28","HR":"Q224","GR":"Q41","TR":"Q43","IE":"Q27","NO":"Q20","IS":"Q189","JP":"Q17","CN":"Q148","HK":"Q8646","MO":"Q14773","TW":"Q865","KR":"Q884","TH":"Q869","MY":"Q833","SG":"Q334","ID":"Q252","VN":"Q881","KH":"Q424","PH":"Q928","IN":"Q668","LK":"Q854","NP":"Q837","MV":"Q826","AE":"Q878","SA":"Q851","QA":"Q846","JO":"Q810","IL":"Q801","UZ":"Q265","MX":"Q96","CA":"Q16","DO":"Q786","PR":"Q1183","GT":"Q774","JM":"Q766","CR":"Q800","CU":"Q241","PA":"Q804","BS":"Q778","BR":"Q155","AR":"Q414","CO":"Q739","CL":"Q298","PE":"Q419","UY":"Q77","EC":"Q736","BO":"Q750","MA":"Q1028","EG":"Q79","TN":"Q948","ZA":"Q258","DZ":"Q262","KE":"Q114","TZ":"Q924","ZW":"Q954","MU":"Q1027","GH":"Q117","RW":"Q1037","NA":"Q1030","ET":"Q115","AU":"Q408","NZ":"Q664","FJ":"Q712","PF":"Q30971","WS":"Q683","CK":"Q26988","VU":"Q686","PW":"Q695"}
ACCEPT = defaultdict(set)
for cc, q in CC_Q.items(): ACCEPT[cc].add(q)
ACCEPT["IT"].add("Q237"); ACCEPT["HK"].add("Q148"); ACCEPT["MO"].add("Q148"); ACCEPT["PR"].add("Q30"); ACCEPT["PF"].add("Q142"); ACCEPT["CK"].add("Q664"); ACCEPT["IL"].add("Q219060")
NAME_DB = {"TR": "Turkey", "CZ": "Czech Republic", "HK": "Hong Kong", "MO": "Macau", "TW": "Taiwan", "PR": "Puerto Rico"}
COUNTRY_NAME = {cc: (NAME_DB.get(cc) or country) for cs in COUNTRIES.values() for (country, cc, *_r) in cs}
RADIUS = {"beach": 1500, "island": 3000, "lake": 1500, "mountain": 2500, "national park": 6000, "falls": 600, "theme park": 900, "park": 600, "garden": 600, "viewpoint": 600, "district": 500, "old town": 500, "street": 500, "market": 300, "square": 250, "desert": 5000, "glacier": 3000, "fjord": 5000, "canyon": 3000, "reef": 3000, "village": 800, "campus": 800, "stadium": 400, "waterfront": 600, "wildlife": 800, "hot spring": 400, "farm": 1000, "river": 1500, "volcano": 3000, "grassland": 5000, "grottoes": 400, "heritage": 300, "ruins": 500, "wall": 800, "skyline": 500, "cave": 400, "pier": 300, "gorge": 2500, "bay": 2000, "peninsula": 3000, "valley": 3000, "town": 800, "city": 1500, "archipelago": 5000, "lagoon": 800, "dunes": 2000, "forest": 2000, "marsh": 3000, "diving": 1500, "snorkeling": 1000, "marine": 2000, "sandbar": 800, "atoll": 5000, "springs": 400, "hot springs": 400, "rice terraces": 2000, "terraces": 2000, "waterfalls": 600, "cliffs": 1500, "rock formation": 500, "rock formations": 800, "dive site": 1500, "nature": 1500, "nature park": 1500, "nature reserve": 3000, "wetland": 3000, "hiking": 2500, "trail": 2500, "scenic area": 2500, "geopark": 3000, "coast": 2000, "harbor": 600, "harbour": 600, "promenade": 800, "boardwalk": 600, "night market": 300, "food": 250, "winery": 600, "vineyards": 2500, "ski resort": 3000, "zoo": 600, "aquarium": 300, "safari": 3000, "wildlife sanctuary": 3000, "sanctuary": 1500, "waterpark": 500, "water park": 500, "amusement park": 900, "resort": 800}
NAME_HINT = [(r"\b(islands|archipelago|group of islands)\b", 5000), (r"\bisland\b", 3000), (r"\bnational park\b", 6000), (r"\b(grassland|desert|dunes|plateau)\b", 5000), (r"\b(lake|lagoon|bay|reservoir)\b", 1500), (r"\b(mount|mountain|mountains|peak|volcano|hill|hills|highlands|glacier|valley|gorge|canyon)\b", 2500), (r"\b(beach|cove|coast|corniche)\b", 1500), (r"\b(forest|wetland|marsh|sanctuary|reserve|safari|wildlife)\b", 2000), (r"\b(old town|ancient town|ancient city|village|quarter|district|precinct|concession)\b", 800), (r"\b(river|falls|waterfall|canal)\b", 800), (r"\b(reef|atoll|shoal|sandbar)\b", 2000), (r"\b(terraces|rice terraces)\b", 2000), (r"\b(strait|bosphorus|bosporus|channel|sound|delta)\b", 6000)]
NAMES = {"united states":"US","canada":"CA","japan":"JP","italy":"IT","philippines":"PH","france":"FR","united kingdom":"GB","mexico":"MX","switzerland":"CH","thailand":"TH","turkey":"TR","china":"CN","australia":"AU","spain":"ES","vietnam":"VN","united arab emirates":"AE","south korea":"KR","austria":"AT","malaysia":"MY","germany":"DE","india":"IN","saudi arabia":"SA","netherlands":"NL","singapore":"SG","egypt":"EG","czech republic":"CZ","south africa":"ZA","morocco":"MA","brazil":"BR","taiwan":"TW","new zealand":"NZ","greece":"GR","portugal":"PT","argentina":"AR","poland":"PL","peru":"PE","hong kong":"HK","hong kong (territory)":"HK","indonesia":"ID","croatia":"HR","colombia":"CO","kenya":"KE","tunisia":"TN","ireland":"IE","norway":"NO","ethiopia":"ET","iceland":"IS","algeria":"DZ","namibia":"NA","tanzania":"TZ","chile":"CL","hungary":"HU","belgium":"BE","nepal":"NP","israel":"IL","ghana":"GH","mauritius":"MU","costa rica":"CR","cambodia":"KH","sri lanka":"LK","jordan":"JO","ecuador":"EC","qatar":"QA","rwanda":"RW","macau":"MO","macao":"MO","maldives":"MV","uzbekistan":"UZ","dominican republic":"DO","puerto rico":"PR","guatemala":"GT","jamaica":"JM","cuba":"CU","panama":"PA","bahamas":"BS","uruguay":"UY","bolivia":"BO","zimbabwe":"ZW","fiji":"FJ","french polynesia":"PF","samoa":"WS","cook islands":"CK","vanuatu":"VU","palau":"PW"}
OV = json.load(open(f"{S}/overrides.json")) if os.path.exists(f"{S}/overrides.json") else {}
def ov_of(e): return OV.get(f"{e['cc']}|{e['name']}") or {}
TOP10 = {"intramuros", "fort-santiago", "san-agustin-church", "manila-cathedral", "rizal-park", "national-museum-of-fine-arts", "national-museum-of-natural-history", "binondo-chinatown", "quiapo-church", "sm-mall-of-asia", "people-power-monument"}

E = json.load(open(f"{S}/world-rows2.json"))
todo = [e for e in E if e["source"] == "Needs a database row"]   # incl. places already drawn but without a row
print("to resolve:", len(todo), flush=True)
db = json.load(open(f"{REPO}/scripts/film-spots/.cache/attractions_export.json"))["rows"]
by_cc = defaultdict(list); city_pts = defaultdict(list); by_qid = {}
for r in db:
    c = str(r.get("country", "")).strip(); cc = c.upper() if len(c) == 2 else NAMES.get(c.lower())
    if not cc: continue
    try: lat, lng = float(r["lat"]), float(r["lng"])
    except (TypeError, ValueError): continue
    by_cc[cc].append((lat, lng, r))
    if r.get("qid"): by_qid.setdefault((cc, r["qid"]), []).append(r)
    if r.get("city"): city_pts[(cc, slug(r["city"]))].append((lat, lng))
def centroid(cc, where):
    parts = [where] + re.split(r"\s*[/,]\s*", where or "")
    for part in parts:
        pts = city_pts.get((cc, slug(part)))
        if pts and len(pts) >= 2:
            cells = Counter((round(a * 2) / 2, round(b * 2) / 2) for a, b in pts)
            (ca, cb), _ = cells.most_common(1)[0]
            sel = [p for p in pts if abs(p[0] - ca) <= 0.75 and abs(p[1] - cb) <= 0.75]
            lats = sorted(p[0] for p in sel); lngs = sorted(p[1] for p in sel)
            return lats[len(lats) // 2], lngs[len(lngs) // 2]
    return None
def dist(a, b, c, d):
    p = math.pi / 180; x = (c - a) * p; y = (d - b) * p * math.cos((a + c) * p / 2)
    return 6371000 * math.sqrt(x * x + y * y)

# ---- Wikidata (polite) ----
UA = "GlobeSkimmers stamp-art tooling (contact: founder@globeskimmers.io)"
CACHE = f"{S}/wikidata-cache.json"; cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}; LOCK = threading.Lock(); n_calls = [0]
PACE = threading.Semaphore(2)
def api(host, params):
    url = host + "?" + urllib.parse.urlencode({**params, "format": "json"})
    for attempt in range(5):
        try:
            with PACE:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=40) as r: j = json.load(r)
                time.sleep(0.25)
            if isinstance(j, dict) and j.get("error", {}).get("code") == "maxlag": time.sleep(5 * (attempt + 1)); continue
            with LOCK:
                n_calls[0] += 1
                if n_calls[0] % 50 == 0: snap = dict(cache); json.dump(snap, open(CACHE + ".tmp", "w")); os.replace(CACHE + ".tmp", CACHE)
            return j
        except urllib.error.HTTPError as e:
            ra = e.headers.get("Retry-After") if e.headers else None
            time.sleep(float(ra) if ra and ra.isdigit() else 5 * (attempt + 1))
        except Exception: time.sleep(2 * (attempt + 1))
    return None
WD = "https://www.wikidata.org/w/api.php"
def wbsearch(q):
    key = "s:" + q; v = cache.get(key)
    if v: return [] if v == ["-"] else v
    j = api(WD, {"action": "wbsearchentities", "search": q, "language": "en", "type": "item", "limit": 7})
    if j is None: return None
    ids = [x["id"] for x in j.get("search", [])]
    with LOCK: cache[key] = ids or ["-"]
    return ids
def fulltext(q):
    key = "f:" + q; v = cache.get(key)
    if v: return [] if v == ["-"] else v
    j = api(WD, {"action": "query", "list": "search", "srsearch": q, "srlimit": 6, "srnamespace": 0})
    if j is None: return None
    ids = [x["title"] for x in j.get("query", {}).get("search", []) if re.match(r"^Q\d+$", x["title"])]
    with LOCK: cache[key] = ids or ["-"]
    return ids
def entities(ids):
    need = [i for i in ids if "e2:" + i not in cache]
    for k in range(0, len(need), 50):
        batch = need[k:k + 50]
        j = api(WD, {"action": "wbgetentities", "ids": "|".join(batch), "props": "claims|descriptions|labels|aliases", "languages": "en"})
        if j is None: return None
        ents = j.get("entities", {})
        for i in batch:
            ent = ents.get(i, {}); cl = ent.get("claims", {})
            def vals(prop):
                out = []
                for c in cl.get(prop, []):
                    v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
                    if v is not None: out.append(v)
                return out
            co = vals("P625"); area = None
            for a in vals("P2046"):
                try:
                    amt = float(a.get("amount")); unit = a.get("unit", "")
                    area = amt * (1e6 if unit.endswith("Q712226") else 1e4 if unit.endswith("Q35852") else 1 if unit.endswith("Q25343") else 0)  # km², ha, m²
                    if area: break
                except Exception: pass
            rec = {"lat": co[0]["latitude"] if co else None, "lng": co[0]["longitude"] if co else None,
                   "p17": [x.get("id") for x in vals("P17") if isinstance(x, dict)], "p31": [x.get("id") for x in vals("P31") if isinstance(x, dict)],
                   "area": area or None, "desc": ent.get("descriptions", {}).get("en", {}).get("value", ""), "label": ent.get("labels", {}).get("en", {}).get("value", ""),
                   "aliases": [a.get("value", "") for a in ent.get("aliases", {}).get("en", [])]}
            with LOCK: cache["e2:" + i] = rec
    return {i: cache.get("e2:" + i) for i in ids}

ALWAYS_BAD_P31 = {"Q5", "Q4167410", "Q4830453", "Q783794", "Q215380", "Q482994", "Q7366", "Q11424", "Q13442814", "Q5398426", "Q134556", "Q7889", "Q571", "Q3305213", "Q1248784"}
FAMILY = {"station": (r"\b(station|tram stop|bus stop|terminal|metro|subway|railway|light rail)\b", r"\b(station|terminal)\b"),
          "hotel": (r"\b(hotel|resort|hostel|homestay|guesthouse|guest house|motel|glamping|lodge)\b", r"\b(hotel|resort|inn|lodge|hostel)\b"),
          "university": (r"\b(university|college|polytechnic|school)\b", r"\b(university|college|campus|school)\b"),
          "road": (r"\b(highway|expressway|motorway|national highway|road in|avenue in)\b", r"\b(road|highway|avenue|street|corniche|boulevard|drive|pass)\b"),
          "airport": (r"\bairport\b", r"\bairport\b")}
BAD_DESC = re.compile(r"\b(disambiguation|wikimedia|family name|given name|surname|film|album|song|novel|painting|video game|football club|company|business|brand|racing circuit|motor racing|bus route|railway line|metro line|subway line|tram line|scientific article|television series|band|record label|ship|aircraft|restaurant chain|university of technology)\b", re.I)
def rejected(x, name):
    if set(x["p31"]) & ALWAYS_BAD_P31: return "type"
    d = x["desc"] or ""
    if BAD_DESC.search(d) and not re.search(r"\b(circuit|restaurant)\b", name, re.I): return "desc"
    for fam, (dre, nre) in FAMILY.items():
        if re.search(dre, d, re.I) and not re.search(nre, name, re.I): return fam
    return None
STOP = {"the", "of", "de", "la", "le", "el", "and", "national", "park", "temple", "old", "town", "city", "beach", "island", "lake", "mount", "mountain", "museum", "church", "cathedral", "palace", "castle", "bridge", "tower", "square", "market", "street", "garden", "gardens", "hill", "falls", "waterfall", "river", "bay", "cave", "fort", "plaza", "basilica", "shrine", "monastery", "mosque", "grand", "great", "royal", "saint", "st", "san", "santa", "wat", "ji", "dong", "shan", "road", "ancient", "historic", "centre", "center"}
def toks(s): return {t for t in slug(s).split("-") if t and t not in STOP and len(t) > 1}
def label_like(x, name):
    ns = slug(name); nt = toks(name)
    for lab in [x["label"]] + x.get("aliases", []):
        if slug(lab) == ns: return True
        if nt and nt <= toks(lab): return True
    return False
def consider(ids, e, cen):
    ents = entities(ids)
    if ents is None: return "fail"
    best = None
    for i in ids:
        x = ents.get(i)
        if not x or x["lat"] is None or rejected(x, e["name"]): continue
        d = dist(cen[0], cen[1], x["lat"], x["lng"]) if cen else None
        if d is not None and d > 80000: continue
        strong = bool(set(x["p17"]) & ACCEPT[e["cc"]])
        if not strong:
            if x["p17"]: continue
            if d is None or d > 40000 or not label_like(x, e["name"]): continue
        score = (0 if label_like(x, e["name"]) else 1, 0 if strong else 1, ids.index(i))
        if best is None or score < best[0]: best = (score, i, x, d, strong)
    return best
def resolve_wd(e, cen):
    base = re.sub(r"\s*\(.*?\)\s*", " ", e["name"]).strip()
    wfirst = re.split(r"[/,]", e["where"] or "")[0].strip()
    plan = [("wb", e["name"])]
    if base != e["name"]: plan.append(("wb", base))
    if wfirst and wfirst.isascii(): plan.append(("ft", f"{base} {wfirst}"))
    plan.append(("ft", base))
    failed = False
    for kind, q in plan:
        ids = wbsearch(q) if kind == "wb" else fulltext(q)
        if ids is None: failed = True; continue
        if not ids: continue
        b = consider(ids, e, cen)
        if b == "fail": failed = True; continue
        if b: return dict(qid=b[1], lat=b[2]["lat"], lng=b[2]["lng"], label=b[2]["label"], desc=b[2]["desc"], area=b[2]["area"], strength="country match" if b[4] else "near the city", citycheck=(b[3] is not None), method="wikidata")
    return "fail" if failed else None

# ---- Nominatim fallback ----
NOM_CACHE = f"{S}/nominatim-cache.json"; ncache = json.load(open(NOM_CACHE)) if os.path.exists(NOM_CACHE) else {}
last_nom = [0.0]
def nominatim(q, cc):
    key = f"{cc}|{q}"
    if key in ncache: return ncache[key]
    wait = 1.1 - (time.time() - last_nom[0])
    if wait > 0: time.sleep(wait)
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "jsonv2", "limit": 5, "countrycodes": cc.lower(), "addressdetails": 0})
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40) as r: j = json.load(r)
    except Exception as ex:
        last_nom[0] = time.time(); return None
    last_nom[0] = time.time()
    ncache[key] = j; json.dump(ncache, open(NOM_CACHE + ".tmp", "w")); os.replace(NOM_CACHE + ".tmp", NOM_CACHE)
    return j
BAD_PLACE_TYPES = {"house", "houses", "postcode", "country", "state", "region", "county", "province", "city", "municipality", "state_district", "administrative"}
def nom_ok(x, name):
    cls, typ = x.get("category") or x.get("class"), x.get("type")
    nm = x.get("name") or x.get("display_name", "").split(",")[0]
    if cls == "highway" and not re.search(FAMILY["road"][1], name, re.I): return False
    if cls in ("railway", "aeroway", "public_transport") and not re.search(r"\b(station|terminal|airport)\b", name, re.I): return False
    if cls in ("office", "craft", "emergency", "power", "telecom", "military"): return False
    if typ in ("hotel", "hostel", "guest_house", "motel", "apartment", "apartments", "chalet", "camp_site", "caravan_site") and not re.search(FAMILY["hotel"][1], name, re.I): return False
    if cls == "shop" and not re.search(r"\b(mall|market|shopping|store|bazaar|plaza|arcade|outlet|galleria|center|centre)\b", name, re.I): return False
    if cls == "place" and typ in BAD_PLACE_TYPES: return False
    if cls == "boundary" and typ == "administrative": return False
    nt = toks(name); mt = toks(nm)
    if slug(nm) == slug(name): return True
    if nt and len(nt & mt) / len(nt) >= 0.5: return True
    return False
def resolve_nom(e, cen):
    base = re.sub(r"\s*\(.*?\)\s*", " ", e["name"]).strip(); cname = COUNTRY_NAME[e["cc"]]
    wfirst = re.split(r"[/,]", e["where"] or "")[0].strip()
    qs = []
    if wfirst: qs.append(f"{base}, {wfirst}, {cname}")
    qs.append(f"{base}, {cname}")
    for q in qs:
        j = nominatim(q, e["cc"])
        if not j: continue
        for x in j:
            if not nom_ok(x, e["name"]): continue
            lat, lng = float(x["lat"]), float(x["lon"])
            d = dist(cen[0], cen[1], lat, lng) if cen else None
            if d is not None and d > 80000: continue
            bb = x.get("boundingbox"); rad = None
            if bb:
                try: rad = dist(float(bb[0]), float(bb[2]), float(bb[1]), float(bb[3])) / 2
                except Exception: rad = None
            return dict(qid=None, lat=lat, lng=lng, label=x.get("name") or x["display_name"].split(",")[0], desc=f"{x.get('category') or x.get('class')}/{x.get('type')}", area=None, bbox_r=rad, strength="osm", citycheck=(d is not None), method="osm")
    return None

# ---- same-row rules ----
def core(s): return re.sub(r"^the-", "", re.sub(r"-(national-park|beach|island|lake|falls|waterfall|square|market|park|gardens|garden|old-town|ancient-town|ancient-city)$", "", slug(s)))   # type words that name the same place; museum/castle/church are things inside or beside it
STAMPABLE = ("world", "national", "regional")
FUNC = {"the", "of", "de", "la", "le", "el", "and", "in", "at", "da", "do", "du", "des", "del", "di", "y", "e", "a", "ng", "sa", "ni", "na", "the"}
GENERIC = {"park", "temple", "old", "town", "city", "beach", "island", "lake", "mount", "mountain", "museum", "church", "cathedral", "palace", "castle", "bridge", "tower", "square", "market", "street", "garden", "hill", "falls", "waterfall", "river", "bay", "cave", "fort", "plaza", "basilica", "shrine", "monastery", "mosque", "grand", "great", "royal", "saint", "st", "san", "santa", "wat", "national", "ancient", "historic", "centre", "center", "road", "point", "peak", "lagoon", "reef", "view", "viewpoint"}
# A database name with one of these beyond the place's own words is a thing inside or beside the place, not the place.
SUB = {"museum", "musee", "museo", "museu", "muzee", "muzeum", "zipline", "playground", "junction", "showroom", "station", "tunnel", "office", "center", "centre", "club", "resort", "bank", "school", "college", "university", "hotel", "hostel", "inn", "lodge", "villa", "villas", "apartments", "tower", "gate", "hall", "library", "theatre", "theater", "cinema", "cinemas", "restaurant", "cafe", "bar", "grill", "shop", "store", "mall", "rentals", "rental", "visitor", "organ", "church", "chapel", "iglesia", "igreja", "eglise", "kirche", "capilla", "adventures", "adventure", "diving", "dive", "scuba", "tours", "tour", "travel", "spa", "clinic", "hospital", "pharmacy", "golf", "oval", "stadium", "arena", "fountain", "fountains", "statue", "monument", "sign", "cathedral", "basilica", "temple", "mosque", "shrine", "monastery", "convent", "pagoda", "synagogue", "funicular", "cable", "ferry", "parking", "tram", "metro", "hike", "climb", "walk", "ride", "visit", "explore", "swim", "surf", "trek", "kayak", "cruise", "watch", "trip", "yu", "cemetery", "cimetiere", "cementerio", "friedhof", "graveyard", "rink", "boating", "zoo", "aquarium", "casino", "pier"}
def stem(t): return t[:-1] if len(t) > 4 and t.endswith("s") and not t.endswith("ss") else t
def ftoks(s): return {stem(t) for t in slug(s).split("-") if t and t not in FUNC}
def find_same(e, res):
    o = ov_of(e)
    if o.get("not_same"): return None
    cc = e["cc"]; rows = by_cc.get(cc, [])
    if o.get("same"):
        want = slug(o["same"]); hits = [r for lat, lng, r in rows if slug(str(r["name"])) == want]
        return min(hits, key=lambda r: dist(res["lat"], res["lng"], float(r["lat"]), float(r["lng"]))) if hits else None
    where_t = ftoks(e["where"] or "")
    nt_all = ftoks(e["name"]); nt = nt_all - where_t or nt_all          # "San Pedro Cathedral Davao" → drop the city word
    ns, nc = slug(e["name"]), core(e["name"]); cands = []
    if res.get("qid"):
        for r in by_qid.get((cc, res["qid"]), []):
            d = dist(res["lat"], res["lng"], float(r["lat"]), float(r["lng"])); dt = ftoks(str(r["name"]))
            if d <= 500 and nt & dt and not ((dt - nt) & SUB): cands.append((0, d, r))   # same item, close by, names share a word, not a thing inside it
    for lat, lng, r in rows:
        d = dist(res["lat"], res["lng"], lat, lng)
        if d > 5000: continue
        dn = str(r["name"]).replace("\u2014", "–").strip(); dt = ftoks(dn)
        if slug(dn) == ns or core(dn) == nc: cands.append((1, d, r)); continue
        if not nt or not dt: continue
        if d <= 1000 and nt <= dt and not ((dt - nt) & SUB): cands.append((2, d, r)); continue     # "Jaro Cathedral" ⊂ "Jaro Metropolitan Cathedral"
        if d <= 1000 and dt <= nt and (dt - GENERIC): cands.append((2, d, r)); continue             # "Yehliu" ⊂ "Yehliu Geopark"
        if d <= 150 and len(nt & dt) / len(nt) > 0.5 and not ((dt - nt) & SUB): cands.append((3, d, r))
    if not cands: return None
    cands.sort(key=lambda c: (c[0], 0 if r_stampable(c[2]) else 1, c[1]))
    return cands[0][2]
def r_stampable(r): return (r.get("founder_scope") or r.get("scope")) in STAMPABLE

def radius_for(e, res):
    cat = (e["category"] or "landmark").lower(); base = RADIUS.get(cat, 250)
    for pat, rad in NAME_HINT:
        if re.search(pat, e["name"], re.I): base = max(base, rad); break
    if res.get("area"): base = max(base, min(30000, int(math.sqrt(res["area"] / math.pi))))
    elif res.get("bbox_r"): base = max(base, min(30000, int(res["bbox_r"])))
    if res.get("method") == "pin": base = int(res["bbox_r"])
    return int(round(base / 50.0) * 50)

# ---- run ----
results = {}; fails = []
def work(e):
    cen = centroid(e["cc"], e["where"]); o = ov_of(e)
    if o.get("pin"):
        lat, lng, rad = o["pin"]; results[id(e)] = (dict(qid=None, lat=lat, lng=lng, label=e["name"], desc="hand pin", area=None, bbox_r=rad, strength="hand pin", citycheck=True, method="pin"), cen); return
    if o.get("reject"): results[id(e)] = (None, cen); return          # straight to Nominatim, else a hand pin
    try: r = resolve_wd(e, cen)
    except Exception as ex: r = "fail"
    results[id(e)] = (r, cen)
work_list = [e for e in todo if e["file"][:-4] not in TOP10]
t0 = time.time()
with ThreadPoolExecutor(2) as ex: list(ex.map(work, work_list))
json.dump(dict(cache), open(CACHE + ".tmp", "w")); os.replace(CACHE + ".tmp", CACHE)
print(f"wikidata pass done in {time.time() - t0:.0f}s; api calls {n_calls[0]}", flush=True)
need_osm = [e for e in work_list if results[id(e)][0] in (None, "fail")]
print("to Nominatim:", len(need_osm), flush=True)
t0 = time.time()
for k, e in enumerate(need_osm):
    r0, cen = results[id(e)]
    try: r = resolve_nom(e, cen)
    except Exception: r = None
    results[id(e)] = (r if r else r0, cen)
    if (k + 1) % 100 == 0: print(f"  nominatim {k + 1}/{len(need_osm)}", flush=True)
print(f"nominatim done in {time.time() - t0:.0f}s", flush=True)

def sq(s): return "'" + str(s).replace("'", "''") + "'"
SCOPE = {"World-famous": "world", "National favorite": "national", "Regional favorite": "regional"}; POP = {"world": 500000, "national": 200000, "regional": 100000}
sql = ["-- World Stamp Tracker: database rows for the places the founder is drawing (generated 2026-11-15).",
       "-- Coordinates from Wikidata (P625) or OpenStreetMap; each place was first checked against the rows its country already has.",
       "-- Run once (re-running is harmless):", "--   npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/world/d1-world-rows.sql", ""]
out = []; stats = Counter(); review = defaultdict(list)
for e in todo:
    rec = dict(cc=e["cc"], country=e["country"], name=e["name"], where=e["where"], tier=e["tier"], category=e["category"], file=e["file"])
    if e["file"][:-4] in TOP10:
        rec.update(outcome="Handled by the Philippines Top 10 SQL"); stats["top10"] += 1; out.append(rec); continue
    res, cen = results[id(e)]; scope = SCOPE[e["tier"]]
    if res in (None, "fail") and ov_of(e).get("same"):
        want = slug(ov_of(e)["same"]); hits = [r for lat, lng, r in by_cc.get(e["cc"], []) if slug(str(r["name"])) == want]
        if hits: res = dict(qid=hits[0].get("qid"), lat=float(hits[0]["lat"]), lng=float(hits[0]["lng"]), label=hits[0]["name"], desc="", area=None, strength="hand match", citycheck=True, method="hand match")
    if res in (None, "fail"):
        rec.update(outcome="Needs a hand pin (no coordinates found)", api_fail=(res == "fail")); stats["hand pin" + (" (api failed)" if res == "fail" else "")] += 1; out.append(rec); continue
    same = find_same(e, res)
    if same:
        dbname = str(same["name"]).replace("—", "–").strip(); dbslug = slug(dbname)
        rec.update(dbId=same["id"], dbName=dbname, file=dbslug + ".png", qid=res.get("qid"), lat=res["lat"], lng=res["lng"], method=res["method"])
        if r_stampable(same):
            rec.update(outcome="In the app today"); stats["exists, stampable"] += 1
        else:
            sql.append(f"UPDATE attractions SET founder_scope={sq(scope)}, updated_at=datetime('now') WHERE id={sq(same['id'])}; -- {e['country']}: {e['name']} (row named {dbname}, was {same.get('scope')})")
            rec.update(outcome="Row prepared (run the SQL)", action="promote"); stats["exists, promoted"] += 1
        if dbslug != slug(e["name"]): review["existing row under another name"].append(f"{e['country']}: {e['name']}  =>  {dbname}  [{rec.get('action') or 'in app'}]")
        out.append(rec); continue
    rid = f"icon:{res['qid']}" if res.get("qid") else f"icon:{e['file'][:-4]}"
    cat = (e["category"] or "landmark").replace(" ", "_"); radius = radius_for(e, res)
    city = re.split(r"[/]", e["where"] or "")[0].strip()
    qid_sql = sq(res["qid"]) if res.get("qid") else "NULL"
    note = f"{e['country']} · {res['strength']}" + ("" if res.get("citycheck") else " · no city check") + (f" · {res['method']}: {res['label']}" if slug(res['label']) != slug(e['name']) else "")
    sql.append(f"INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ({sq(rid)},{sq(e['name'])},{sq(cat)},{res['lat']:.5f},{res['lng']:.5f},{sq(city)},{sq(COUNTRY_NAME[e['cc']])},'stamp_art',{sq(e['file'][:-4])},{radius},'page',{sq(scope)},{sq(scope)},{qid_sql},{POP[scope]}); -- {note}")
    rec.update(outcome="Row prepared (run the SQL)", dbId=rid, qid=res.get("qid"), lat=res["lat"], lng=res["lng"], radius=radius, action="insert", strength=res["strength"], citycheck=res.get("citycheck"), method=res["method"], wd_label=res["label"], wd_desc=res["desc"])
    stats["new row (" + res["method"] + ")"] += 1; out.append(rec)
    if slug(res["label"]) != slug(e["name"]): review["new row, source label differs"].append(f"{e['country']}: {e['name']}  ->  {res['label']}  | {res['desc'][:60]}  [{res['method']}{'' if res.get('citycheck') else ', no city check'}]")
    elif not res.get("citycheck"): review["new row, no city check"].append(f"{e['country']}: {e['name']} ({e['where']})  ->  {res['label']}  | {res['desc'][:60]}")
open(f"{S}/d1-world-rows.sql", "w").write("\n".join(sql) + "\n")
json.dump(out, open(f"{S}/resolution2.json", "w"), ensure_ascii=False, indent=1)
with open(f"{S}/review.txt", "w") as f:
    for k, v in review.items():
        f.write(f"== {k} ({len(v)}) ==\n"); f.write("\n".join("  " + x for x in v) + "\n\n")
print(dict(stats)); print("review sections:", {k: len(v) for k, v in review.items()})
