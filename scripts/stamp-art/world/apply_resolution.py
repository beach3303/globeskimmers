#!/usr/bin/env python3
"""Fold the database-row resolution (resolution2.json, from resolve_rows2.py) into the tracker rows:
world-rows2.json → world-rows3.json. Sources become 'In the app today', 'In the app once the SQL runs'
or 'Needs a hand pin'; a place the database already holds under another name takes that name (the
file name follows it) and keeps the list name as 'listed as'."""
import json, os, re, unicodedata
from collections import defaultdict
S = os.path.dirname(os.path.abspath(__file__))
def slug(s):
    s = "".join(ch for ch in unicodedata.normalize("NFKD", str(s or "")) if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s).lower().replace("'", "").replace("’", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", s))
rows = json.load(open(f"{S}/world-rows2.json")); res = json.load(open(f"{S}/resolution2.json"))
index = defaultdict(list)
for x in res: index[(x["cc"], x["name"], x["where"])].append(x)
counts = defaultdict(int)
for r in rows:
    if r["source"] != "Needs a database row": continue
    lst = index.get((r["cc"], r["name"], r["where"])); x = lst.pop(0) if lst else None
    if not x: r["source"] = "Needs a hand pin"; counts["unresolved (not in the resolution file)"] += 1; continue
    o = x["outcome"]
    src = "In the app today" if o == "In the app today" else "In the app once the SQL runs" if (o.startswith("Row prepared") or o.startswith("Handled")) else "Needs a hand pin"
    r["source"] = src; r["dbId"] = x.get("dbId") or r.get("dbId") or ""; r["method"] = x.get("method") or ""
    if x.get("dbName") and slug(x["dbName"]) != slug(r["name"]): r["listed_as"] = r["name"]; r["name"] = x["dbName"]
    if x.get("file") and not r.get("art"): r["file"] = x["file"]
    counts[src] += 1
json.dump(rows, open(f"{S}/world-rows3.json", "w"), ensure_ascii=False)
print("world-rows3.json:", dict(counts))
