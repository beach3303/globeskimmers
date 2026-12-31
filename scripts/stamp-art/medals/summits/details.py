"""Fetch basic facts for Wikidata ids that are not in the pool (members of list pages, curated names ...).
details.json is keyed by id; only missing ids are asked for (resume-safe)."""
import json, os, sys, re
from polite import sparql, rows
from pool import parse_point

OUT = "details.json"
det = json.load(open(OUT)) if os.path.exists(OUT) else {}

def fetch_details(ids, B=150, verbose=True):
    todo = sorted(i for i in set(ids) if i not in det and re.match(r"^Q\d+$", i))
    if verbose:
        print("details to fetch:", len(todo)); sys.stdout.flush()
    for k in range(0, len(todo), B):
        chunk = todo[k:k + B]
        q = """SELECT ?i ?c ?links ?co ?elev ?entitle ?lab ?cc WHERE {
  VALUES ?i { %s }
  OPTIONAL { ?i wdt:P31 ?c }
  OPTIONAL { ?i wikibase:sitelinks ?links }
  OPTIONAL { ?i wdt:P625 ?co }
  OPTIONAL { ?i wdt:P2044 ?elev }
  OPTIONAL { ?en schema:about ?i ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?entitle }
  OPTIONAL { ?i rdfs:label ?lab . FILTER(LANG(?lab)="en") }
  OPTIONAL { ?i wdt:P17 ?country . ?country wdt:P297 ?cc }
}""" % " ".join("wd:" + i for i in chunk)
        try:
            rs = rows(sparql(q, timeout=120, tries=3))
        except Exception as ex:
            print("  details batch failed", k, repr(ex)[:160]); sys.stdout.flush(); continue
        got = {}
        for r in rs:
            i = r["i"].rsplit("/", 1)[1]
            it = got.setdefault(i, {"qid": i, "iso": [], "links": 0, "classes": [], "elevs": []})
            if r.get("c"):
                c = r["c"].rsplit("/", 1)[1]
                if c not in it["classes"]: it["classes"].append(c)
            if r.get("links"): it["links"] = max(it["links"], int(r["links"]))
            if r.get("co") and "lat" not in it:
                p = parse_point(r["co"])
                if p: it["lat"], it["lon"] = p
            if r.get("elev"):
                try:
                    e = float(r["elev"])
                    if e not in it["elevs"]: it["elevs"].append(e)
                except ValueError: pass
            if r.get("entitle"): it["en"] = r["entitle"]
            if r.get("lab"): it["lab"] = r["lab"]
            if r.get("cc") and r["cc"] not in it["iso"]: it["iso"].append(r["cc"])
        for i in chunk:
            det[i] = got.get(i, {"qid": i, "missing": True, "iso": [], "links": 0, "classes": [], "elevs": []})
        tmp = OUT + ".tmp"; json.dump(det, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)
        if verbose:
            print("  details done", k + len(chunk), "/", len(todo)); sys.stdout.flush()
    return det

if __name__ == "__main__":
    ids = json.load(open(sys.argv[1]))
    fetch_details(ids)
    print("ALL DONE", len(det))
