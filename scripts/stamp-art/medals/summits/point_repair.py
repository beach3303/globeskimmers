"""Summit points that the elevation model calls doubtful (ground 40+ m higher within 250 m, or model 150+ m under the stated height)
are searched again: the highest model cell within about 1 km (7x7 grid, 350 m), refined on a 5x5 grid (100 m). The new point is accepted only
when it is 40+ m higher than the old one AND its model height fits the stated height (-150 .. +60 m). If an OpenStreetMap peak node lies
within 200 m of it, that node is used. Typical cause: a volcano node mapped in the crater, or a Wikidata point on the massif.
-> point_repair.json keyed by record key."""
import json, os, sys, math
from polite import fetch, GAP
from common import dist_km

GAP["api.opentopodata.org"] = 1.3
OUT = "point_repair.json"
rep = json.load(open(OUT)) if os.path.exists(OUT) else {}

def grid(lat, lon, n, step):
    pts = []
    h = n // 2
    for i in range(-h, h + 1):
        for j in range(-h, h + 1):
            pts.append((lat + i * step / 110540.0, lon + j * step / (111320.0 * max(0.05, math.cos(math.radians(lat))))))
    return pts

def model(pts):
    res = []
    for k in range(0, len(pts), 100):
        ch = pts[k:k + 100]
        url = "https://api.opentopodata.org/v1/mapzen?locations=" + "|".join("%.5f,%.5f" % p for p in ch)
        d = json.loads(fetch(url, tries=4, timeout=60))
        res += [x.get("elevation") for x in d["results"]]
    return res

def run(todo, peaks_near):
    """Two entries per request on the coarse grid (7x7, 350 m), four per request on the fine grid (5x5, 100 m): the service allows 1,000 requests a day."""
    print("points to search again:", len(todo)); sys.stdout.flush()
    for k in range(0, len(todo), 4):
        ch = todo[k:k + 4]
        try:
            coarse = []
            for i in range(0, len(ch), 2):
                pair = ch[i:i + 2]
                pts = []
                for r in pair:
                    pts += grid(r["lat"], r["lon"], 7, 350.0)
                vals = model(pts)
                for j, r in enumerate(pair):
                    g = pts[j * 49:(j + 1) * 49]; v = vals[j * 49:(j + 1) * 49]
                    bi = max(range(49), key=lambda i: v[i] if v[i] is not None else -1e9)
                    coarse.append(g[bi])
            pts = []
            for c in coarse:
                pts += grid(c[0], c[1], 5, 100.0)
            vals = model(pts)
        except Exception as ex:
            print("  failed batch", k, repr(ex)[:100]); sys.stdout.flush(); continue
        for j, r in enumerate(ch):
            g = pts[j * 25:(j + 1) * 25]; v = vals[j * 25:(j + 1) * 25]
            bi = max(range(25), key=lambda i: v[i] if v[i] is not None else -1e9)
            la, lo, h = g[bi][0], g[bi][1], v[bi]
            key = r["key"]
            old = r["dem"]["model_m"]; st = r["elevation_m"]
            res = {"old_lat": r["lat"], "old_lon": r["lon"], "old_source": r["coordinate_source"], "old_model_m": old, "found_lat": round(la, 6), "found_lon": round(lo, 6),
                   "found_model_m": round(h) if h is not None else None, "moved_m": round(dist_km(r["lat"], r["lon"], la, lo) * 1000), "accepted": False}
            if h is not None and old is not None and st is not None and h - old >= 40 and (st - 150) <= h <= (st + 60):
                res["accepted"] = True
                cand = [(dist_km(la, lo, p["lat"], p["lon"]), p) for p in peaks_near.get(key, [])]
                cand = [c for c in cand if c[0] <= 0.2]
                if cand:
                    d, p = min(cand, key=lambda c: c[0])
                    res.update({"node": p["id"], "node_lat": p["lat"], "node_lon": p["lon"], "node_name": p.get("name"), "node_ele": p.get("ele"), "node_d_m": round(d * 1000)})
            rep[key] = res
        tmp = OUT + ".tmp"; json.dump(rep, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)
        if (k // 4) % 10 == 0:
            print("  searched", k + len(ch), "/", len(todo)); sys.stdout.flush()

if __name__ == "__main__":
    recs = {r["key"]: r for r in json.load(open("records_all.json"))}
    dem = json.load(open("dem.json"))
    acc = json.load(open("osm_access.json"))
    out = json.load(open("summits.json"))
    keys = {(o["wikidata_id"], o["osm_id"]): o for o in out}
    todo, peaks_near = [], {}
    for k, d in dem.items():
        r = recs.get(k)
        if not r or (r["wikidata_id"], r["osm_id"]) not in keys or r.get("elevation_m") is None:
            continue
        if abs(d["lat"] - r["lat"]) > 1e-5 or abs(d["lon"] - r["lon"]) > 1e-5:
            continue
        if k in rep and abs(rep[k]["old_lat"] - r["lat"]) < 1e-5 and abs(rep[k]["old_lon"] - r["lon"]) < 1e-5:
            continue
        ms, nb = d.get("model_minus_stated_m"), d.get("highest_neighbour_250m_minus_point_m")
        if (nb is not None and nb > 40) or (ms is not None and ms < -150):
            r = dict(r, dem=d)
            todo.append(r)
            peaks_near[k] = (acc.get(k) or {}).get("peaks", [])
    todo.sort(key=lambda r: -(r["pageviews_12mo"] or 0))
    run(todo, peaks_near)
    print("ALL DONE", len(rep), "accepted", sum(1 for v in rep.values() if v["accepted"]))
