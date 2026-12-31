"""Stage 1b: OpenStreetMap peak nodes.
 A. every natural=peak / natural=volcano node that carries a wikidata tag, world-wide, tile by tile
 B. every NAMED peak node in the priority countries (the Philippines, Japan, Korea, Taiwan, Hong Kong, Malaysia, Indonesia, Thailand, Vietnam)
Each tile answer is cached by polite.fetch; a compact copy is kept in osm_peaks.json (keyed by node id). Requests are 12 s apart."""
import json, os, sys, time
from polite import fetch, STATS

EP = "https://overpass.openstreetmap.fr/api/interpreter"
OUT = "osm_peaks.json"
DONE = "osm_tiles_done.json"
peaks = json.load(open(OUT)) if os.path.exists(OUT) else {}
done = json.load(open(DONE)) if os.path.exists(DONE) else {}

def log(*a):
    print(*a); sys.stdout.flush()

def save():
    for name, obj in ((OUT, peaks), (DONE, done)):
        tmp = name + ".tmp"
        json.dump(obj, open(tmp, "w"), ensure_ascii=False)
        os.replace(tmp, name)

KEEP = ("name", "name:en", "int_name", "alt_name", "official_name", "loc_name", "name:ja", "name:ko", "name:zh", "name:tl", "name:id", "name:ms", "name:th", "name:vi", "name:de", "name:fr", "name:it", "name:es",
        "natural", "ele", "wikidata", "wikipedia", "summit:cross", "summit:register", "summit:pyramid", "tourism", "man_made", "prominence", "access", "volcano:status",
        "sac_scale", "climbing", "sport", "note", "description", "fixme", "religion", "historic", "survey_point", "information")

def tile(key, filt, box):
    if key in done:
        return
    q = "[out:json][timeout:300][maxsize:1073741824];\nnode[\"natural\"~\"^(peak|volcano)$\"]%s(%s,%s,%s,%s);\nout;" % ((filt,) + tuple(box))
    t = time.time()
    try:
        txt = fetch(EP, data={"data": q}, timeout=400, tries=3)
        d = json.loads(txt)
    except Exception as ex:
        log("  FAILED", key, repr(ex)[:160]); return
    els = d.get("elements", [])
    for e in els:
        tg = e.get("tags", {})
        rec = peaks.get(str(e["id"])) or {"lat": e["lat"], "lon": e["lon"], "t": {}}
        rec["lat"], rec["lon"] = e["lat"], e["lon"]
        rec["t"] = {k: v for k, v in tg.items() if k in KEEP}
        peaks[str(e["id"])] = rec
    done[key] = {"n": len(els), "remark": d.get("remark")}
    save()
    log("  ok", key, len(els), d.get("remark") or "", round(time.time() - t, 1), "s")

# B first (priority countries, named peaks)
B = {
    "PH": (4.5, 116.5, 21.5, 127.0), "TW": (21.8, 119.9, 25.4, 122.1), "HK": (22.14, 113.82, 22.58, 114.46),
    "KR": (33.0, 124.5, 38.7, 131.0), "JP_s": (24.0, 122.8, 30.0, 131.5), "JP_w": (30.0, 128.5, 36.0, 137.0), "JP_c": (34.0, 137.0, 38.0, 141.5),
    "JP_k": (36.0, 131.5, 38.0, 137.0), "JP_n": (38.0, 138.0, 46.0, 146.5), "JP_e": (30.0, 137.0, 34.0, 142.5),
    "MY_p": (1.2, 99.5, 6.8, 104.6), "MY_b": (0.8, 109.5, 7.5, 119.3), "ID_w": (-11.0, 95.0, 6.0, 110.0), "ID_c": (-11.0, 110.0, 6.0, 125.0),
    "ID_e": (-11.0, 125.0, 6.0, 141.1), "TH": (5.5, 97.3, 20.5, 105.7), "VN": (8.3, 102.1, 23.5, 109.5),
}
for k, box in B.items():
    tile("named|" + k, '["name"]', box)

# A world tiles (wikidata-tagged)
tiles = []
lat_bands = [(-60, -30), (-30, 0), (0, 30), (30, 50), (50, 85)]
for s, n in lat_bands:
    for w in range(-180, 180, 30):
        e = w + 30
        if (s, n) == (30, 50) and w in (-30, 0, 30):
            # dense Europe: split into 4
            for (s2, n2) in ((30, 40), (40, 45), (45, 47.5), (47.5, 50)):
                for (w2, e2) in ((w, w + 10), (w + 10, w + 20), (w + 20, w + 30)):
                    tiles.append(("wd|%s_%s_%s_%s" % (s2, w2, n2, e2), (s2, w2, n2, e2)))
        elif (s, n) == (50, 85) and w in (-30, 0, 30):
            for (w2, e2) in ((w, w + 10), (w + 10, w + 20), (w + 20, w + 30)):
                tiles.append(("wd|%s_%s_%s_%s" % (s, w2, n, e2), (s, w2, n, e2)))
        else:
            tiles.append(("wd|%s_%s_%s_%s" % (s, w, n, e), (s, w, n, e)))
log("tiles", len(tiles))
for k, box in tiles:
    tile(k, '["wikidata"]', box)
log("peaks", len(peaks), "STATS", STATS)
log("ALL DONE")
