"""Local names, region and range for the candidate records (Wikidata). details2.json keyed by id; resume-safe."""
import json, os, sys
from polite import sparql, rows

OUT = "details2.json"
d2 = json.load(open(OUT)) if os.path.exists(OUT) else {}
LANGS = ["ja", "ko", "zh", "zh-tw", "zh-hk", "zh-hant", "tl", "ceb", "id", "ms", "th", "vi", "de", "fr", "it", "es", "el", "tr", "nb", "nn", "sv", "fi", "is", "pt", "ru", "ar", "hi", "ne",
         "ca", "pl", "cs", "sk", "sl", "hr", "sr", "bg", "ro", "hu", "uk", "he", "fa", "sw", "mi", "haw", "cy", "gd", "ga", "eu", "ka", "hy", "ur", "bn", "ta", "ml", "kn", "te", "mr", "si", "my", "km", "lo", "mn", "am", "qu", "gl", "sq", "mk", "da", "nl", "smn", "se"]

def fetch(ids, B=120):
    todo = [i for i in ids if i not in d2]
    print("details2 to fetch:", len(todo)); sys.stdout.flush()
    for k in range(0, len(todo), B):
        ch = todo[k:k + B]
        vals = " ".join("wd:" + i for i in ch)
        got = {i: {"labels": {}, "admin": [], "range": [], "native": [], "prominence": None, "desc": None} for i in ch}
        try:
            q1 = "SELECT ?i ?l WHERE { VALUES ?i { %s } ?i rdfs:label ?l . FILTER(LANG(?l) IN (%s)) }" % (vals, ",".join('"%s"' % x for x in LANGS))
            r = sparql(q1, timeout=120, tries=3)
            for b in r["results"]["bindings"]:
                got[b["i"]["value"].rsplit("/", 1)[1]]["labels"][b["l"]["xml:lang"]] = b["l"]["value"]
            q2 = """SELECT ?i ?admLabel ?rangeLabel ?native ?prom ?desc WHERE { VALUES ?i { %s }
              OPTIONAL { ?i wdt:P131 ?adm . ?adm rdfs:label ?admLabel . FILTER(LANG(?admLabel)="en") }
              OPTIONAL { ?i wdt:P4552 ?range . ?range rdfs:label ?rangeLabel . FILTER(LANG(?rangeLabel)="en") }
              OPTIONAL { ?i wdt:P1705 ?native }
              OPTIONAL { ?i wdt:P2660 ?prom }
              OPTIONAL { ?i schema:description ?desc . FILTER(LANG(?desc)="en") } }""" % vals
            r = sparql(q2, timeout=120, tries=3)
            for b in r["results"]["bindings"]:
                g = got[b["i"]["value"].rsplit("/", 1)[1]]
                if "admLabel" in b and b["admLabel"]["value"] not in g["admin"]:
                    g["admin"].append(b["admLabel"]["value"])
                if "rangeLabel" in b and b["rangeLabel"]["value"] not in g["range"]:
                    g["range"].append(b["rangeLabel"]["value"])
                if "native" in b:
                    x = [b["native"]["value"], b["native"].get("xml:lang")]
                    if x not in g["native"]:
                        g["native"].append(x)
                if "prom" in b:
                    try:
                        g["prominence"] = float(b["prom"]["value"])
                    except ValueError:
                        pass
                if "desc" in b:
                    g["desc"] = b["desc"]["value"]
        except Exception as ex:
            print("  details2 batch failed", k, repr(ex)[:160]); sys.stdout.flush(); continue
        d2.update(got)
        tmp = OUT + ".tmp"; json.dump(d2, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)
        print("  details2 done", k + len(ch), "/", len(todo)); sys.stdout.flush()

if __name__ == "__main__":
    recs = json.load(open("records_all.json"))
    fetch(sorted({r["wikidata_id"] for r in recs if r.get("wikidata_id")}))
    print("ALL DONE", len(d2))
