#!/usr/bin/env python3
"""After the founder runs a pins file: read every statement in it and check the live database row by row (read-only).
  python3 scripts/stamp-art/pin-audit/verify_sql.py scripts/stamp-art/d1-pins-2026-12-28.sql
Understands the two shapes these files use: UPDATE attractions SET a = v, … WHERE id = '…' [AND …]  and  INSERT OR IGNORE … VALUES ('id', …).
A guarded update (… AND footprint_radius_m IS NULL, … AND founder_scope = 'regional') passes when the column holds the new value
or the guard no longer matches because someone set it before; those are listed as 'guarded' so they can be read."""
import json, re, subprocess, sys
sql = open(sys.argv[1], encoding='utf-8').read()
checks = []
for line in sql.splitlines():
    if line.startswith('UPDATE attractions SET '):
        m = re.match(r"UPDATE attractions SET (.*?) WHERE id = '((?:[^']|'')*)'(.*?);", line)
        sets = {}
        for a in re.finditer(r"(\w+) = ('(?:[^']|'')*'|NULL|-?[\d.]+)", m.group(1)):
            v = a.group(2); sets[a.group(1)] = None if v == 'NULL' else (v[1:-1].replace("''", "'") if v.startswith("'") else float(v))
        checks.append(('update', m.group(2).replace("''", "'"), sets, m.group(3).strip()))
    elif line.startswith('INSERT OR IGNORE INTO attractions'):
        m = re.search(r"VALUES \('((?:[^']|'')*)','((?:[^']|'')*)','[^']*',(-?[\d.]+),(-?[\d.]+)", line)
        checks.append(('insert', m.group(1), {'name': m.group(2).replace("''", "'"), 'lat': float(m.group(3)), 'lng': float(m.group(4))}, ''))
ids = sorted({c[1] for c in checks}); rows = {}
for i in range(0, len(ids), 60):
    q = "SELECT id,name,lat,lng,founder_scope,scope,class_ban,qid,footprint_radius_m FROM attractions WHERE id IN (" + ",".join("'" + x.replace("'", "''") + "'" for x in ids[i:i + 60]) + ")"
    r = subprocess.run(['npx', 'wrangler', 'd1', 'execute', 'globeskimmers-attractions', '--remote', '--json', '--command', q], capture_output=True, text=True)
    for row in json.loads(r.stdout)[0]['results']: rows[row['id']] = row
ok = bad = guarded = 0
for kind, rid, want, cond in checks:
    row = rows.get(rid)
    if not row: bad += 1; print('MISSING ROW', kind, rid); continue
    diff = {k: (row.get(k), v) for k, v in want.items() if (abs((row.get(k) or 0) - v) > 1e-6 if isinstance(v, float) else row.get(k) != v)}
    if not diff: ok += 1
    elif cond and kind == 'update' and ('IS NULL' in cond or 'founder_scope =' in cond or "class_ban = 'duplicate'" in cond or 'class_ban IS NULL' in cond or 'qid =' in cond):
        guarded += 1; print('guarded, not applied (read it):', rid, diff, '|', cond)
    else: bad += 1; print('NOT APPLIED', kind, rid, diff)
print(f'{len(checks)} statements: {ok} applied, {guarded} guarded and left as they were, {bad} not applied')
