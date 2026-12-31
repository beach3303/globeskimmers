import json, collections
out = json.load(open("summits.json"))
C = collections.Counter
print("TOTAL", len(out))
print("reach", dict(C(o["reach"] for o in out)))
print("status", dict(C(o["status"] for o in out)))
print("continent", dict(C(o["continent"] for o in out)))
print("countries", C(o["country_code"] for o in out).most_common(45))
print("coord", dict(C(o["coordinate_source"] for o in out)), "point_check", dict(C((o.get("point_check") or "unchecked").split(":")[0] for o in out)))
print("conf", dict(C(o["reach_confidence"] for o in out)), "level", dict(C(o["evidence_level"] for o in out)))
print("pv basis", dict(C((o["pageviews_basis"] or "none").split(" (")[0] for o in out)), "osm_checked", sum(1 for o in out if o["osm_checked"]))
print()
print("TOP 40")
for o in out[:40]:
    print("%d. %s (%s, %s m) - %s; %s; %s views" % (o["popularity_rank"], o["name"], o["country"], o["elevation_m"], o["reach"], o["status"], format(o["pageviews_12mo"], ",")))
print()
print("PHILIPPINES")
ph = sorted([o for o in out if o["country_code"] == "PH"], key=lambda o: (-(o["pageviews_12mo"] or 0), o["name"]))
for o in ph:
    star = "*" if "Named by the requester" in o["lists"] else ""
    cur = "" if any("curator's list" in l for l in o["lists"]) else " [from the pool, not the hand list]"
    print("%s%s | %s m | %s | %s | %s | pv %s | %s%s" % (o["name"], star, o["elevation_m"], o["reach"], o["status"], (o["region"] or "")[:40], o["pageviews_12mo"], (o.get("point_check") or "")[:9], cur))
print(len(ph))
