"""Stage 4: the shortlist that gets the expensive look-ups (OpenStreetMap surroundings, article text, exact page views)."""
import json, sys, collections
from assemble import build
from common import *

TIER_A = {"PH", "JP", "KR", "TW", "HK", "MY", "ID", "TH", "VN", "SG"}
CORE_LISTS = ("100 Famous Japanese Mountains", "Korea Forest Service 100 Noted Mountains", "Colorado 14ers", "California 14ers", "Adirondack 46ers",
              "New England 4000-footers", "Catskill High Peaks", "Southern Sixers", "US state high point", "UK country high point", "Yorkshire Three Peaks",
              "National Three Peaks (UK)", "Welsh 3000s", "Seven Summits", "Volcanic Seven Summits", "Eight-thousanders", "Taiwan Baiyue (100 Peaks)",
              "Canadian province/territory high point", "Australian state/territory high point", "Crown of Polish Mountains", "Lake Placid Nine",
              "Bulgaria: Conqueror of the ten mountain peaks", "Decade Volcanoes", "Sacred Mountains of China", "Three Holy Mountains of Japan")

ALPS = ("CH", "AT", "IT", "FR", "DE", "SI", "LI")
REGION_THR = {}
for _c in ALPS: REGION_THR[_c] = (2000, 16)
for _c in ("NO", "SE", "FI", "IS", "DK", "FO", "GL"): REGION_THR[_c] = (1500, 11)
for _c in ("ES", "PT", "GR", "TR", "MA", "CY", "MT", "AD"): REGION_THR[_c] = (1500, 11)
for _c in ("TZ", "KE", "UG", "RW", "ET", "ZA", "LS", "MW", "NA", "ZW", "MZ", "ZM", "BW", "SZ", "MG", "MU", "RE", "CM", "CD", "BI", "SC", "CV", "EG", "TN", "DZ", "GH", "NG", "SN", "ST", "GQ", "ER", "DJ", "SD", "SS", "AO", "LR", "SL", "GN", "CI", "ML", "NE", "TD", "LY", "KM", "SH"): REGION_THR[_c] = (1500, 9)
for _c in ("AR", "CL", "PE", "BO", "EC", "CO", "VE", "BR", "MX", "GT", "CR", "PA", "SV", "HN", "NI", "BZ", "CU", "DO", "JM", "HT", "PR", "LC", "VC", "DM", "GD", "KN", "TT", "GY", "SR", "UY", "PY", "MQ", "GP", "BB", "AG"): REGION_THR[_c] = (1500, 11)
for _c in ("AU", "NZ", "CA", "IE", "FJ", "PG", "WS", "TO", "VU", "NC", "PF"): REGION_THR[_c] = (2000, 14)
for _c in ("US", "GB"): REGION_THR[_c] = (4000, 30)

def in_hk(it):
    return inbox(it, 22.14, 113.82, 22.58, 114.46)

def make():
    items, lists, pc, un, by_title = build()
    cs = json.load(open("clickstream_cands.json"))["data"]
    sl = {}
    why = collections.Counter()
    for q, it in items.items():
        if not is_mtn(it) or "lat" not in it:
            continue
        pv = sum(cs.get(it.get("en", ""), [0]))
        ls = lists.get(q, [])
        iso = set(it["iso"]) | ({"HK"} if in_hk(it) else set())
        r = None
        thr = REGION_THR.get(next((i for i in it["iso"] if i in REGION_THR), None), (4000, 20))
        if in_hk(it):
            thr = (800, 8)
        if pv >= 4000:
            r = "pv>=4000"
        elif any(l.split(":")[0] in CORE_LISTS or l in CORE_LISTS for l in ls):
            r = "core list"
        elif iso & TIER_A and (pv >= 800 or it["links"] >= 8):
            r = "tier A"
        elif pv >= thr[0] or it["links"] >= thr[1]:
            r = "regional threshold"
        elif ls and (pv >= 1500 or it["links"] >= 10):
            r = "other list + some popularity"
        elif any(l.startswith("Country high point") for l in ls) and (pv >= 1000 or it["links"] >= 12):
            r = "country high point"
        elif any(l in ("Taiwan Xiao Baiyue (small 100)", "200 Famous Japanese Mountains", "300 Famous Japanese Mountains") for l in ls):
            r = "tier A list"
        elif any(l.startswith("Wikipedia: List of mountains") for l in ls) and iso & {"PH", "HK", "MY", "TH"}:
            r = "tier A list"
        if r:
            sl[q] = {"qid": q, "why": r, "pv_cs": pv, "lists": ls}
            why[r] += 1
    return items, lists, cs, sl, why

if __name__ == "__main__":
    items, lists, cs, sl, why = make()
    print("shortlist", len(sl), dict(why))
    c = collections.Counter()
    for q in sl:
        for i in items[q]["iso"][:1] or ["??"]:
            c[i] += 1
    print(c.most_common(60))
    json.dump(sl, open("shortlist.json", "w"), ensure_ascii=False)
