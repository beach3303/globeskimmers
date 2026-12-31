"""Independent look at each summit point with an open elevation model (api.opentopodata.org, 'mapzen' ~30 m grid; 100 points a request,
at most one request a second). For each point: the model height at the point and at 8 points 250 m around it.
 - 'model_m' far below the stated height  -> the point may be off the top (or the top is too sharp for a 30 m grid)
 - a neighbour clearly higher than the point -> higher ground within 250 m: the point is probably not the top
Result: dem.json keyed by record key."""
import json, os, sys, math, time
from polite import fetch, GAP

GAP["api.opentopodata.org"] = 1.3
OUT = "dem.json"
dem = json.load(open(OUT)) if os.path.exists(OUT) else {}

def offsets(lat, lon, r=250.0):
    pts = [(lat, lon)]
    for k in range(8):
        a = math.radians(45 * k)
        pts.append((lat + r * math.cos(a) / 110540.0, lon + r * math.sin(a) / (111320.0 * max(0.05, math.cos(math.radians(lat))))))
    return pts

def run(recs):
    todo = [r for r in recs if r["key"] not in dem or abs(dem[r["key"]].get("lat", 0) - r["lat"]) > 1e-5 or abs(dem[r["key"]].get("lon", 0) - r["lon"]) > 1e-5]
    print("dem points to check:", len(todo)); sys.stdout.flush()
    B = 11  # 11 summits x 9 points = 99 locations
    for k in range(0, len(todo), B):
        ch = todo[k:k + B]
        locs = []
        for r in ch:
            locs += offsets(r["lat"], r["lon"])
        url = "https://api.opentopodata.org/v1/mapzen?locations=" + "|".join("%.5f,%.5f" % p for p in locs)
        try:
            d = json.loads(fetch(url, tries=4, timeout=60))
        except Exception as ex:
            print("  dem batch failed", repr(ex)[:120]); sys.stdout.flush(); continue
        res = d.get("results", [])
        if len(res) != len(locs):
            print("  dem size mismatch"); continue
        for i, r in enumerate(ch):
            vals = [x.get("elevation") for x in res[i * 9:(i + 1) * 9]]
            c = vals[0]
            nb = [v for v in vals[1:] if v is not None]
            rec = {"lat": r["lat"], "lon": r["lon"], "model_m": round(c) if c is not None else None}
            if c is not None and nb:
                rec["highest_neighbour_250m_minus_point_m"] = round(max(nb) - c)
            if c is not None and r.get("elevation_m") is not None:
                rec["model_minus_stated_m"] = round(c - r["elevation_m"])
            dem[r["key"]] = rec
        tmp = OUT + ".tmp"; json.dump(dem, open(tmp, "w")); os.replace(tmp, OUT)
        if (k // B) % 20 == 0:
            print("  dem done", k + len(ch), "/", len(todo)); sys.stdout.flush()

if __name__ == "__main__":
    recs = json.load(open("records_all.json"))
    keep = None
    if len(sys.argv) > 1 and sys.argv[1] == "final":
        keys = {(o["wikidata_id"], o["osm_id"]) for o in json.load(open("summits.json"))}
        recs = [r for r in recs if (r["wikidata_id"], r["osm_id"]) in keys]
    run(recs)
    print("ALL DONE", len(dem))
