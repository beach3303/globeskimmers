"""Stage 3: put the pool, the lists and the page-view evidence together -> cands.json (one record per candidate)."""
import json, os, sys, collections
from pool import load_all
from common import *

def build():
    items, wd_lists = load_all()
    lists = collections.defaultdict(list)
    for q, ls in wd_lists.items():
        for l in ls:
            if l not in lists[q]:
                lists[q].append(l)
    # Wikipedia list pages
    lr = json.load(open("lists_raw.json"))
    page_counts = {}
    for key, v in lr.items():
        name = key.split("|")[0]
        if v.get("missing") or name not in PAGE_RULES:
            continue
        rule = PAGE_RULES[name]
        n = 0
        for title, q in v["items"].items():
            it = items.get(q)
            if not it or not is_mtn(it):
                continue
            try:
                ok = rule(it)
            except Exception:
                ok = False
            if ok:
                lab = PAGE_LABEL.get(name, name)
                if lab not in lists[q]:
                    lists[q].append(lab)
                n += 1
        page_counts[name] = n
    # explicit lists (by English article title)
    by_title = {}
    for q, it in items.items():
        if "en" in it:
            by_title.setdefault(it["en"], q)
    unresolved = []
    for lname, titles in EXPLICIT.items():
        for t in titles:
            q = by_title.get(t)
            if q:
                if lname not in lists[q]:
                    lists[q].append(lname)
            else:
                unresolved.append((lname, t))
    # class-based lists
    for q, it in items.items():
        for c in it["classes"]:
            if c in CLASS_LISTS and CLASS_LISTS[c] not in lists[q]:
                lists[q].append(CLASS_LISTS[c])
    return items, lists, page_counts, unresolved, by_title

if __name__ == "__main__":
    items, lists, page_counts, unresolved, by_title = build()
    print("items", len(items), "with lists", sum(1 for q in lists if lists[q]))
    print("page list member counts:", json.dumps(page_counts, ensure_ascii=False))
    print("explicit unresolved:", unresolved)
    cnt = collections.Counter()
    for q, ls in lists.items():
        for l in ls:
            cnt[l.split(":")[0]] += 1
    for k, v in cnt.most_common(80):
        print("  ", v, k)
    # clickstream
    titles = [it["en"] for it in items.values() if "en" in it]
    cs, months = load_clickstream(titles)
    print("months", months, "titles with clickstream", len(cs), "of", len(titles))
    json.dump({"months": months, "data": cs}, open("clickstream_cands.json", "w"), ensure_ascii=False)
