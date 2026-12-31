"""Merge the raw Wikidata rows into one record per item. load_pool() -> {qid: record}."""
import json, re, os

def parse_point(wkt):
    m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", wkt or "")
    if not m:
        return None
    return float(m.group(2)), float(m.group(1))

def load_pool(path="wd_pool_raw.json"):
    out = json.load(open(path))
    items = {}
    for key, rs in out.items():
        if key.startswith("_"):
            continue
        parts = key.split("|")
        iso, cls = parts[0], parts[1]
        for r in rs:
            q = r["i"].rsplit("/", 1)[1]
            it = items.get(q)
            if it is None:
                it = items[q] = {"qid": q, "iso": [], "links": 0, "classes": [], "elevs": []}
            c_iso = r.get("cc") or (iso if len(iso) == 2 else ("HK" if iso == "HKBOX" else None))
            if c_iso and c_iso not in it["iso"]:
                it["iso"].append(c_iso)
            c = r["c"].rsplit("/", 1)[1] if r.get("c") else (cls if cls.startswith("Q") else None)
            if c and c not in it["classes"]:
                it["classes"].append(c)
            it["links"] = max(it["links"], int(r["links"]))
            if r.get("entitle"):
                it["en"] = r["entitle"]
            if r.get("lab"):
                it["lab"] = r["lab"]
            if r.get("co") and "lat" not in it:
                p = parse_point(r["co"])
                if p:
                    it["lat"], it["lon"] = p
            if r.get("elev"):
                try:
                    e = float(r["elev"])
                    if e not in it["elevs"]:
                        it["elevs"].append(e)
                except ValueError:
                    pass
    return items

if __name__ == "__main__":
    p = load_pool()
    print("items", len(p), "with en", sum(1 for v in p.values() if "en" in v), "with coords", sum(1 for v in p.values() if "lat" in v))


def _merge_row(items, r, iso=None, cls=None):
    q = r["i"].rsplit("/", 1)[1]
    it = items.get(q)
    if it is None:
        it = items[q] = {"qid": q, "iso": [], "links": 0, "classes": [], "elevs": []}
    c_iso = r.get("cc") or iso
    if c_iso and c_iso not in it["iso"]:
        it["iso"].append(c_iso)
    c = r["c"].rsplit("/", 1)[1] if r.get("c") else cls
    if c and c not in it["classes"]:
        it["classes"].append(c)
    if r.get("links"):
        it["links"] = max(it["links"], int(r["links"]))
    if r.get("entitle"):
        it["en"] = r["entitle"]
    if r.get("lab"):
        it["lab"] = r["lab"]
    if r.get("co") and "lat" not in it:
        p = parse_point(r["co"])
        if p:
            it["lat"], it["lon"] = p
    if r.get("elev"):
        try:
            e = float(r["elev"])
            if e not in it["elevs"]:
                it["elevs"].append(e)
        except ValueError:
            pass
    return it


def load_all():
    """pool + extra pulls + details, one record per Wikidata id. Also returns list memberships found in Wikidata itself."""
    items = load_pool()
    wd_lists = {}   # qid -> [list names]
    if os.path.exists("wd_extra.json"):
        ex = json.load(open("wd_extra.json"))
        names = ex.get("_list_names", {})
        for key, rs in ex.items():
            if key.startswith("_"):
                continue
            parts = key.split("|")
            for r in rs:
                if parts[0] == "en":
                    _merge_row(items, r, iso=parts[1], cls=parts[2])
                elif parts[0] == "hp":
                    it = _merge_row(items, r)
                    kind = {"country": "Country high point", "us_state": "US state high point", "ca_province": "Canadian province/territory high point",
                            "au_state": "Australian state/territory high point", "uk_country": "UK country high point"}[parts[1]]
                    lab = "%s: %s" % (kind, r.get("aLabel", "?"))
                    wd_lists.setdefault(it["qid"], [])
                    if lab not in wd_lists[it["qid"]]:
                        wd_lists[it["qid"]].append(lab)
                elif parts[0] == "lists":
                    it = _merge_row(items, r)
                    lab = names.get(r["l"].rsplit("/", 1)[1], r["l"])
                    wd_lists.setdefault(it["qid"], [])
                    if lab not in wd_lists[it["qid"]]:
                        wd_lists[it["qid"]].append(lab)
    if os.path.exists("details.json"):
        det = json.load(open("details.json"))
        for q, d in det.items():
            if d.get("missing"):
                continue
            it = items.get(q)
            if it is None:
                items[q] = dict(d)
            else:
                for k in ("iso", "classes", "elevs"):
                    for x in d.get(k, []):
                        if x not in it[k]:
                            it[k].append(x)
                it["links"] = max(it["links"], d.get("links", 0))
                for k in ("en", "lab", "lat", "lon"):
                    if k in d and k not in it:
                        it[k] = d[k]
    return items, wd_lists
