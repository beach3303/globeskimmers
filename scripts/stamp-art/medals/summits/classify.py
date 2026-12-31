"""Rules that turn the evidence into 'how the top is reached', the summit point, the height and the status hint."""
import re, json
from common import norm, dist_km

SAC = {"hiking": 1, "mountain_hiking": 2, "demanding_mountain_hiking": 3, "alpine_hiking": 4, "demanding_alpine_hiking": 5, "difficult_alpine_hiking": 6}
FOOT = ("path", "footway", "steps", "pedestrian", "bridleway", "cycleway", "via_ferrata", "track")
ROAD = ("motorway", "trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "living_street", "road", "motorway_link", "trunk_link", "primary_link", "secondary_link", "tertiary_link")
NOACC = ("private", "no", "military", "forestry", "agricultural", "delivery", "permit", "customers")
LIFT = ("station", "cable_car", "gondola", "chair_lift", "mixed_lift")

def num(s):
    if s is None:
        return None
    m = re.search(r"-?\d[\d,]*\.?\d*", str(s))
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except ValueError:
        return None

def clean_ib(v):
    if not v:
        return None
    v = v.strip()
    if v.startswith("|") or v.startswith("}}") or v.startswith("<!--"):
        return None
    return v

def ib_elev(sig):
    ib = (sig or {}).get("ib") or {}
    v = clean_ib(ib.get("elevation_m"))
    if v and num(v):
        return num(v)
    v = clean_ib(ib.get("elevation_ft"))
    if v and num(v):
        return round(num(v) * 0.3048, 1)
    v = clean_ib(ib.get("elevation"))
    if v:
        m = re.search(r"\{\{\s*(?:convert|cvt)\s*\|\s*([\d,\.]+)\s*\|\s*(m|ft)\b", v, re.I)
        if m:
            x = num(m.group(1))
            return round(x * 0.3048, 1) if m.group(2).lower() == "ft" else x
        m = re.search(r"([\d,\.]+)\s*(m|metres|meters)\b", v)
        if m:
            return num(m.group(1))
    return None

def snap(qid, names, wd_elevs, a):
    """Pick the OpenStreetMap peak node for this candidate from the nodes within 1.2 km of the queried point."""
    if not a:
        return None
    peaks = sorted(a.get("peaks", []), key=lambda p: p["d"])
    if not peaks:
        return None
    for p in peaks:
        if qid and p.get("wikidata") == qid:
            return dict(p, how="wikidata tag")
    nn = {norm(n) for n in names if n}
    nn.discard("")
    for p in peaks:
        pn = set()
        for k in ("name", "name:en", "alt_name"):
            if p.get(k):
                for part in re.split(r"[;/]", p[k]):
                    pn.add(norm(part))
        pn.discard("")
        if pn & nn:
            return dict(p, how="same name")
    if wd_elevs:
        m = [p for p in peaks if num(p.get("ele")) is not None and any(abs(num(p["ele"]) - e) <= 12 for e in wd_elevs) and p["d"] <= 800]
        if len(m) == 1:
            return dict(m[0], how="same height within 800 m")
    if peaks[0]["d"] <= 120:
        return dict(peaks[0], how="nearest node within 120 m")
    return None

def osm_reach(a, elev, loose=False):
    """Returns (reach or None, evidence dict)."""
    ev = {}
    if not a:
        return None, ev
    ways = a.get("ways", [])
    foot = [w for w in ways if w["t"].get("highway") in FOOT]
    road = [w for w in ways if w["t"].get("highway") in ROAD and w["t"].get("access") not in NOACC and w["t"].get("motor_vehicle") not in NOACC and w["t"].get("vehicle") not in NOACC]
    serv = [w for w in ways if w["t"].get("highway") == "service" and w["t"].get("access") not in NOACC and w["t"].get("motor_vehicle") not in NOACC]
    pois = a.get("pois", [])
    lifts = [p for p in pois if p.get("kind") and p["kind"].startswith("aerialway=") and p["kind"].split("=")[1] in LIFT and p["d"] <= 300 and p.get("access") not in NOACC]
    # a station counts only when it is really at the top (150 m); city lines under small hills are 150-300 m away
    rail = [p for p in pois if (p.get("kind") in ("railway=station", "railway=halt") and p["d"] <= 150) or (p.get("kind") == "railway=funicular" and p["d"] <= 300)]
    parking = [p for p in pois if p.get("kind") == "amenity=parking" and p.get("access") not in NOACC]
    d_foot = min([w["d"] for w in foot], default=None)
    d_road = min([w["d"] for w in road], default=None)
    d_serv = min([w["d"] for w in serv], default=None)
    ev["nearest_path_m"] = d_foot
    ev["nearest_road_m"] = d_road if d_road is not None else None
    ev["hiking_routes"] = len(a.get("rels", []))
    ev["route_names"] = [r["name"] for r in a.get("rels", []) if r.get("name")][:3]
    ev["lift_m"] = min([p["d"] for p in lifts], default=None)
    ev["rail_m"] = min([p["d"] for p in rail], default=None)
    tags = sorted({p["kind"] for p in pois if p.get("kind") and p["d"] <= 150 and p["kind"].split("=")[0] in ("tourism", "man_made", "amenity", "historic")})
    ev["summit_features"] = tags[:8]
    ev["glacier"] = bool(a.get("glacier"))
    if rail or lifts:
        ev["ride_by"] = "railway station %d m from the top" % ev["rail_m"] if rail else "lift station %d m from the top" % ev["lift_m"]
        return "ride", ev
    if d_road is not None and d_road <= 120:
        ev["ride_by"] = "public road %d m from the top" % d_road
        return "ride", ev
    if d_serv is not None and d_serv <= 100 and parking:
        ev["ride_by"] = "service road %d m from the top with a car park" % d_serv
        return "ride", ev
    near = [w for w in foot if w["d"] <= 100]
    if d_foot is not None and d_foot <= 80:
        ranks = [SAC[w["t"]["sac_scale"]] for w in near if w["t"].get("sac_scale") in SAC]
        vf = any(w["t"].get("highway") == "via_ferrata" or w["t"].get("via_ferrata_scale") for w in near)
        aided = any(w["t"].get(k) == "yes" for w in near for k in ("ladder", "rungs", "safety_rope", "assisted_trail"))
        easiest = min(ranks) if ranks else None
        ev["sac_scale_easiest"] = easiest
        ev["via_ferrata"] = vf
        if easiest is None:
            if vf:
                return "scramble", ev
            return "walk-up", ev
        if easiest <= 3:
            return "walk-up", ev
        if easiest == 6 and (ev["glacier"] or (elev or 0) >= 3800):
            return "technical", ev
        return "scramble", ev
    if ev["glacier"]:
        return "technical", ev
    if loose and d_foot is not None and d_foot <= 250 and (a.get("rels") or any(w["t"].get("sac_scale") for w in foot)):
        ranks = [SAC[w["t"]["sac_scale"]] for w in foot if w["t"].get("sac_scale") in SAC]
        easiest = min(ranks) if ranks else None
        ev["sac_scale_easiest"] = easiest
        ev["loose_match"] = True
        if easiest is None or easiest <= 3:
            return "walk-up", ev
        return "scramble", ev
    return None, ev

R_RIDE = re.compile(r"\bdrive\b|\broad\b|\bcar\b|cable|gondola|tram|funicular|railway|\blift\b|chairlift|\bbus\b|highway|vehicle|paved|ropeway|elevator", re.I)
R_TECH = re.compile(r"glacier|snow/ice|ice climb|rock climb|basic snow|technical|mountaineering|\b(PD|AD|TD|ED)[+-]?\b|class 5|YDS 5|5\.\d|alpine climb|snow climb|ice ax|crampon|roped|expedition|grade (II|III|IV|V)\b|UIAA", re.I)
R_SCR = re.compile(r"scrambl|class [34]|YDS [34]|exposed|via ferrata|chains|ladder|klettersteig|grade [123]\b", re.I)
R_TREK = re.compile(r"\btrek|multi-day|\bdays?\b|expedition", re.I)
R_WALK = re.compile(r"hik|trail|walk|path|track|tramp|class [12]\b|YDS [12]\b|steps|stairs|stroll|route|footpath", re.I)

def text_reach(sig):
    """From the article: the infobox 'easiest route' first, key words second. Returns (reach or None, basis)."""
    if not sig or sig.get("missing") or sig.get("failed"):
        return None, None
    ib = sig.get("ib") or {}
    r = clean_ib(ib.get("easiest_route")) or clean_ib(ib.get("normal_route"))
    if r:
        if R_TECH.search(r):
            return "technical", "article infobox: easiest route '%s'" % r[:80]
        if R_SCR.search(r):
            return "scramble", "article infobox: easiest route '%s'" % r[:80]
        if R_RIDE.search(r) and not re.search(r"hik|trail|walk|scrambl", r, re.I):
            return "ride", "article infobox: easiest route '%s'" % r[:80]
        if R_TREK.search(r) and not re.search(r"day hike", r, re.I):
            return "trek", "article infobox: easiest route '%s'" % r[:80]
        if R_WALK.search(r):
            return "walk-up", "article infobox: easiest route '%s'" % r[:80]
    h, t, s = sig.get("hike", 0), sig.get("technical", 0), sig.get("scramble", 0)
    if t >= 3 and t > 2 * h:
        return "technical", "article key words (climbing %d, hiking %d)" % (t, h)
    if h >= 2 and t <= max(1, h // 3):
        if s >= 3 and s >= h:
            return "scramble", "article key words (scramble %d, hiking %d)" % (s, h)
        return "walk-up", "article key words (hiking %d, climbing %d)" % (h, t)
    return None, None


def de_reach(d):
    """German Wikipedia: the infobox 'Normalweg' line first, key words second."""
    if not d:
        return None, None
    r = d.get("NORMALWEG")
    if r:
        rl = r.lower()
        b = "German Wikipedia infobox: Normalweg '%s'" % r[:70]
        if re.search(r"hochtour|gletscher|eistour|firn|kletter(tour|route)|kletterei.{0,12}(iii|iv|v)|uiaa (iii|iv|v|vi)", rl):
            return "technical", b
        if re.search(r"klettersteig|kraxel|leichte kletterei|kletterei|ausgesetzt|versichert|schrofen|uiaa i", rl):
            return "scramble", b
        if re.search(r"seilbahn|gondel|sessel|zahnrad|standseil|straße|strasse|fahrweg|autostra|bergbahn|lift", rl) and not re.search(r"wander|steig", rl):
            return "ride", b
        if re.search(r"wander|weg\b|pfad|steig|spazier|trail|path|track|road", rl):
            return "walk-up", b
    h, t, sc = d.get("kw_hike", 0), d.get("kw_technical", 0), d.get("kw_scramble", 0)
    if t >= 3 and t > 2 * h:
        return "technical", "German Wikipedia key words (climbing %d, walking %d)" % (t, h)
    if h >= 2 and t <= max(1, h // 3):
        if sc >= 3 and sc >= h:
            return "scramble", "German Wikipedia key words (secured/exposed %d, walking %d)" % (sc, h)
        return "walk-up", "German Wikipedia key words (walking %d, climbing %d)" % (h, t)
    return None, None
