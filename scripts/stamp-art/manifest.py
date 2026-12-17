#!/usr/bin/env python3
"""The protected list of each stamp series (founder, 2026-12-16: "can we protect the list of places we have").

    python3 scripts/stamp-art/manifest.py build philippines     # rewrite scripts/stamp-art/philippines/manifest.json
    python3 scripts/stamp-art/manifest.py build china
    python3 scripts/stamp-art/manifest.py verify philippines    # exit 1 on drift
    python3 scripts/stamp-art/manifest.py verify china --live 12   # also compare 12 random files with the server's etag

A manifest row: n (series number), slug (file name, never changes), name, where, row (attractions id the art belongs to),
art_md5 (the squared file that was uploaded — the server's etag equals it), revision (newest REDRAWN / series date in
src/lib/stampArt.js), drawn. verify fails when: a slug is missing from the index or the originals folder; a slug's art
bytes changed without a newer REDRAWN date; two slugs carry identical bytes; two slugs claim one database row; a number
is used twice; or (--live) the server serves different bytes than the manifest. Numbers and slugs are never reassigned.
"""
import hashlib, json, os, random, re, subprocess, sys, urllib.request
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
READY = REPO / "Claude outputs" / "stamp-ready"
ORIG = {"philippines": Path.home() / "Desktop/Stamp inbox/philippines", "china": Path.home() / "Downloads"}  # china: china_vintage_*/
SERVE = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"

def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def revisions():
    js = (REPO / "src/lib/stampArt.js").read_text()
    rev = {}
    for m in re.finditer(r'"(\d{4}-\d{2}-\d{2})":\s*\[(.*?)\]', js, re.S):
        for s in re.findall(r'"([a-z0-9-]+)"', m.group(2)): rev[s] = max(rev.get(s, ""), m.group(1))
    series = dict(re.findall(r'(CN|PH): "(\d{4}-\d{2}-\d{2})"', js))
    return rev, series

def originals(cc):
    if cc == "philippines": return {p.stem: p for p in ORIG[cc].glob("*.png")}
    out = {}
    for d in sorted(ORIG[cc].glob("china_vintage_*")):
        for p in d.glob("*.png"): out[p.stem] = p
    return out

def rows(cc):
    rev, series = revisions(); orig = originals(cc); out = []
    if cc == "philippines":
        num = json.load(open(REPO / "scripts/stamp-art/philippines/numbering-2026-11-13.json"))
        idx = json.load(open(REPO / "scripts/stamp-art/philippines/ph-art-index.json"))
        for s, e in sorted(idx.items(), key=lambda kv: (num.get(kv[0], {}).get("n") or 999, kv[0])):
            f = READY / f"{s}.png"
            out.append({"n": num.get(s, {}).get("n"), "slug": s, "name": e.get("name"), "where": num.get(s, {}).get("where"), "row": e.get("id"),
                        "art_md5": md5(f) if f.exists() else None, "revision": max(rev.get(s, ""), series.get("PH", "")) or None, "drawn": s in orig})
    else:
        lst = json.load(open(REPO / "scripts/stamp-art/china/list-2026-11-14.json"))
        idx = json.load(open(REPO / "scripts/stamp-art/china/cn-art-index.json"))
        for r in sorted(lst, key=lambda r: r.get("n") or 0):
            s = (r.get("file") or "")[:-4]; art = r.get("art") or ""; shares = art[7:-4] if art.startswith("shares ") else None
            f = READY / f"{s}.png"; drawn = s in orig or (bool(art) and not shares)
            out.append({"n": r.get("n"), "slug": s, "name": r.get("name"), "where": r.get("where"), "row": (idx.get(s) or {}).get("id") or r.get("dbId") or None,
                        "art_md5": md5(f) if f.exists() else None, "revision": (max(rev.get(s, ""), series.get("CN", "")) or None) if s in orig else (rev.get(s) or None),
                        "drawn": drawn, "world_set": bool(art) and s not in orig and not shares, "shares": shares})
    return out

def build(cc, frozen):
    p = REPO / "scripts/stamp-art" / cc / "manifest.json"
    doc = {"series": cc.title(), "frozen": frozen, "rule": "Numbers and slugs never change. A redraw keeps the slug and adds a dated REDRAWN entry in src/lib/stampArt.js; "
           "rebuild this file after every upload (python3 scripts/stamp-art/manifest.py build <series>). art_md5 = the uploaded file; the server's etag equals it. "
           "world_set = drawn in the 1,000-icon series; shares = the same art as another file on purpose.", "places": rows(cc)}
    json.dump(doc, open(p, "w"), ensure_ascii=False, indent=1)
    print(f"{cc}: {len(doc['places'])} places, {sum(1 for r in doc['places'] if r['drawn'])} drawn → {p}")

def live_etag(slug):
    req = urllib.request.Request(SERVE + slug + ".png", headers={"User-Agent": UA, "Range": "bytes=0-0"})
    with urllib.request.urlopen(req, timeout=120) as r: return r.headers.get("etag", "").strip('"')

def verify(cc, live=0):
    p = REPO / "scripts/stamp-art" / cc / "manifest.json"; doc = json.load(open(p)); frozen = doc["frozen"]
    cur = {r["slug"]: r for r in rows(cc)}; bad = []
    seen_n, seen_md5, seen_row = {}, {}, {}
    for m in doc["places"]:
        s = m["slug"]; c = cur.get(s)
        if m.get("shares"): continue
        if not c: bad.append(f"{s}: gone from the index/list"); continue
        if m["drawn"] and not c["drawn"]: bad.append(f"{s}: original art file missing")
        if m["art_md5"] and c["art_md5"] and m["art_md5"] != c["art_md5"] and not ((c["revision"] or "") > frozen): bad.append(f"{s}: art bytes changed with no REDRAWN date after {frozen}")
        if m["row"] != c["row"]: bad.append(f"{s}: row changed {m['row']} → {c['row']}")
        if m["n"] is not None:
            if m["n"] in seen_n: bad.append(f"number {m['n']} used twice: {seen_n[m['n']]} and {s}")
            seen_n[m["n"]] = s
        if m["art_md5"]:
            if m["art_md5"] in seen_md5: bad.append(f"identical art bytes: {seen_md5[m['art_md5']]} and {s}")
            seen_md5[m["art_md5"]] = s
        if m["row"]:
            if m["row"] in seen_row and not m.get("world_set"): bad.append(f"one row for two files: {seen_row[m['row']]} and {s} ({m['row']})")
            seen_row[m["row"]] = s
    for s in cur:
        if s not in {m["slug"] for m in doc["places"]}: bad.append(f"{s}: NEW slug not in the frozen manifest (rebuild after review)")
    # Every drawn stamp is on the globe (founder 2026-12-16): by its own slug, or by its row when the series file is the
    # same place as a world-set dot (mount-pinatubo-crater-lake → mount-pinatubo, zhangjiajie-national-forest-park → zhangjiajie).
    gp = REPO / "site/explore/data/places.json"
    if gp.exists():
        globe = json.load(open(gp)); slugs = {g["s"] for g in globe}; rows_on = {g.get("id") for g in globe}
        for m in doc["places"]:
            if m["drawn"] and not m.get("shares") and m["slug"] not in slugs and m["row"] not in rows_on:
                bad.append(f"{m['slug']}: drawn but not on the globe (python3 scripts/explore/build-places.py)")
    else: bad.append("site/explore/data/places.json missing — run python3 scripts/explore/build-places.py")
    if live:
        pick = random.sample([m for m in doc["places"] if m["art_md5"]], min(live, len(doc["places"])))
        for m in pick:
            try: e = live_etag(m["slug"])
            except Exception as ex: bad.append(f"{m['slug']}: server unreachable ({ex})"); continue
            if e != m["art_md5"]: bad.append(f"{m['slug']}: server serves {e[:8]}…, manifest says {m['art_md5'][:8]}…")
        print(f"live check: {len(pick)} files")
    print(f"{cc}: {len(doc['places'])} places checked · {len(bad)} problems")
    for b in bad: print("  -", b)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    cmd, cc = sys.argv[1], sys.argv[2]
    live = int(sys.argv[sys.argv.index("--live") + 1]) if "--live" in sys.argv else 0
    frozen = sys.argv[sys.argv.index("--frozen") + 1] if "--frozen" in sys.argv else "2026-12-16"
    build(cc, frozen) if cmd == "build" else verify(cc, live)
