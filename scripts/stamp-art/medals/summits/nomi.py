"""Nominatim name look-ups (allowed in the second pass): at most one request a second, one job at a time, answers cached."""
import json, urllib.parse
from polite import fetch, GAP
GAP["nominatim.openstreetmap.org"] = 1.15

def search(q, cc=None, hint=None, d=0.25, limit=12):
    p = {"q": q, "format": "jsonv2", "limit": str(limit), "extratags": "1", "namedetails": "1", "accept-language": "en"}
    if cc:
        p["countrycodes"] = cc.lower()
    if hint:
        la, lo = hint
        p["viewbox"] = "%.4f,%.4f,%.4f,%.4f" % (lo - d, la + d, lo + d, la - d)
        p["bounded"] = "1"
    t = fetch("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(p), tries=4, timeout=60)
    try:
        return json.loads(t) if t else []
    except Exception:
        return []
