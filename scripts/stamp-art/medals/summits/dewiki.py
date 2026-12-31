"""German Wikipedia mountain infoboxes carry a 'NORMALWEG' (normal route) line for peaks world-wide, a height and a summit point.
1. German article titles for the candidates (Wikidata)   2. article text, 50 per request   3. keep only the infobox lines. -> dewiki.json"""
import json, os, re, sys
from polite import sparql, rows, STATS
from wp import api

OUT = "dewiki.json"
dw = json.load(open(OUT)) if os.path.exists(OUT) else {"titles": {}, "ib": {}}

def save():
    tmp = OUT + ".tmp"; json.dump(dw, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)

def titles_for(qids):
    todo = [q for q in qids if q not in dw["titles"]]
    print("dewiki titles to look up:", len(todo)); sys.stdout.flush()
    for k in range(0, len(todo), 300):
        ch = todo[k:k + 300]
        try:
            r = rows(sparql("SELECT ?i ?t WHERE { VALUES ?i { %s } ?a schema:about ?i ; schema:isPartOf <https://de.wikipedia.org/> ; schema:name ?t }" % " ".join("wd:" + q for q in ch), timeout=120, tries=3))
        except Exception as ex:
            print("  failed", repr(ex)[:120]); continue
        got = {x["i"].rsplit("/", 1)[1]: x["t"] for x in r}
        for q in ch:
            dw["titles"][q] = got.get(q)
        save()
        print("  titles", k + len(ch), "/", len(todo)); sys.stdout.flush()

KEYS = ("NORMALWEG", "HÖHE", "BREITENGRAD", "LÄNGENGRAD", "ERSCHLIESSUNG", "BESONDERHEITEN", "TYP", "LAGE", "GEBIRGE")

KW = {
    "hike": re.compile(r"Wander(weg|ung|er|route|pfad)|Bergwander|Aufstieg|Gipfelkreuz|\\bSteig\\b|markiert|Rundweg|Spazier|Wanderziel|Ausflugsziel|Aussichts(punkt|berg|turm|plattform)|Besteigung ist", re.I),
    "ride": re.compile(r"Seilbahn|Gondelbahn|Sessel(lift|bahn)|Zahnradbahn|Standseilbahn|Bergbahn|Fahrstraße|Mautstraße|Kabinenbahn", re.I),
    "scramble": re.compile(r"Klettersteig|Kraxel|leichte Kletterei|ausgesetzt|Drahtseil|versichert|Trittsicherheit|Schwindelfreiheit|Schwierigkeitsgrad I\\b|UIAA I\\b", re.I),
    "technical": re.compile(r"Hochtour|Gletscher|Eistour|Kletter(route|tour|ei)|Erstbesteig|Seilschaft|Steigeisen|Eispickel|UIAA (III|IV|V|VI)|Schwierigkeitsgrad (III|IV|V|VI)", re.I),
}

def parse(text):
    out = {"len": len(text)}
    for k, p in KW.items():
        out["kw_" + k] = len(p.findall(text))
    head = text[:8000]
    if not re.search(r"\{\{\s*Infobox Berg", head):
        return out
    for k in KEYS:
        m = re.search(r"^\s*\|\s*%s\s*=[ \t]*(.*)$" % k, head, re.M)
        if m and m.group(1).strip():
            v = m.group(1).strip()
            v = re.sub(r"<ref[^>]*?/>|<ref[^>]*?>.*?</ref>", "", v)
            v = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", v)
            v = re.sub(r"\{\{[^{}]*\}\}", "", v)
            out[k] = v.strip()[:200]
    return out

def fetch(qids):
    tl = [(q, dw["titles"][q]) for q in qids if dw["titles"].get(q) and q not in dw["ib"]]
    print("dewiki articles to fetch:", len(tl)); sys.stdout.flush()
    for k in range(0, len(tl), 50):
        ch = tl[k:k + 50]
        back = {t: q for q, t in ch}
        try:
            d = api("de", {"action": "query", "titles": "|".join(t for _, t in ch), "prop": "revisions", "rvprop": "content", "rvslots": "main"}, cache=False)
        except Exception as ex:
            print("  request failed", repr(ex)[:120]); sys.stdout.flush(); continue
        qy = (d or {}).get("query", {})
        nm = {n["to"]: n["from"] for n in qy.get("normalized", [])}
        for pg in qy.get("pages", []):
            t = nm.get(pg["title"], pg["title"])
            q = back.get(t)
            if not q:
                continue
            rev = (pg.get("revisions") or [None])[0]
            txt = rev.get("slots", {}).get("main", {}).get("content") if rev else None
            dw["ib"][q] = parse(txt) if txt else {}
        for q, t in ch:
            dw["ib"].setdefault(q, {})
        save()
        print("  dewiki done", k + len(ch), "/", len(tl), STATS); sys.stdout.flush()

if __name__ == "__main__":
    recs = json.load(open("records_all.json"))
    # those that still lack a reach class first
    recs.sort(key=lambda r: (0 if r["reach"] is None else (1 if (r["reach_basis"] or "").startswith("article key") else 2), -(r["pageviews_12mo"] or 0)))
    qids = [r["wikidata_id"] for r in recs if r.get("wikidata_id")]
    titles_for(qids)
    fetch(qids)
    print("ALL DONE", len(dw["ib"]), "with a normal route:", sum(1 for v in dw["ib"].values() if v.get("NORMALWEG")))
