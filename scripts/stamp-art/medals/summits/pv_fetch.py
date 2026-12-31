"""English Wikipedia page views, 12 full months (December 2025 - November 2026), one article per request from the Wikimedia REST
metrics service ('user' agent class only, all access methods). Works through pv_queue.json in order; keeps going until a file named
pv_stop appears. The pause between requests adapts: it grows after every 429 and shrinks slowly after a long clean run."""
import json, os, sys, time, urllib.parse
import polite
from polite import fetch, STATS

OUT = "pageviews.json"
pv = json.load(open(OUT)) if os.path.exists(OUT) else {}
START, END = "2025120100", "2026113000"

def log(*a):
    print(*a); sys.stdout.flush()

def save():
    tmp = OUT + ".tmp"
    json.dump(pv, open(tmp, "w"), ensure_ascii=False)
    os.replace(tmp, OUT)

gap = 1.0
polite.GAP["wikimedia-rest"] = gap
clean = 0
n_done = 0
while True:
    if os.path.exists("pv_stop"):
        break
    try:
        queue = json.load(open("pv_queue.json"))
    except Exception:
        time.sleep(10); continue
    todo = [t for t in queue if t not in pv]
    if not todo:
        save(); time.sleep(20); continue
    for t in todo[:200]:
        if os.path.exists("pv_stop"):
            break
        u = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia.org/all-access/user/%s/monthly/%s/%s" % (
            urllib.parse.quote(t.replace(" ", "_"), safe=""), START, END)
        before = STATS["429"]
        try:
            txt = fetch(u, tries=6)
        except Exception as ex:
            log("FAILED", t, repr(ex)[:120]); pv[t] = {"error": True}; continue
        if STATS["429"] > before:
            gap = min(gap * 1.4, 6.0); clean = 0
            polite.GAP["wikimedia-rest"] = gap
            log("429 -> gap now", round(gap, 2))
        else:
            clean += 1
            if clean >= 150 and gap > 0.8:
                gap = max(gap * 0.9, 0.8); clean = 0
                polite.GAP["wikimedia-rest"] = gap
        if not txt:
            pv[t] = {"views": None, "months": 0}
        else:
            items = json.loads(txt).get("items", [])
            pv[t] = {"views": sum(i["views"] for i in items), "months": len(items), "max_month": max([i["views"] for i in items] or [0])}
        n_done += 1
        if n_done % 25 == 0:
            save()
        if n_done % 200 == 0:
            log("done", n_done, "have", len(pv), "queue left", len([x for x in queue if x not in pv]), "gap", round(gap, 2), STATS)
    save()
save()
log("STOPPED", len(pv), STATS)
