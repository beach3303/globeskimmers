"""Stage 1: candidate pool from the Wikidata Query Service.
 - per country x big class (mountain, hill, summit): items with at least N sitelinks (N=1 in the priority countries, 3 elsewhere)
 - small classes (volcano kinds, massif, Munro, Wainwright, fourteener ...) world-wide in batches
 - Hong Kong by a coordinate box (its items carry country = China)
Rows are saved raw in wd_pool_raw.json (resume-safe: every answer is also cached by polite.fetch)."""
import json, os, sys, time
from polite import sparql, rows, STATS

OUT = "wd_pool_raw.json"
out = json.load(open(OUT)) if os.path.exists(OUT) else {}
keep = json.load(open("classes_keep.json"))
BIG = ["Q8502", "Q54050", "Q207326"]
SMALL = [c for c in keep if c not in BIG]
TIER_A = {"PH", "JP", "KR", "TW", "MY", "ID", "TH", "VN"}

def log(*a):
    print(*a); sys.stdout.flush()

def save():
    tmp = OUT + ".tmp"
    json.dump(out, open(tmp, "w"))
    os.replace(tmp, OUT)

FIELDS = """
  OPTIONAL { ?i wdt:P625 ?co }
  OPTIONAL { ?i wdt:P2044 ?elev }
  OPTIONAL { ?en schema:about ?i ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?entitle }
  OPTIONAL { ?i rdfs:label ?lab . FILTER(LANG(?lab)="en") }
"""

def q_cc(cls, cq, minlinks):
    return """SELECT ?i ?links ?co ?elev ?entitle ?lab WHERE {
  ?i wdt:P31 wd:%s ; wdt:P17 wd:%s ; wikibase:sitelinks ?links .
  FILTER(?links >= %d) %s }""" % (cls, cq, minlinks, FIELDS)

def q_small(classes, minlinks):
    return """SELECT ?i ?c ?links ?co ?elev ?entitle ?lab ?cc WHERE {
  VALUES ?c { %s }
  ?i wdt:P31 ?c ; wikibase:sitelinks ?links .
  FILTER(?links >= %d)
  OPTIONAL { ?i wdt:P17 ?country . ?country wdt:P297 ?cc } %s }""" % (" ".join("wd:" + c for c in classes), minlinks, FIELDS)

def q_box(cls, s, w, n, e):
    return """SELECT ?i ?links ?co ?elev ?entitle ?lab WHERE {
  SERVICE wikibase:box { ?i wdt:P625 ?co . bd:serviceParam wikibase:cornerSouthWest "Point(%s %s)"^^geo:wktLiteral . bd:serviceParam wikibase:cornerNorthEast "Point(%s %s)"^^geo:wktLiteral . }
  ?i wdt:P31 wd:%s ; wikibase:sitelinks ?links .
  OPTIONAL { ?i wdt:P2044 ?elev }
  OPTIONAL { ?en schema:about ?i ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?entitle }
  OPTIONAL { ?i rdfs:label ?lab . FILTER(LANG(?lab)="en") }
}""" % (w, s, e, n, cls)

def run(key, query, timeout=100):
    if key in out:
        return True
    t = time.time()
    try:
        d = sparql(query, timeout=timeout, tries=2)
        rs = rows(d)
    except Exception as ex:
        log("  FAILED", key, repr(ex)[:160], round(time.time() - t, 1))
        return False
    out[key] = rs
    save()
    log("  ok", key, "rows", len(rs), "items", len(set(r["i"] for r in rs)), round(time.time() - t, 1), "s")
    return True

# countries
if "_countries" not in out:
    d = sparql("SELECT ?c ?iso ?cLabel WHERE { ?c wdt:P297 ?iso . SERVICE wikibase:label { bd:serviceParam wikibase:language 'en'. } }")
    out["_countries"] = rows(d); save()
countries = {}
for r in out["_countries"]:
    countries.setdefault(r["iso"], (r["c"].rsplit("/", 1)[1], r.get("cLabel")))
log("countries", len(countries))

# order: priority countries first
PRIO = ["PH", "JP", "KR", "TW", "MY", "ID", "TH", "VN", "US", "CA", "GB", "IE", "CH", "AT", "IT", "FR", "DE", "SI", "NO", "SE", "FI", "IS", "ES", "GR", "TR", "MA",
        "TZ", "KE", "UG", "RW", "ET", "ZA", "LS", "MW", "NA", "ZW", "AU", "NZ", "AR", "CL", "PE", "BO", "EC", "CO", "VE", "BR", "MX", "GT", "CR", "PA", "SV", "HN", "NI", "CN", "IN", "NP", "LK"]
order = PRIO + sorted(c for c in countries if c not in PRIO)
failed = []
def q_all3(cq, minlinks):
    return """SELECT ?i ?c ?links ?co ?elev ?entitle ?lab WHERE {
  VALUES ?c { wd:Q8502 wd:Q54050 wd:Q207326 }
  ?i wdt:P31 ?c ; wdt:P17 wd:%s ; wikibase:sitelinks ?links .
  FILTER(?links >= %d) %s }""" % (cq, minlinks, FIELDS)

for iso in order:
    if iso not in countries:
        continue
    cq, name = countries[iso]
    ml = 1 if iso in TIER_A else 3
    if all(("%s|%s|%d" % (iso, cls, ml)) in out for cls in BIG):
        continue
    if iso in TIER_A or iso == "US":
        for cls in BIG:
            key = "%s|%s|%d" % (iso, cls, ml)
            if not run(key, q_cc(cls, cq, ml)):
                key2 = "%s|%s|%d" % (iso, cls, ml + 1)
                if not run(key2, q_cc(cls, cq, ml + 1)):
                    failed.append(key)
        continue
    key = "%s|ALL3|%d" % (iso, ml)
    if not run(key, q_all3(cq, ml)):
        for cls in BIG:
            key = "%s|%s|%d" % (iso, cls, ml)
            if not run(key, q_cc(cls, cq, ml)):
                failed.append(key)
# Hong Kong (box)
for cls in BIG:
    run("HKBOX|%s|1" % cls, q_box(cls, 22.14, 113.82, 22.58, 114.46))
# small classes world-wide
B = 30
for k in range(0, len(SMALL), B):
    chunk = SMALL[k:k + B]
    key = "SMALL|%d|1" % k
    if not run(key, q_small(chunk, 1), timeout=120):
        # split further
        for j in range(0, len(chunk), 6):
            sub = chunk[j:j + 6]
            if not run("SMALL|%d.%d|1" % (k, j), q_small(sub, 1), timeout=120):
                for c in sub:
                    if not run("SMALLONE|%s|2" % c, q_small([c], 2), timeout=120):
                        failed.append("SMALLONE|" + c)
log("FAILED KEYS", failed)
log("STATS", STATS)
log("ALL DONE")
