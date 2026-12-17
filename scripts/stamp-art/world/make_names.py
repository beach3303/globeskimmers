#!/usr/bin/env python3
"""stamp-names.json: every file slug the tracker knows → place, country, tier, drawn?  Used by
scripts/stamp-art/intake.py to match an inbox file name to a place. Re-run after build_world2.py."""
import json, os
S = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(f"{S}/world-rows3.json" if os.path.exists(f"{S}/world-rows3.json") else f"{S}/world-rows2.json")); inv = json.load(open(f"{S}/uploaded-inventory.json"))
names = {}
def put(sl, rec):
    if sl and sl != ".png": names.setdefault(sl, rec)
for r in rows:
    sl = r["file"][:-4] if r["file"].endswith(".png") else r["file"]
    tier = r["tier"].replace(" favorite", "").replace("-famous", "")
    put(sl, {"name": r["name"], "country": r["country"], "cc": r["cc"], "tier": tier, "drawn": bool(r.get("art")), "source": r.get("source", "")})
    if r.get("art"): put(r["art"], {"name": r["name"], "country": r["country"], "cc": r["cc"], "tier": tier, "drawn": True})
for r in inv:
    put((r.get("file") or "")[:-4], {"name": r["name"], "country": r["country"], "cc": r["cc"], "tier": "icon set" if r["set"].startswith("1,000") else r["set"], "drawn": True})
json.dump(names, open(f"{S}/stamp-names.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("stamp-names.json:", len(names), "slugs;", sum(v["drawn"] for v in names.values()), "with art")
