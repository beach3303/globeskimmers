"""Stage 2: what OpenStreetMap shows around each summit point.
For each candidate (key, lat, lon): ways tagged highway within 250 m (with geometry), hiking/foot route relations that use those ways,
lifts and railway stations within 350 m, summit furniture within 150 m, peak nodes within 1.2 km.
Batches of 25 points per request, requests 12 s apart, answers cached. Result: osm_access.json keyed by candidate key."""
import json, os, sys, math, time
from polite import fetch, STATS

EP = "https://overpass.openstreetmap.fr/api/interpreter"
OUT = "osm_access.json"
acc = json.load(open(OUT)) if os.path.exists(OUT) else {}

def dist_m(a, b, c, d):
    R = 6371000.0
    p1, p2 = math.radians(a), math.radians(c)
    x = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(d - b) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(x))

def seg_dist(lat, lon, a, b):
    """distance in m from (lat,lon) to segment a-b (each a dict lat/lon), flat approximation; also returns the nearest point."""
    kx = 111320.0 * math.cos(math.radians(lat)); ky = 110540.0
    ax, ay = (a["lon"] - lon) * kx, (a["lat"] - lat) * ky
    bx, by = (b["lon"] - lon) * kx, (b["lat"] - lat) * ky
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, -(ax * dx + ay * dy) / L))
    px, py = ax + t * dx, ay + t * dy
    return math.hypot(px, py), (lat + py / ky, lon + px / kx)

WAYKEYS = ("highway", "sac_scale", "trail_visibility", "name", "access", "foot", "motor_vehicle", "vehicle", "surface", "tracktype", "via_ferrata_scale",
           "ladder", "assisted_trail", "safety_rope", "rungs", "bridge", "tunnel", "service", "smoothness", "toll", "bicycle", "step_count", "handrail", "climbing", "ref", "informal", "mtb:scale", "incline", "layer")

def build(batch):
    parts = ["[out:json][timeout:240];"]
    for key, lat, lon in batch:
        p = "%.6f,%.6f" % (lat, lon)
        parts.append('make marker key="%s"; out;' % key)
        parts.append('way(around:250,%s)[highway]->.w; .w out tags geom qt;' % p)
        parts.append('rel(bw.w)[route~"^(hiking|foot)$"]; out tags qt;')
        parts.append('(nwr(around:350,%s)[aerialway]; nwr(around:350,%s)[railway~"^(station|halt|funicular)$"]; '
                     'nwr(around:150,%s)[tourism~"^(viewpoint|alpine_hut|wilderness_hut|attraction|information)$"]; '
                     'nwr(around:150,%s)[man_made~"^(cross|tower|mast|survey_point|observatory|communications_tower|cairn)$"]; '
                     'nwr(around:150,%s)[amenity~"^(restaurant|cafe|shelter|parking|place_of_worship|toilets)$"]; '
                     'nwr(around:150,%s)[historic]; nwr(around:250,%s)[natural=glacier]; '
                     'node(around:1200,%s)[natural~"^(peak|volcano)$"];); out tags center qt;' % (p, p, p, p, p, p, p, p))
    return "\n".join(parts)

def run_batch(batch):
    q = build(batch)
    txt = fetch(EP, data={"data": q}, timeout=300, tries=20, max_delay=300)
    d = json.loads(txt)
    if d.get("remark"):
        sys.stderr.write("remark: %s\n" % d["remark"][:200])
    cur = None
    res = {}
    coords = {k: (la, lo) for k, la, lo in batch}
    for e in d.get("elements", []):
        if e["type"] == "marker":
            cur = e["tags"]["key"]
            res[cur] = {"lat": coords[cur][0], "lon": coords[cur][1], "ways": [], "rels": [], "pois": [], "peaks": [], "glacier": False}
            continue
        if cur is None:
            continue
        la, lo = coords[cur]
        tg = e.get("tags", {})
        if e["type"] == "way" and "geometry" in e and "highway" in tg:
            g = e["geometry"]
            best = (1e9, None)
            for i in range(len(g) - 1):
                dd, pt = seg_dist(la, lo, g[i], g[i + 1])
                if dd < best[0]:
                    best = (dd, pt)
            if len(g) == 1:
                best = (dist_m(la, lo, g[0]["lat"], g[0]["lon"]), (g[0]["lat"], g[0]["lon"]))
            # does the way END near the summit (dead end)?
            ends = min(dist_m(la, lo, g[0]["lat"], g[0]["lon"]), dist_m(la, lo, g[-1]["lat"], g[-1]["lon"]))
            res[cur]["ways"].append({"id": e["id"], "d": round(best[0]), "near": [round(best[1][0], 6), round(best[1][1], 6)] if best[1] else None,
                                     "end_d": round(ends), "t": {k: v for k, v in tg.items() if k in WAYKEYS}})
        elif e["type"] == "relation" and tg.get("route") in ("hiking", "foot"):
            res[cur]["rels"].append({"id": e["id"], "name": tg.get("name") or tg.get("ref"), "network": tg.get("network")})
        else:
            c = e.get("center") or e
            if "lat" not in c:
                continue
            dd = round(dist_m(la, lo, c["lat"], c["lon"]))
            if tg.get("natural") in ("peak", "volcano") and e["type"] == "node":
                res[cur]["peaks"].append({"id": e["id"], "d": dd, "lat": c["lat"], "lon": c["lon"], "name": tg.get("name"), "name:en": tg.get("name:en"),
                                          "ele": tg.get("ele"), "wikidata": tg.get("wikidata"), "alt_name": tg.get("alt_name")})
            elif tg.get("natural") == "glacier":
                res[cur]["glacier"] = True
            else:
                kind = None
                for k in ("aerialway", "railway", "tourism", "man_made", "amenity", "historic"):
                    if k in tg:
                        kind = "%s=%s" % (k, tg[k]); break
                res[cur]["pois"].append({"type": e["type"], "id": e["id"], "d": dd, "kind": kind, "name": tg.get("name"), "ele": tg.get("ele"),
                                         "lat": round(c["lat"], 6), "lon": round(c["lon"], 6), "access": tg.get("access")})
    for k, la, lo in batch:
        res.setdefault(k, {"lat": la, "lon": lo, "ways": [], "rels": [], "pois": [], "peaks": [], "glacier": False})
    return res

def run(cands, B=25, verbose=True):
    """cands: list of (key, lat, lon). Keys already present with the same point (within 30 m) are skipped."""
    todo = []
    for k, la, lo in cands:
        a = acc.get(k)
        if a and dist_m(a["lat"], a["lon"], la, lo) < 30:
            continue
        todo.append((k, la, lo))
    if verbose:
        print("access points to query:", len(todo)); sys.stdout.flush()
    for i in range(0, len(todo), B):
        batch = todo[i:i + B]
        try:
            res = run_batch(batch)
        except Exception as ex:
            print("  batch failed", i, repr(ex)[:160]); sys.stdout.flush(); continue
        acc.update(res)
        tmp = OUT + ".tmp"; json.dump(acc, open(tmp, "w"), ensure_ascii=False); os.replace(tmp, OUT)
        if verbose:
            print("  access done", i + len(batch), "/", len(todo), STATS); sys.stdout.flush()
    return acc

if __name__ == "__main__":
    cands = json.load(open(sys.argv[1]))
    run([tuple(c) for c in cands], B=int(sys.argv[2]) if len(sys.argv) > 2 else 25)
    print("ALL DONE", len(acc))
