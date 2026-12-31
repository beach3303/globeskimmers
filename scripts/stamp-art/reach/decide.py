#!/usr/bin/env python3
"""From the sizes found on the map to a decision for each place with the blanket 6 km: bring it back, or leave it.
A place comes back only when the map shows the thing itself (an area of a kind we trust, at our own point) and it is small,
or when the map knows it only as a single spot and its name is that of a single spot. Everything else keeps its reach."""
import json, math, re, sys
rows = [json.loads(l) for l in open('wv6000-sized.jsonl')]
AREA = ('tourism/zoo', 'tourism/theme_park', 'tourism/attraction', 'tourism/museum', 'tourism/aquarium', 'leisure/park', 'leisure/garden', 'leisure/nature_reserve', 'boundary/protected_area', 'boundary/national_park',
        'historic/fort', 'historic/castle', 'historic/ruins', 'historic/archaeological_site', 'historic/memorial', 'historic/monument', 'historic/battlefield', 'natural/', 'landuse/', 'amenity/', 'place/', 'water/', 'waterway/', 'building/', 'tourism/viewpoint', 'tourism/camp_site', 'leisure/')
NOT_THE_PLACE = ('information/', 'highway/', 'railway/', 'office/', 'shop/', 'amenity/parking', 'amenity/bus_station', 'amenity/toilets', 'tourism/information', 'tourism/hotel', 'tourism/guest_house', 'tourism/hostel', 'amenity/restaurant', 'amenity/cafe', 'boundary/administrative', 'place/')
SPOT = re.compile(r"\b(zoo|aquarium|sanctuary|wildlife park|bird park|bird paradise|safari park|fox village|cove|museum|memorial|monument|fort|fortress|castle|square|plaza|garden|gardens|arboretum|viewpoint|lookout|falls|waterfall|cave|caves|spring|springs|lighthouse|pier|bridge|tower|temple|church|farm|village|house|mill|mine|cemetery|battlefield|historic site|historical park|historic park|national memorial|national monument)\b", re.I)
ceil250 = lambda m: int(math.ceil(m / 250.0) * 250)
# never under what its kind gets everywhere else: a waterfall, a beach or a lake reaches 1,800 m; a zoo, a garden or a park 600 m
KIND = lambda name: 1800 if re.search(r'\b(falls|waterfall|beach|lake|lagoon)\b', name, re.I) else 600
out = []
for r in rows:
    f = r['found']; name = r['name']
    if not f: out.append({**r, 'do': 'leave', 'why': 'not found on the map under its name'}); continue
    cls = f['cls']; half = f['half_km']; dist = f['dist_km']
    if dist > 1.0: out.append({**r, 'do': 'leave', 'why': f'the same-named thing on the map is {dist} km from our point'}); continue
    if any(cls.startswith(x) for x in NOT_THE_PLACE): out.append({**r, 'do': 'leave', 'why': f'the map match is not the place itself ({cls})'}); continue
    if half >= 1.0: out.append({**r, 'do': 'leave', 'why': f'really wide ({half} km from centre to corner)'}); continue
    if half >= 0.05:
        new = max(KIND(name), ceil250(half * 1150 + 300))
        out.append({**r, 'do': 'shrink', 'new': new, 'why': f'the map draws it as {cls}, {round(half * 1000)} m from centre to corner'}); continue
    if SPOT.search(name): out.append({**r, 'do': 'shrink', 'new': KIND(name), 'why': f'a single spot on the map ({cls}) and named as one'}); continue
    out.append({**r, 'do': 'leave', 'why': f'a single point on the map ({cls}); its size is not known'})
json.dump(out, open('decisions.json', 'w'), ensure_ascii=False, indent=0)
import collections
print(collections.Counter(o['do'] for o in out))
print('\nBROUGHT BACK:')
for o in sorted([o for o in out if o['do'] == 'shrink'], key=lambda o: o['new']): print(f"  {o['name'][:44]:44} {str(o['city'])[:18]:18} 6000 -> {o['new']:5}   {o['why']}")
print('\nLEFT, by reason:', collections.Counter(re.sub(r'[\d.]+ km', 'N km', re.sub(r'\(.*?\)', '(…)', o['why'])) for o in out if o['do'] == 'leave').most_common())
