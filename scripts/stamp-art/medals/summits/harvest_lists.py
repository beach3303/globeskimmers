"""Stage 1c: named lists taken from Wikipedia list pages (MediaWiki action API, 6.5 s apart).
For every list page: all article links on the page -> their Wikidata ids (pageprops). The class filter (is it a mountain?) is applied later,
so a list page that also links other mountains in passing can add a few false members: see README."""
import json, os, sys
from wp import api
from polite import STATS

OUT = "lists_raw.json"
out = json.load(open(OUT)) if os.path.exists(OUT) else {}

LISTS = [
    ("Munros", "en", "List of Munro mountains"),
    ("Wainwrights", "en", "List of Wainwrights"),
    ("Colorado 14ers", "en", "List of Colorado fourteeners"),
    ("California 14ers", "en", "List of California fourteeners"),
    ("US 14ers", "en", "Fourteener"),
    ("New England 4000-footers", "en", "Four-thousand footers"),
    ("Adirondack 46ers", "en", "Adirondack High Peaks"),
    ("Catskill High Peaks", "en", "Catskill High Peaks"),
    ("Southern Sixers", "en", "Southern Sixers"),
    ("Taiwan Baiyue (100 Peaks)", "en", "100 Peaks of Taiwan"),
    ("Taiwan Xiao Baiyue (small 100)", "zh", "台灣小百岳"),
    ("Hong Kong peaks list", "en", "List of mountains, peaks and hills in Hong Kong"),
    ("Philippines mountains list", "en", "List of mountains in the Philippines"),
    ("Philippines active volcanoes", "en", "List of active volcanoes in the Philippines"),
    ("Malaysia mountains list", "en", "List of mountains in Malaysia"),
    ("Thailand mountains list", "en", "List of mountains in Thailand"),
    ("Vietnam mountains list", "en", "List of mountains in Vietnam"),
    ("Indonesia volcanoes list", "en", "List of volcanoes in Indonesia"),
    ("Korea mountains list", "en", "List of mountains in Korea"),
    ("Seven Summits", "en", "Seven Summits"),
    ("Volcanic Seven Summits", "en", "Volcanic Seven Summits"),
    ("Eight-thousanders", "en", "Eight-thousander"),
    ("Alpine 4000ers", "en", "List of Alpine four-thousanders"),
    ("Yorkshire Three Peaks", "en", "Yorkshire Three Peaks"),
    ("National Three Peaks", "en", "National Three Peaks Challenge"),
    ("Welsh 3000s", "en", "Welsh 3000s"),
    ("Cascade volcanoes", "en", "List of Cascade volcanoes"),
    ("Decade Volcanoes", "en", "Decade Volcanoes"),
    ("Sacred Mountains of China", "en", "Sacred Mountains of China"),
    ("US state high points", "en", "List of U.S. states and territories by elevation"),
    ("Country high points", "en", "List of elevation extremes by country"),
    ("Irish county high points", "en", "List of Irish counties by highest point"),
    ("Crown of Polish Mountains", "en", "Crown of Polish Mountains"),
    ("Canada province high points", "en", "List of highest points of Canadian provinces and territories"),
    ("Australia state high points", "en", "List of highest points of Oceanian countries"),
    ("Seven Hills / Tupuna Maunga", "en", "Auckland volcanic field"),
    ("Japan 100 Famous (page)", "en", "100 Famous Japanese Mountains"),
    ("Korea 100 (page)", "ko", "대한민국의 100대 명산"),
]

def log(*a):
    print(*a); sys.stdout.flush()

def page_links(lang, title):
    items = {}
    cont = {}
    n = 0
    while True:
        p = {"action": "query", "generator": "links", "titles": title, "gplnamespace": "0", "gpllimit": "500",
             "prop": "pageprops", "ppprop": "wikibase_item|disambiguation", "redirects": "1"}
        p.update(cont)
        d = api(lang, p)
        if not d:
            break
        for pg in d.get("query", {}).get("pages", []):
            pp = pg.get("pageprops") or {}
            if "wikibase_item" in pp and "disambiguation" not in pp:
                items[pg["title"]] = pp["wikibase_item"]
        n += 1
        if "continue" in d and n < 30:
            cont = d["continue"]
        else:
            break
    return items

for name, lang, title in LISTS:
    key = "%s|%s|%s" % (name, lang, title)
    if key in out:
        continue
    try:
        # does the page exist?
        d = api(lang, {"action": "query", "titles": title, "redirects": "1"})
        pg = (d or {}).get("query", {}).get("pages", [{}])[0]
        if pg.get("missing"):
            log("MISSING", key)
            out[key] = {"missing": True}
        else:
            items = page_links(lang, pg.get("title", title))
            out[key] = {"resolved_title": pg.get("title"), "items": items}
            log("ok", key, "->", pg.get("title"), len(items))
    except Exception as ex:
        log("FAILED", key, repr(ex)[:160])
        continue
    json.dump(out, open(OUT, "w"), ensure_ascii=False)
log("STATS", STATS)
log("ALL DONE")
