"""English Wikipedia article text for the shortlist (50 titles per request, one shared Wikimedia budget).
Only small derived signals are kept (wikitext_signals.json): infobox fields, key-word counts, short evidence snippets."""
import json, os, re, sys
from wp import api
from polite import STATS

OUT = "wikitext_signals.json"
sig = json.load(open(OUT)) if os.path.exists(OUT) else {}

PAT = {
    "hike": re.compile(r"\bhik(e|es|ed|ing|ers?)\b|\btrails?\b|\btrailhead\b|footpath|walking track|\bwalk(s|ed|ing)? (up|to the (top|summit))|summit (trail|track|path|walk)|\btrek(s|king|kers?)?\b|\btramp(ing|ers?)?\b|bushwalk|hillwalk|\bpilgrim", re.I),
    "scramble": re.compile(r"\bscrambl\w*|class 3\b|class 4\b|grade [123] scramble|\bexposed\b|\bchains?\b|\bladders?\b|via ferrata|klettersteig|fixed (cables?|ropes?)|\bhands\b", re.I),
    "technical": re.compile(r"\bglaciers?\b|\bcrevass\w*|\bcrampons?\b|ice ax|\broped?\b|mountaineering|\balpinis\w*|technical (climb|ascent|route|difficult)|rock climbing|\bclass 5\b|\b5\.\d+\b|\b(PD|AD|TD|ED)[+-]?\b|first ascent|base camp|\bexpedition", re.I),
    "ride": re.compile(r"cable car|aerial tram\w*|gondola|funicular|chairlift|ropeway|rack railway|cog railway|mountain railway|road (leads|goes|runs|climbs|winds)? ?(up )?to the (summit|top)|toll road|auto road|drive to the (summit|top)|paved road|summit (station|road|parking)|accessible by (car|road|vehicle)", re.I),
    "ban": re.compile(r"(climbing|hiking|access|ascent|trekking|entry)( to the (summit|mountain|peak|top|crater))? (is|was|has been|are|were|remains) (now |currently |strictly |officially |legally )?(banned|prohibited|forbidden|illegal|not (allowed|permitted)|off[- ]limits|closed|restricted)|(ban|bans|banned|prohibit\w*|forbid\w*|forbade|closure|closed) (on |to |of |all |the |any )*(climb|hik|ascent|ascend|mountaineer|trek|public|visitors|tourists)|closed to (the public|climbers|climbing|visitors|hikers|tourists|trekkers)|no longer (allowed|permitted|possible) to climb|not (allowed|permitted) to (climb|summit|ascend)|(climb|hik)(ing)? (ban|closure)|off[- ]limits|exclusion zone|permanent danger zone|unclimbed|never been climbed|trespass", re.I),
    "permit": re.compile(r"permits? (is|are|was|were)? ?(required|needed|mandatory|necessary|must)|requires? (a |an )?(permit|reservation|guide)|(daily|annual|visitor) (quota|limit|cap)|limited to \d+|lottery|guide (is|are) (required|mandatory|compulsory)|mandatory guide|must be accompanied|reservation system|timed[- ]entry|entrance fee|climbing fee", re.I),
    "sacred": re.compile(r"\bsacred\b|\bholy\b|\btapu\b|\btaboo\b|spiritual(ly)? significan|traditional owners|\bdeity\b|abode of|\bshrine\b|\bpilgrim\w*|worship\w*|\bmonaster\w*|\btemple\b", re.I),
    "season": re.compile(r"climbing season|open (only )?(from|between|during)|closed (in|during|for the) winter|official (climbing )?season|season (runs|lasts|is) from|seasonal(ly)? (closed|closure)", re.I),
    "visitors": re.compile(r"[^.\n]{0,120}\b\d[\d,\.]*\s?(million|thousand)?\s?(visitors|hikers|climbers|walkers|ascents|people|trekkers|tourists|pilgrims)\b[^.\n]{0,60}\b(per|a|each|every) (year|annum|day)|annually[^.\n]{0,80}", re.I),
}
INFOBOX_KEYS = ("easiest_route", "normal_route", "access", "first_ascent", "elevation_m", "elevation_ft", "elevation", "prominence_m", "prominence_ft", "prominence",
                "listing", "location", "range", "type", "last_eruption", "native_name", "translation", "coordinates", "coords", "country", "region", "other_name", "name")

def strip_markup(s):
    s = re.sub(r"<ref[^>]*?/>|<ref[^>]*?>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    for _ in range(3):
        s = re.sub(r"\{\{(?:convert|cvt)\|([^|{}]*)\|([^|{}]*)[^{}]*\}\}", r"\1 \2", s, flags=re.I)
        s = re.sub(r"\{\{(?:lang|langx|native name|nihongo|transl)[^{}]*?\|([^|{}]*)\}\}", r"\1", s, flags=re.I)
        s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"'{2,}", "", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(s.split())

def infobox(text):
    out = {}
    head = text[:12000]
    for k in INFOBOX_KEYS:
        m = re.search(r"^\s*\|\s*%s\s*=\s*(.*?)\s*(?=\n\s*\||\n\}\})" % re.escape(k), head, re.M | re.S)
        if m and m.group(1).strip():
            raw = m.group(1).strip()
            out[k] = raw[:300] if k in ("coordinates", "coords", "elevation", "prominence") else strip_markup(raw)[:240]
    return out

def signals(text, ts):
    s = {"len": len(text), "ts": ts}
    ib = infobox(text)
    if ib:
        s["ib"] = ib
    plain = strip_markup(text)
    s["lead"] = plain[:600]
    for k, p in PAT.items():
        ms = list(p.finditer(plain))
        s[k] = len(ms)
        if k in ("ban", "permit", "season", "visitors", "ride", "scramble") and ms:
            sn = []
            for m in ms[:3]:
                a = max(0, m.start() - 140); b = min(len(plain), m.end() + 140)
                sn.append(plain[a:b])
            s[k + "_snip"] = sn
    return s

def fetch_titles(titles, B=50):
    todo = [t for t in titles if t not in sig]
    print("wikitext titles to fetch:", len(todo)); sys.stdout.flush()
    k = 0
    while k < len(todo):
        chunk = todo[k:k + B]
        got = set()
        cont = {}
        loops = 0
        norm_map = {}
        while True:
            p = {"action": "query", "titles": "|".join(chunk), "prop": "revisions", "rvprop": "content|timestamp", "rvslots": "main", "redirects": "1"}
            p.update(cont)
            try:
                d = api("en", p, cache=False)
            except Exception as ex:
                print("  request failed", repr(ex)[:120]); sys.stdout.flush(); break
            qy = (d or {}).get("query", {})
            for n in qy.get("normalized", []) + qy.get("redirects", []):
                norm_map[n["to"]] = norm_map.get(n["from"], n["from"])
            for pg in qy.get("pages", []):
                t = norm_map.get(pg["title"], pg["title"])
                if pg.get("missing"):
                    sig[t] = {"missing": True}; got.add(t); continue
                rev = (pg.get("revisions") or [None])[0]
                if not rev:
                    continue
                txt = rev.get("slots", {}).get("main", {}).get("content")
                if txt is None:
                    continue
                sig[t] = signals(txt, rev.get("timestamp"))
                if pg["title"] != t:
                    sig[t]["resolved_title"] = pg["title"]
                got.add(t)
            if "continue" in (d or {}) and loops < 12:
                cont = d["continue"]; loops += 1
            else:
                break
        for t in chunk:
            if t not in sig:
                sig[t] = {"failed": True}
        tmp = OUT + ".tmp"; json.dump(sig, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)
        k += len(chunk)
        print("  wikitext done", k, "/", len(todo), STATS); sys.stdout.flush()

if __name__ == "__main__":
    fetch_titles(json.load(open(sys.argv[1])))
    print("ALL DONE", len(sig))
