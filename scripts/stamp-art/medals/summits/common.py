"""Shared helpers: name normalising, distances, list rules, clickstream loading."""
import json, os, re, math, unicodedata

def norm(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    s = s.replace("ñ", "n")
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.sub(r"\b(mount|mt\.?|mountain|mountains|volcano|volcan|peak|bundok|hill|gunung|gunong|bukit|monte|mont|pico|cerro|puig|piz|pizzo|doi|khao|phu|nui|the)\b", " ", s)
    return re.sub(r"[^a-z0-9Ā-￿]+", "", s)

def dist_km(a, b, c, d):
    R = 6371.0
    p1, p2 = math.radians(a), math.radians(c)
    x = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(d - b) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(x))

KEEP_CLASSES = set(json.load(open("classes_keep.json"))) if os.path.exists("classes_keep.json") else set()
VOLC = {"Q8072", "Q169358", "Q212057", "Q1197120", "Q1200524", "Q1325302", "Q1330974", "Q1368970", "Q1491559", "Q534282", "Q190869", "Q332614", "Q1806785", "Q1142381", "Q11566951"}

def is_mtn(it):
    return any(c in KEEP_CLASSES for c in it.get("classes", []))

def elev(it):
    return max(it["elevs"]) if it.get("elevs") else None

def inbox(it, s, w, n, e):
    return "lat" in it and s <= it["lat"] <= n and w <= it["lon"] <= e

def _e(it, lo):
    x = elev(it)
    return x is not None and x >= lo

# rules for the members of each Wikipedia list page (page links are noisy, so each list has a place / height test)
PAGE_RULES = {
    "Munros": lambda it: "GB" in it["iso"] and _e(it, 914) and inbox(it, 55.9, -8, 59, -1.5),
    "Wainwrights": lambda it: "GB" in it["iso"] and inbox(it, 54.2, -3.5, 54.77, -2.6),
    "Colorado 14ers": lambda it: "US" in it["iso"] and inbox(it, 36.9, -109.1, 41.1, -102.0) and _e(it, 4267),
    "California 14ers": lambda it: "US" in it["iso"] and inbox(it, 32, -124.5, 42, -114) and _e(it, 4267),
    "US 14ers": lambda it: "US" in it["iso"] and _e(it, 4267),
    "New England 4000-footers": lambda it: "US" in it["iso"] and inbox(it, 43, -73.6, 47.5, -66.9) and _e(it, 1219),
    "Catskill High Peaks": lambda it: "US" in it["iso"] and inbox(it, 41.8, -74.9, 42.45, -73.9) and _e(it, 1060),
    "Southern Sixers": lambda it: "US" in it["iso"] and inbox(it, 35, -84.2, 36.6, -81.5) and _e(it, 1825),
    "Taiwan Baiyue (100 Peaks)": lambda it: "TW" in it["iso"] and _e(it, 3000),
    "Taiwan Xiao Baiyue (small 100)": lambda it: "TW" in it["iso"] and not _e(it, 3000),
    "Hong Kong peaks list": lambda it: inbox(it, 22.14, 113.82, 22.58, 114.46),
    "Philippines mountains list": lambda it: "PH" in it["iso"],
    "Philippines active volcanoes": lambda it: "PH" in it["iso"] and any(c in VOLC for c in it["classes"]),
    "Malaysia mountains list": lambda it: "MY" in it["iso"],
    "Thailand mountains list": lambda it: "TH" in it["iso"],
    "Indonesia volcanoes list": lambda it: "ID" in it["iso"],
    "Alpine 4000ers": lambda it: _e(it, 4000) and inbox(it, 43.5, 5.5, 47.5, 11),
    "Welsh 3000s": lambda it: "GB" in it["iso"] and inbox(it, 52.9, -4.3, 53.3, -3.7) and _e(it, 914),
    "Cascade volcanoes": lambda it: inbox(it, 40, -124, 51.5, -119.5),
    "Irish county high points": lambda it: inbox(it, 51.3, -10.7, 55.5, -5.3),
    "Crown of Polish Mountains": lambda it: "PL" in it["iso"],
    "Seven Hills / Tupuna Maunga": lambda it: "NZ" in it["iso"] and inbox(it, -37.15, 174.55, -36.7, 175.05),
    "Sacred Mountains of China": lambda it: "CN" in it["iso"],
}
PAGE_LABEL = {"Seven Hills / Tupuna Maunga": "Auckland volcanic field cones", "Philippines mountains list": "Wikipedia: List of mountains in the Philippines",
              "Hong Kong peaks list": "Wikipedia: List of mountains, peaks and hills in Hong Kong", "Malaysia mountains list": "Wikipedia: List of mountains in Malaysia",
              "Thailand mountains list": "Wikipedia: List of mountains in Thailand", "Indonesia volcanoes list": "Wikipedia: List of volcanoes in Indonesia",
              "Philippines active volcanoes": "Philippines active volcanoes (PHIVOLCS list on Wikipedia)"}
EXPLICIT = {
    "Yorkshire Three Peaks": ["Whernside", "Ingleborough", "Pen-y-ghent"],
    "National Three Peaks (UK)": ["Ben Nevis", "Scafell Pike", "Snowdon"],
    "Decade Volcanoes": ["Avachinsky", "Koryaksky", "Volcán de Colima", "Mount Etna", "Galeras", "Mauna Loa", "Mount Merapi", "Mount Nyiragongo", "Mount Rainier",
                         "Sakurajima", "Santa María (volcano)", "Taal Volcano", "Teide", "Ulawun", "Mount Unzen", "Mount Vesuvius"],
    "Volcanic Seven Summits": ["Ojos del Salado", "Mount Kilimanjaro", "Mount Elbrus", "Pico de Orizaba", "Mount Damavand", "Mount Giluwe", "Mount Sidley"],
}
CLASS_LISTS = {"Q185552": "Eight-thousanders", "Q1320721": "Munros", "Q2540701": "Wainwrights", "Q102166169": "Colorado 14ers", "Q7322441": "Indonesian Ribus (gunungbagging)",
               "Q113372345": "Tūpuna Maunga of Auckland", "Q48770619": "Jeju oreum", "Q3538399": "Nepal trekking peaks", "Q1595289": "sacred mountain (Wikidata class)",
               "Q11588709": "shintaisan - sacred mountain body (Wikidata class)", "Q1591004": "Hausberg - a city's home mountain (Wikidata class)",
               "Q3116906": "ultra-prominent peak"}

def load_clickstream(titles):
    """titles: iterable of article titles (spaces). Returns {title: [12 monthly sums]} for those present."""
    want = {t.replace(" ", "_"): t for t in titles}
    months = sorted(f for f in os.listdir("clickstream") if f.endswith(".tsv"))
    out = {}
    for mi, f in enumerate(months):
        with open(os.path.join("clickstream", f), encoding="utf-8", errors="replace") as fh:
            for line in fh:
                k, _, v = line.rstrip("\n").partition("\t")
                t = want.get(k)
                if t is not None:
                    arr = out.setdefault(t, [0] * len(months))
                    try:
                        arr[mi] = int(v)
                    except ValueError:
                        pass
    return out, months
