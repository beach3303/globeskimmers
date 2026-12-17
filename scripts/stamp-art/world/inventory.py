# Inventory of stamp art already on the server: the 1,000 icon set + the 63 US national parks + any other live file the probes found.
import json, os, sys, re, unicodedata, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__)); REPO = "/Users/lobster/Developer/globeskimmers"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
BASE = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/"
CACHE = f"{S}/probe-cache.json"; cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "")) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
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
    cache[sl] = code; return code
def grab_obj(path, name):
    t = open(path).read(); i = t.index(name + " = {"); d = 0
    for j in range(i + len(name) + 3, len(t)):
        if t[j] == "{": d += 1
        elif t[j] == "}":
            d -= 1
            if d == 0: break
    return dict(re.findall(r'"([^"]+)"\s*:\s*"([^"]+)"', t[i + len(name) + 3: j + 1]))
ALIAS = grab_obj(f"{REPO}/src/lib/stampArt.js", "const ALIAS")

# 1. the 1,000 icon set
am = json.load(open(f"{REPO}/scripts/stamp-art/art-matches.json"))["places"]
items = [dict(set="1,000 icon set", n=p["n"], name=p["name"], where=p.get("city") or "", country=p.get("country") or "", cc=p.get("cc") or "", cands=([p["art"]] if p.get("art") else [])) for p in am]
# 2. the 63 US national parks
NP = [("Acadia","Maine"),("American Samoa","American Samoa"),("Arches","Utah"),("Badlands","South Dakota"),("Big Bend","Texas"),("Biscayne","Florida"),("Black Canyon of the Gunnison","Colorado"),("Bryce Canyon","Utah"),("Canyonlands","Utah"),("Capitol Reef","Utah"),("Carlsbad Caverns","New Mexico"),("Channel Islands","California"),("Congaree","South Carolina"),("Crater Lake","Oregon"),("Cuyahoga Valley","Ohio"),("Death Valley","California / Nevada"),("Denali","Alaska"),("Dry Tortugas","Florida"),("Everglades","Florida"),("Gates of the Arctic","Alaska"),("Gateway Arch","Missouri"),("Glacier","Montana"),("Glacier Bay","Alaska"),("Grand Canyon","Arizona"),("Grand Teton","Wyoming"),("Great Basin","Nevada"),("Great Sand Dunes","Colorado"),("Great Smoky Mountains","Tennessee / North Carolina"),("Guadalupe Mountains","Texas"),("Haleakalā","Hawaii"),("Hawaiʻi Volcanoes","Hawaii"),("Hot Springs","Arkansas"),("Indiana Dunes","Indiana"),("Isle Royale","Michigan"),("Joshua Tree","California"),("Katmai","Alaska"),("Kenai Fjords","Alaska"),("Kings Canyon","California"),("Kobuk Valley","Alaska"),("Lake Clark","Alaska"),("Lassen Volcanic","California"),("Mammoth Cave","Kentucky"),("Mesa Verde","Colorado"),("Mount Rainier","Washington"),("New River Gorge","West Virginia"),("North Cascades","Washington"),("Olympic","Washington"),("Petrified Forest","Arizona"),("Pinnacles","California"),("Redwood","California"),("Rocky Mountain","Colorado"),("Saguaro","Arizona"),("Sequoia","California"),("Shenandoah","Virginia"),("Theodore Roosevelt","North Dakota"),("Virgin Islands","US Virgin Islands"),("Voyageurs","Minnesota"),("White Sands","New Mexico"),("Wind Cave","South Dakota"),("Wrangell–St. Elias","Alaska"),("Yellowstone","Wyoming / Montana / Idaho"),("Yosemite","California"),("Zion","Utah")]
assert len(NP) == 63
for name, state in NP:
    s = slug(name); c = [s + "-national-park", s, s + "-national-park-and-preserve", "national-park-of-" + s]
    for k in list(c):
        if k in ALIAS: c.append(ALIAS[k])
    if name == "Gateway Arch": c += ["gateway-arch"]
    if name == "New River Gorge": c += ["new-river-gorge-bridge", "new-river-gorge-national-park"]
    if name == "Arches": c += ["delicate-arch", "arches-np"]
    if name.startswith("Wrangell"): c += ["wrangell-st-elias", "wrangell-st-elias-national-park", "wrangell-saint-elias"]
    if name.startswith("Hawai"): c += ["hawaii-volcanoes-national-park", "hawaii-volcanoes", "kilauea"]
    if name.startswith("Haleakal"): c += ["haleakala-national-park", "haleakala"]
    seen = []; [seen.append(x) for x in c if x not in seen]
    items.append(dict(set="US national parks", n=None, name=name + " National Park", where=state, country="United States", cc="US", cands=seen))
slugs = sorted({c for it in items for c in it["cands"] if c})
with ThreadPoolExecutor(16) as ex: list(ex.map(probe, [s for s in slugs if s not in cache]))
json.dump(cache, open(CACHE, "w"))
for it in items:
    hit = next((c for c in it["cands"] if cache.get(c) == 200), None); it["file"] = (hit + ".png") if hit else ""
# 3. other live files the world/PH/CN probes found that are in neither set
known = {it["file"][:-4] for it in items if it["file"]}
rows = json.load(open(f"{S}/world-rows.json"))
other = {}
for r in rows:
    if r["art"] and r["art"][:-4] not in known: other.setdefault(r["art"][:-4], r)
for sl, r in other.items():
    items.append(dict(set="other upload", n=None, name=r["name"], where=r["where"], country=r["country"], cc=r["cc"], cands=[sl], file=sl + ".png"))
json.dump(items, open(f"{S}/uploaded-inventory.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("inventory:", len(items), "| live:", sum(1 for i in items if i["file"]), "| by set:", Counter(i["set"] for i in items))
print("1,000 list not live:", [i["name"] for i in items if i["set"].startswith("1,000") and not i["file"]])
print("national parks not found:", [i["name"] for i in items if i["set"] == "US national parks" and not i["file"]])
print("other uploads:", [(i["name"], i["file"]) for i in items if i["set"] == "other upload"])
