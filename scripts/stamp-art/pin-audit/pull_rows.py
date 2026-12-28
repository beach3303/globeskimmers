#!/usr/bin/env python3
"""Step 1 of the pin audit: every row the worker could offer as a stamp, read-only, from the live attractions database.
  python3 scripts/stamp-art/pin-audit/pull_rows.py <out.json>
Rows with tier 'secret' or a world/national/regional scope, retired ones included (class_ban tells them apart)."""
import json, subprocess, sys
out = sys.argv[1]; rows = []; off = 0; N = 4000
WHERE = "(tier='secret' OR scope IN ('world','national','regional') OR founder_scope IN ('world','national','regional'))"
while True:
    q = f"SELECT id,name,city,country,lat,lng,source,tier,scope,founder_scope,class_ban,qid,footprint_radius_m AS fp,category FROM attractions WHERE {WHERE} ORDER BY id LIMIT {N} OFFSET {off}"
    r = subprocess.run(['npx', 'wrangler', 'd1', 'execute', 'globeskimmers-attractions', '--remote', '--json', '--command', q], capture_output=True, text=True)
    try: res = json.loads(r.stdout)[0]['results']
    except Exception: sys.exit(f"D1 read failed at offset {off}: {r.stdout[:300]} {r.stderr[:300]}")
    rows += res; print(off, len(res), flush=True)
    if len(res) < N: break
    off += N
json.dump(rows, open(out, 'w'), ensure_ascii=False); print('total', len(rows))
