#!/usr/bin/env python3
"""After the founder runs a stampable-spots file: read every INSERT in it and check the live table row by row (read-only).
  python3 scripts/stamp-art/pin-audit/verify_spots.py scripts/stamp-art/d1-stamp-spots-views-2026-12-30.sql
A row is applied when the table holds the same place, number, kind, name, point and reach; for an outline, the same ring too."""
import json, re, subprocess, sys
want = []
for line in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r"INSERT OR REPLACE INTO stamp_spots \(place_id, n, kind, name, lat, lng, reach_m, cover_m, ring, src\) VALUES \('((?:[^']|'')*)', (\d+), '(\w+)', (NULL|'(?:[^']|'')*'), (-?[\d.]+), (-?[\d.]+), (\d+), (\d+), (NULL|'(?:[^']|'')*'), ", line)
    if m:
        un = lambda v: None if v == 'NULL' else v[1:-1].replace("''", "'")
        want.append({'place_id': m.group(1).replace("''", "'"), 'n': int(m.group(2)), 'kind': m.group(3), 'name': un(m.group(4)), 'lat': float(m.group(5)), 'lng': float(m.group(6)), 'reach_m': int(m.group(7)), 'cover_m': int(m.group(8)), 'ring': un(m.group(9))})
ids = sorted({w['place_id'] for w in want}); have = {}
for i in range(0, len(ids), 40):
    q = "SELECT place_id, n, kind, name, lat, lng, reach_m, cover_m, ring FROM stamp_spots WHERE place_id IN (" + ",".join("'" + x.replace("'", "''") + "'" for x in ids[i:i + 40]) + ")"
    r = subprocess.run(['npx', 'wrangler', 'd1', 'execute', 'globeskimmers-attractions', '--remote', '--json', '--command', q], capture_output=True, text=True)
    try: res = json.loads(r.stdout)[0]['results']
    except Exception: sys.exit('could not read the table (is it created yet?): ' + (r.stdout[:200] or r.stderr[:200]))
    for row in res: have[(row['place_id'], row['n'])] = row
ok = bad = 0
for w in want:
    h = have.get((w['place_id'], w['n']))
    same = h and h['kind'] == w['kind'] and h['name'] == w['name'] and abs(h['lat'] - w['lat']) < 1e-6 and abs(h['lng'] - w['lng']) < 1e-6 and h['reach_m'] == w['reach_m'] and h['cover_m'] == w['cover_m'] and (h['ring'] or None) == w['ring']
    if same: ok += 1
    else: bad += 1; print('NOT APPLIED', w['place_id'], w['n'], w['name'])
print(f'{len(want)} spots in the file: {ok} applied, {bad} not applied')
