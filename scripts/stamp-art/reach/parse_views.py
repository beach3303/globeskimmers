#!/usr/bin/env python3
"""Every measured pair in the views notes: landmark, the two ends, the distance, the role of the spot and the sources of the two coordinates."""
import json, re, sys
src = "../../../docs/research/research_notes/How close travelers really get/views.md"
rows = []; region = None
for line in open(src, encoding='utf-8'):
    if line.startswith('#### '): region = line[5:].split('—')[0].strip()
    if not line.startswith('|') or line.startswith('|---') or line.startswith('| Landmark'): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) < 5 or '↔' not in cells[1]: continue
    a, b = [x.strip() for x in cells[1].split('↔', 1)]
    m = re.match(r'([\d.,]+)\s*(km|m)\b', cells[2])
    if not m: continue
    d = float(m.group(1).replace(',', '')) * (1000 if m.group(2) == 'km' else 1)
    links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', cells[4])
    rows.append({'region': region, 'landmark': cells[0], 'from': a, 'to': b, 'm': d, 'role': cells[3], 'links': links})
json.dump(rows, open('pairs.json', 'w'), ensure_ascii=False, indent=0)
import collections
print(len(rows), 'pairs;', len({r['landmark'] for r in rows}), 'landmarks')
print(collections.Counter(r['role'] for r in rows).most_common(12))
print(collections.Counter(len(r['links']) for r in rows))
