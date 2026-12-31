"""Stage 1d: extra Wikidata pulls.
 a. highest points (P610) of countries, US states, Canadian provinces/territories, Australian states/territories, UK countries
 b. members (P361 'part of') of named mountain lists that Wikidata itself records
 c. every mountain / hill / summit that has an English Wikipedia article in the English-speaking countries (any sitelink count)
Saved in wd_extra.json."""
import json, os, sys, time
from polite import sparql, rows, STATS

OUT = "wd_extra.json"
out = json.load(open(OUT)) if os.path.exists(OUT) else {}

def log(*a):
    print(*a); sys.stdout.flush()

def save():
    tmp = OUT + ".tmp"; json.dump(out, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)

def run(key, q, timeout=120):
    if key in out:
        return
    t = time.time()
    try:
        rs = rows(sparql(q, timeout=timeout, tries=2))
    except Exception as ex:
        log("FAILED", key, repr(ex)[:200]); return
    out[key] = rs; save()
    log("ok", key, len(rs), round(time.time() - t, 1), "s")

FIELDS = """
  OPTIONAL { ?i wdt:P625 ?co }
  OPTIONAL { ?i wdt:P2044 ?elev }
  OPTIONAL { ?i wikibase:sitelinks ?links }
  OPTIONAL { ?en schema:about ?i ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?entitle }
  OPTIONAL { ?i rdfs:label ?lab . FILTER(LANG(?lab)="en") }
  OPTIONAL { ?i wdt:P17 ?country . ?country wdt:P297 ?cc }
"""
# a. highest points
HP = {
    "country": "?a wdt:P297 ?acode .",
    "us_state": "?a wdt:P31 wd:Q35657 .",
    "ca_province": "VALUES ?t { wd:Q11828004 wd:Q9357527 } ?a wdt:P31 ?t .",
    "au_state": "VALUES ?t { wd:Q5852411 wd:Q14192234 wd:Q14192199 } ?a wdt:P31 ?t .",
    "uk_country": "VALUES ?a { wd:Q21 wd:Q22 wd:Q25 wd:Q26 }",
}
for k, pat in HP.items():
    run("hp|" + k, """SELECT ?a ?aLabel ?i ?co ?elev ?links ?entitle ?lab ?cc WHERE { %s ?a wdt:P610 ?i . %s
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }""" % (pat, FIELDS))

# b. list members
LISTS = {
    "Q1156761": "100 Famous Japanese Mountains", "Q11086204": "200 Famous Japanese Mountains", "Q11507122": "300 Famous Japanese Mountains",
    "Q11502391": "New 100 Famous Japanese Mountains", "Q11615056": "Hana no Hyakumeizan (100 flower mountains)",
    "Q107393767": "100 Famous Kanto Mountains", "Q11656358": "100 Famous Kansai Mountains", "Q121076316": "Tama 100 Mountains",
    "Q11370318": "100 Famous Kyushu Mountains", "Q11526236": "100 Famous Tohoku Mountains", "Q11419761": "100 Famous Shikoku Mountains",
    "Q11363405": "100 Famous Chugoku Mountains", "Q30525558": "Korea Forest Service 100 Noted Mountains", "Q4682976": "Adirondack 46ers",
    "Q208126": "Seven Summits", "Q1855408": "Seven Second Summits", "Q31074657": "FEEC 100 Cims (Catalonia)", "Q137213195": "Lake Placid Nine",
    "Q20497979": "Bulgaria: Conqueror of the ten mountain peaks", "Q11086198": "Three Holy Mountains of Japan",
}
run("lists|p361", """SELECT ?l ?i ?co ?elev ?links ?entitle ?lab ?cc WHERE { VALUES ?l { %s } ?i wdt:P361 ?l . %s }""" % (
    " ".join("wd:" + q for q in LISTS), FIELDS))
out["_list_names"] = LISTS; save()

# c. all English-Wikipedia mountain articles in English-speaking countries
EN = {"US": "Q30", "CA": "Q16", "GB": "Q145", "IE": "Q27", "AU": "Q408", "NZ": "Q664", "ZA": "Q258", "SG": "Q334"}
for iso, cq in EN.items():
    for cls in ("Q8502", "Q54050", "Q207326"):
        run("en|%s|%s" % (iso, cls), """SELECT ?i ?links ?co ?elev ?entitle ?lab WHERE {
  ?i wdt:P31 wd:%s ; wdt:P17 wd:%s .
  ?en schema:about ?i ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?entitle .
  ?i wikibase:sitelinks ?links .
  OPTIONAL { ?i wdt:P625 ?co }
  OPTIONAL { ?i wdt:P2044 ?elev }
  OPTIONAL { ?i rdfs:label ?lab . FILTER(LANG(?lab)="en") }
}""" % (cls, cq))
log("STATS", STATS); log("ALL DONE")
