#!/usr/bin/env python3
"""The file that brings small places back from a park's 6 km reach to their own size (founder 2026-12-30: "yes").
   python3 make_too_wide.py <out.sql> <record.json>"""
import json, re, subprocess, sys
out_sql, out_rec = sys.argv[1:3]
D = json.load(open('decisions.json'))
byname = {}
for o in D: byname.setdefault(o['name'], []).append(o)
# By hand: the map lookup found nothing usable, but the name says what it is, and it gets what that kind gets everywhere
# else in the app (a zoo, a museum, a fort, a garden, a single tree: 600 m; a waterfall: 1,800 m).
HAND = {600: ['Natura Artis Magistra Zoo', 'Miguasha Natural History Museum', 'Belvoir Fortress', 'Cliff Palace', 'Sea Lion Caves', 'David Fleay Wildlife Park', 'Drach Caves', 'Bijambare Caves', 'Bantay Abot Caves',
              'Roman Ruins of Milreu', 'National Gardens', 'Southern Ridges Canopy Walk', 'Hagerman Fossil Beds Visitor Center', 'Moonlit Sanctuary Wildlife Conservation Park', 'Iwatayama Monkey Park',
              'Pinnawala Elephant Orphanage', 'Bornean Sun Bear Conservation Centre', 'Tane Mahuta', 'Curtain Fig Tree', 'Rupea Citadel', 'Monastery of Euthymius', 'Kopparhatten'],
        750: ['Springs Preserve'],
        1800: ['Fortuna Waterfall', 'Kurşunlu Waterfall', 'Golitha Falls', 'Hinulugang Taktak National Park']}
WHAT = {'Natura Artis Magistra Zoo': 'a city zoo', 'Miguasha Natural History Museum': 'a museum', 'Belvoir Fortress': 'a fortress', 'Cliff Palace': 'one cliff dwelling in Mesa Verde', 'Sea Lion Caves': 'a sea cave attraction',
        'David Fleay Wildlife Park': 'a wildlife park', 'Drach Caves': 'a show cave', 'Bijambare Caves': 'a show cave', 'Bantay Abot Caves': 'a sea cave', 'Roman Ruins of Milreu': 'one ruin', 'National Gardens': 'a city garden beside Syntagma',
        'Southern Ridges Canopy Walk': 'a footbridge walk', 'Hagerman Fossil Beds Visitor Center': 'a visitor centre', 'Moonlit Sanctuary Wildlife Conservation Park': 'a wildlife park', 'Iwatayama Monkey Park': 'a hilltop monkey park',
        'Pinnawala Elephant Orphanage': 'an elephant orphanage', 'Bornean Sun Bear Conservation Centre': 'a rescue centre', 'Tane Mahuta': 'a single kauri tree', 'Curtain Fig Tree': 'a single fig tree', 'Rupea Citadel': 'a citadel',
        'Monastery of Euthymius': 'a monastery ruin', 'Kopparhatten': 'a viewpoint', 'Springs Preserve': 'a 73-hectare garden and museum', 'Fortuna Waterfall': 'a waterfall', 'Kurşunlu Waterfall': 'a waterfall', 'Golitha Falls': 'a waterfall',
        'Hinulugang Taktak National Park': 'a small park round one waterfall in Antipolo'}
plan = []
for o in D:
    if o['do'] == 'shrink': plan.append({'id': o['id'], 'name': o['name'], 'city': o['city'], 'country': o['country'], 'was': 6000, 'new': o['new'], 'why': o['why']})
for new, names in HAND.items():
    for n in names:
        hits = byname.get(n) or []
        assert len(hits) == 1, (n, len(hits))
        o = hits[0]; assert o['do'] == 'leave', n
        plan.append({'id': o['id'], 'name': o['name'], 'city': o['city'], 'country': o['country'], 'was': 6000, 'new': new, 'why': 'by its name: ' + WHAT[n] + ' (the map lookup gave no size)'})
# Two more outside that group, found the same day
plan.append({'id': 'icon:mt-fuji-subaru-5th-station', 'name': 'Mt Fuji Subaru 5th Station', 'city': 'Fujikawaguchiko', 'country': 'Japan', 'was': 20000, 'new': 1000, 'why': "a bus station on the mountain that carried Mount Fuji's own 20 km: it was offered at Chureito Pagoda, 13 km away. Mount Fuji keeps its 20 km"})
plan.append({'id': 'wikidata:Q10954584', 'name': 'Farm Tomita', 'city': 'Furano', 'country': 'Japan', 'was': 8000, 'new': 600, 'why': 'a lavender farm that carried 8 km'})
# the live values, read now: a line is written only for a row that still holds the old reach and is stampable
ids = [p['id'] for p in plan]; live = {}
for i in range(0, len(ids), 50):
    q = "SELECT id,name,footprint_radius_m fp,class_ban,coalesce(founder_scope,scope) sc FROM attractions WHERE id IN (" + ",".join("'" + x.replace("'", "''") + "'" for x in ids[i:i + 50]) + ")"
    r = subprocess.run(['npx', 'wrangler', 'd1', 'execute', 'globeskimmers-attractions', '--remote', '--json', '--command', q], capture_output=True, text=True, cwd='/Users/lobster/Developer/globeskimmers')
    for row in json.loads(r.stdout)[0]['results']: live[row['id']] = row
keep = []
for p in plan:
    x = live.get(p['id'])
    if not x or x['fp'] != p['was']: print('SKIPPED (the live row no longer holds', p['was'], '):', p['name'], x and x['fp']); continue
    keep.append(p)
keep.sort(key=lambda p: (p['new'], p['name']))
q = lambda s: "'" + str(s).replace("'", "''") + "'"
L = ['-- Small places come back from a park\'s reach to their own size (founder, 2026-12-30: "yes" to "shall I prepare a file to bring',
     '-- them back to their own size?"). 263 rows from the Wikivoyage seeding carry a blanket 6 km because their category says national',
     '-- park or nature reserve. Each was looked up on OpenStreetMap that day. A place comes back only when the map draws the thing',
     '-- itself at our point and it is under 1 km from centre to corner (its own size plus 15% and 300 m, never under what its kind',
     '-- gets everywhere else: 600 m, a waterfall 1,800 m), or when the map knows it only as a single spot and its name is that of a',
     '-- single spot; 27 more are set by hand from their name (a zoo, a museum, a single tree) where the lookup gave no size. The other',
     '-- 186, real parks and reserves among them, keep their 6 km. Two more of the same kind found that day are at the end.',
     '-- THIS FILE ONLY TIGHTENS: it is separate from the reach files so it can be run, or not, on its own. Each line is guarded by the',
     '-- old value, so it changes nothing that has been set since. The record: scripts/stamp-art/reach/too-wide-2026-12-30.json.',
     '-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-reach-too-wide-2026-12-30.sql',
     '-- Check: python3 scripts/stamp-art/pin-audit/verify_sql.py scripts/stamp-art/d1-reach-too-wide-2026-12-30.sql']
for p in keep:
    L.append(f"-- {p['name']} ({p['city']}): {p['was']} m -> {p['new']} m. {p['why'][0].upper() + p['why'][1:]}.")
    L.append(f"UPDATE attractions SET footprint_radius_m = {p['new']} WHERE id = {q(p['id'])} AND footprint_radius_m = {p['was']};")
open(out_sql, 'w').write('\n'.join(L) + '\n')
json.dump({'changed': keep, 'left_as_they_are': [{'id': o['id'], 'name': o['name'], 'why': o['why']} for o in D if o['do'] == 'leave' and o['id'] not in {p['id'] for p in keep}]}, open(out_rec, 'w'), ensure_ascii=False, indent=1)
import collections
print(len(keep), 'places come back |', dict(sorted(collections.Counter(p['new'] for p in keep).items())))
