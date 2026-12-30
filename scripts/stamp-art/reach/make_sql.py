#!/usr/bin/env python3
"""The two files of 2026-12-30 from the measurements:
   d1-view-reach-2026-12-30.sql          natural wonders and a few compounds reach as far as people really stand; three pins put right
   d1-stamp-spots-views-2026-12-30.sql   the classic viewpoints of famous landmarks as stampable spots (table stamp_spots)
 and plan-2026-12-30.json, the same in one readable record."""
import json, math, re, sys
OUT = sys.argv[1]
M = {o['landmark']: o for o in json.load(open('matched.json'))}; A = json.load(open('analysed.json')); co = json.load(open('coords.json')); ST = json.load(open('stand.json'))
ROWS = {r['id']: r for r in json.load(open('../count/rows.json'))}
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
ceil500 = lambda m: int(math.ceil(m / 500.0) * 500)
need = lambda d_km: ceil500(d_km * 1050 + 250)          # the farthest spot, 5% and 250 m more, to the next half kilometre
q = lambda s: "'" + str(s).replace("'", "''") + "'"
cands = {c['id']: c for o in M.values() for c in o['cands']}
def pin(rid):
    r = ROWS[rid]; return float(r['lat']), float(r['lng'])
def today(rid):
    c = cands.get(rid)
    if c: return max(400, int(c['reach']))
    r = ROWS[rid]
    try:
        e = float(r.get('fp'))
        if e >= 400: return int(e)
    except (TypeError, ValueError): pass
    return 400   # the rows named below without a reach of their own are 'landmark' / 'historic': the floor
# ---------- pins put right (OpenStreetMap positions, fetched 2026-12-30)
PINS = {'curated:italy-rome-colosseum': (41.89019, 12.49242, 'the centre of the arena; our pin sat 302 m to the south-east, so the Forum side was out of reach'),
        'icon:kilauea': (19.40649, -155.2821, 'Halemaʻumaʻu crater; our pin sat 18 km to the south-west, so nobody at the crater could stamp it'),
        'wikidata:Q665321': (38.8404, -105.04395, 'the summit; our pin sat 9 km away in Cascade, so the summit house was out of reach')}
def at(rid): return PINS[rid][:2] if rid in PINS else pin(rid)
# ---------- reach
reach = []   # (id, name, today, new, [(spot, km)], note)
def add_reach(rid, held, note='', fixed=None):
    la, lo = at(rid); name = ROWS[rid]['name']
    ds = sorted((km(la, lo, y, x), n) for n, y, x in held)
    new = fixed or need(ds[-1][0])
    if new > today(rid) or rid in PINS: reach.append({'id': rid, 'name': name, 'today': today(rid), 'new': new, 'holds': [(n, round(d, 2)) for d, n in ds], 'note': note})
by = {}
for r in A: by.setdefault(r['landmark'], []).append(r)
def spot_of(lm, name):
    hit = [r for r in by[lm] if r['spot'] == name]; assert hit, (lm, name); return (name, hit[0]['lat'], hit[0]['lng'])
VIEW_RINGS = [('wikidata:Q818475', 'Taal Volcano', ['Tagaytay rotunda', 'Tagaytay Picnic Grove', "People's Park in the Sky"]),
              ('icon:Q213360', 'Table Mountain', ['Signal Hill', 'V&A Waterfront']), ('icon:mount-agung', 'Mount Agung from Lempuyang', ['Lempuyang temple gate']),
              ('icon:Q33910', 'Uluru', ['Cultural Centre', 'Car sunset viewing area', 'Talinguru Nyakunytjaku']), ('icon:uluru', 'Uluru', ['Cultural Centre', 'Car sunset viewing area', 'Talinguru Nyakunytjaku']),
              ('icon:Q858794', 'Old Faithful', ['Old Faithful Inn', 'Observation Point']), ('icon:Q977422', 'Chocolate Hills', ['Chocolate Hills Complex, Carmen']),
              ('icon:Q111483', 'El Nido', ['Big Lagoon, Miniloc Island', 'Small Lagoon, Miniloc Island', 'Matinloc Island']), ('icon:Q187197', 'Milford Sound', ['Stirling Falls', 'Dale Point (fiord narrows)', 'St Anne Point (Tasman Sea entrance)'])]
for rid, lm, names in VIEW_RINGS: add_reach(rid, [spot_of(lm, n) for n in names])
add_reach('icon:Q17541', [('the Peak Tower', 22.27126, 114.14999)], 'our pin is the summit, which is fenced off; everyone goes to the Peak Tower')
add_reach('icon:Q1484', [('Cagsawa Ruins', 13.16611, 123.70111), ('Ligñon Hill', 13.16094, 123.72935), ('Daraga Church', 13.14989, 123.71211), ('Kawa-Kawa Hill', 13.22615, 123.55323), ('Legazpi Boulevard, north end', 13.13446, 123.76569), ('Legazpi Boulevard, south end', 13.12642, 123.77355)],
          'the tourism office lists 17 viewing sites, the farthest given as 19.7 km; Legazpi Boulevard (16.2 to 17.4 km) is outside today', fixed=20500)
def st(rid, *names):   # standing points looked up on OpenStreetMap for this row
    out = []
    for n in names:
        v = ST[rid + '|' + n]; assert v, (rid, n); out.append((n.split(',')[0], v['lat'], v['lng']))
    return out
add_reach('icon:Q1723814', st('icon:Q1723814', 'Canlaon City, Negros Oriental', 'Mambukal Resort, Murcia, Negros Occidental'), 'reached 3 km, all of it inside the 4 km closed zone (6 km since 22 Dec 2026); the lawful towns now count')
add_reach('icon:Q473435', st('icon:Q473435', 'Bulusan Lake, Sorsogon', 'Irosin, Sorsogon', 'Bulusan, Sorsogon'), 'reached 3 km, all of it inside the 4 km closed zone; the lake and the towns now count')
add_reach('wikidata:Q128841', st('wikidata:Q128841', 'Arimura Lava Observatory', 'Sakurajima Ferry Terminal'), 'reached 400 m at the crater; nobody may come within 2 km. The ferry terminal is the Kagoshima side')
add_reach('icon:mount-merapi', st('icon:mount-merapi', 'Kaliurang, Sleman', 'Ketep Pass'), 'trails to the top shut since 2018')
add_reach('icon:mount-aso', st('icon:mount-aso', 'Kusasenri', 'Aso Volcano Museum', 'Daikanbo, Aso'), 'crater closed in 2026; Daikanbo is the classic lookout on the rim of the caldera')
add_reach('icon:mount-batur', st('icon:mount-batur', 'Penelokan, Kintamani'))
add_reach('wikidata:Q235539', st('wikidata:Q235539', 'Whitney Portal', 'Lone Pine, California'), 'reached 400 m at the summit')
add_reach('icon:Q39739', st('icon:Q39739', 'Plaza de Mulas') + [('Horcones visitor centre', -32.82385, -69.94193)], 'reached 400 m at the summit (6,961 m)')
add_reach('icon:Q503433', st('icon:Q503433', 'Refuge du Toubkal', 'Aroumd, Morocco') + [('Imlil', 31.14389, -7.92182)], 'reached 400 m at the summit')
add_reach('wikidata:Q1465660', st('wikidata:Q1465660', 'Blue Moon Valley, Lijiang', 'Yak Meadow, Lijiang'), 'reached 400 m at the summit')
add_reach('icon:Q524', st('icon:Q524', 'Herculaneum archaeological site', 'Pompeii archaeological park'), 'reached 400 m at the crater', fixed=11000)
add_reach('wikidata:Q455963', st('wikidata:Q455963', 'Lake Agco, Kidapawan', 'Kapatagan, Digos'), 'reached 400 m at the summit')
add_reach('icon:Q60967', st('icon:Q60967', 'Kundasang, Sabah', 'Pekan Nabalu, Sabah'))
add_reach('icon:yushan', st('icon:yushan', 'Tataka, Nantou', 'Zhushan Station, Alishan'))
add_reach('icon:Q5642786', st('icon:Q5642786', 'Eorimok, Jeju', 'Yeongsil, Jeju', 'Gwaneumsa, Jeju', 'Seongpanak, Jeju'), 'the four trailheads')
add_reach('icon:Q215138', st('icon:Q215138', 'El Chaltén'))
add_reach('icon:Q679590', [('Penanjakan sunrise viewpoint', -7.9431 + 5.5 / 110.574, 112.9539)], 'two measurements, 4.4 and 5.5 km; the larger is used')
add_reach('icon:kilauea', st('icon:kilauea', 'Uēkahuna, Hawaii', 'Keanakakoi Crater', 'Volcano House, Hawaii', 'Kilauea Visitor Center'), PINS['icon:kilauea'][2], fixed=4500)
add_reach('wikidata:Q665321', [('Cascade, where our pin was', 38.9079, -104.9816)] + st('wikidata:Q665321', 'Manitou Springs, Colorado'), PINS['wikidata:Q665321'][2], fixed=12000)
# compounds whose own ground is wider than their reach
add_reach('icon:Q130958', [spot_of('Pyramids of Giza', 'Panorama Point II (desert viewpoint)')], 'reached 400 m from a pin near the Sphinx: the Great Pyramid entrance, 660 m away, was out of reach', fixed=2000)
add_reach('icon:Q47476', [spot_of('Alhambra', 'Mirador de San Nicolás')], 'the palaces and gardens run 740 m end to end', fixed=700)
add_reach('icon:Q42798', [('Museum Borobudur, inside the temple park', -7.60398, 110.20464)], 'the temple park is wider than 400 m', fixed=700)
# ---------- viewing spots
NAME = {'Trocadéro gardens and fountains': 'the Trocadéro gardens', 'Pont de Bir-Hakeim': 'the Pont de Bir-Hakeim', "Trocadéro esplanade (Parvis des Droits de l'Homme)": 'the Trocadéro',
 'Rond-Point des Champs-Élysées': 'the Rond-Point des Champs-Élysées', 'Couesnon dam viewing deck': 'the Couesnon dam', 'London Eye, South Bank': 'the South Bank by the London Eye', 'London Bridge': 'London Bridge',
 'Philopappos Monument hill': 'Philopappos Hill', 'Blue Mosque (the park and fountain lie between)': 'the Blue Mosque', "Castel Sant'Angelo (river end of Via della Conciliazione)": "Castel Sant'Angelo",
 'Charles Bridge': 'Charles Bridge', 'Umm Suqeim public (open) beach': 'Umm Suqeim beach', 'Wahat Al Karama': 'Wahat Al Karama', 'Mount of Olives': 'the Mount of Olives', 'Bloubergstrand beach': 'Bloubergstrand beach',
 'Moshi town': 'Moshi', 'Observation Hill, Amboseli': 'Observation Hill, Amboseli', 'Mehtab Bagh (across the Yamuna)': 'Mehtab Bagh', 'Hakone Shrine, Lake Ashi': 'Lake Ashi, Hakone', 'Azuma Bridge, Sumida River': 'Azuma Bridge',
 'Senso-ji, Asakusa': 'Senso-ji, Asakusa', 'Gwanghwamun Square (centre)': 'Gwanghwamun Square', 'Myeong-dong station': 'Myeong-dong', 'Elephant Mountain, Six Giant Rocks platform': 'Elephant Mountain', 'Chakpori Hill': 'Chakpori Hill',
 'Supertree Grove': 'the Supertree Grove', 'Helix Bridge': 'the Helix Bridge', 'Merlion Park': 'Merlion Park', 'Esplanade waterfront': 'the Esplanade waterfront', 'KLCC Park (centre)': 'KLCC Park', 'Sanam Luang field': 'Sanam Luang',
 'Phnom Bakheng': 'Phnom Bakheng', 'Punthuk Setumbu': 'Punthuk Setumbu', 'Overseas Passenger Terminal, Circular Quay West': 'Circular Quay West', 'Hickson Road Reserve, The Rocks': 'Hickson Road Reserve', "Mrs Macquarie's Chair": "Mrs Macquarie's Chair",
 'Jeffrey Street Wharf, Kirribilli': 'Jeffrey Street Wharf, Kirribilli', 'Milsons Point wharf': 'Milsons Point', 'Observatory Hill': 'Observatory Hill', 'Liberty State Park (Liberation Monument)': 'Liberty State Park', 'Ellis Island': 'Ellis Island',
 'Governors Island': 'Governors Island', 'The Battery (Castle Clinton)': 'the Battery', 'Washington Street, DUMBO': 'Washington Street, DUMBO', 'Hawk Hill': 'Hawk Hill', 'Crissy Field': 'Crissy Field', 'Baker Beach': 'Baker Beach',
 'Griffith Observatory': 'Griffith Observatory', 'Hollywood Bowl Overlook': 'the Hollywood Bowl Overlook', 'Ovation Hollywood (Hollywood & Highland)': 'Hollywood & Highland', 'Desert View Watchtower': 'the Desert View Watchtower',
 'Forrest Gump Point (US-163)': 'Forrest Gump Point', 'Kerry Park': 'Kerry Park', 'The Ellipse (south side)': 'the Ellipse', 'Parque Lage': 'Parque Lage', 'Mirante Dona Marta': 'the Mirante Dona Marta',
 'Rodrigo de Freitas Lagoon': 'the Rodrigo de Freitas Lagoon', 'Botafogo beach': 'Botafogo beach', 'Sugarloaf summit': 'the top of Sugarloaf', 'Inti Punku (Sun Gate)': 'the Sun Gate', 'Burj Park': 'Burj Park',
 'Sydney Opera House': 'Sydney Opera House', 'Top of the Rock': 'Top of the Rock'}
RAD = {'Liberty State Park (Liberation Monument)': 700, 'The Battery (Castle Clinton)': 350, 'Ellis Island': 350, 'Mount of Olives': 500, 'Crissy Field': 700, 'Baker Beach': 500, 'Hollywood Bowl Overlook': 250,
       'Botafogo beach': 600, 'Bloubergstrand beach': 1200, 'Moshi town': 3000, 'Observation Hill, Amboseli': 500, 'Hakone Shrine, Lake Ashi': 1500, 'Forrest Gump Point (US-163)': 400, 'Desert View Watchtower': 600, 'Mirante Dona Marta': 300}
SAME = {'Mont-Saint-Michel': ['icon:mont-saint-michel', 'icon:Q20892'], 'Acropolis': ['icon:Q10288', 'wikidata:Q131013'], 'Dome of the Rock': ['icon:Q172077', 'icon:dome-of-the-rock-temple-mount'],
        'Christ the Redeemer': ['icon:Q79961', 'wikidata:Q506938'], 'Grand Canyon': ['curated:united-states-grand-canyon', 'icon:Q220289'], 'Kilimanjaro': ['icon:Q328922'], 'Grand Palace': ['icon:Q1045876', 'curated:thailand-bangkok-grand-palace'],
        'Shibuya Crossing': ['icon:Q21083961', 'icon:shibuya-scramble-crossing'], 'Uluru': ['icon:Q33910', 'icon:uluru'], 'Big Buddha': ['icon:tian-tan-big-buddha', 'icon:Q2918624'], 'Golden Bridge': ['wikidata:Q55954790', 'icon:Q5004763']}
SKIP_LM = {'Victoria Harbour skyline', 'Mount Everest', 'Yosemite Tunnel View', 'Empire State Building', 'Victoria Peak'}   # no row of ours / a viewpoint itself / inside only (founder 2026-10-18) / handled by its reach
FAR = {'Table Mountain': ['Bloubergstrand beach'], 'Kilimanjaro': ['Moshi town', 'Observation Hill, Amboseli'], 'Mount Fuji': ['Hakone Shrine, Lake Ashi'], 'Monument Valley': ['Forrest Gump Point (US-163)'],
       'Sugarloaf': ['Botafogo beach', 'Mirante Dona Marta'], 'Grand Canyon': ['Desert View Watchtower']}
new_reach = {r['id']: r['new'] for r in reach}
def reach_after(rid): return max(today(rid), new_reach.get(rid, 0))
spots = []
NAME2 = {re.sub(r'\s*\(.*?\)', '', k).strip(): v for k, v in NAME.items()}; NAME2['Blue Mosque'] = 'the Blue Mosque'
# Left out by judgment: seen from there, but not a place people go to for this landmark (a subway station, a roundabout
# 1.1 km down the avenue, another famous temple, the top of another mountain).
DROP = {('N Seoul Tower', 'Myeong-dong station'), ('Tokyo Skytree', 'Senso-ji, Asakusa'), ('Arc de Triomphe', 'Rond-Point des Champs-Élysées'), ('Christ the Redeemer', 'Sugarloaf summit')}
def add_spot(rid, name, la, lo, rad, src, shown=None):
    pla, plo = at(rid); d = km(pla, plo, la, lo)
    if d * 1000 <= reach_after(rid): return   # inside the place's own circle already
    spots.append({'place_id': rid, 'place': ROWS[rid]['name'], 'name': shown or NAME.get(name) or NAME2.get(re.sub(r'\s*\(.*?\)', '', name).strip()) or re.sub(r'\s*\(.*?\)', '', name).strip(), 'lat': round(la, 5), 'lng': round(lo, 5), 'reach_m': rad, 'd_km': round(d, 2), 'src': src})
for lm, rs in by.items():
    if lm in SKIP_LM or not rs[0]['row']: continue
    ids = [i for i in (SAME.get(lm) or [rs[0]['row']['id']]) if i in ROWS]
    for rid in ids:
        if rs[0]['natural']:
            for name in FAR.get(lm, []):
                h = [r for r in rs if r['spot'] == name][0]
                add_spot(rid, name, h['lat'], h['lng'], RAD.get(name, 400), h['src'])
        else:
            for r in rs:
                if r['role'] not in ('classic viewpoint', 'on its grounds / at its foot') or (lm, r['spot']) in DROP: continue
                half = co[r['src']].get('half_m')
                rad = RAD.get(r['spot']) or (300 if half is None else int(min(1200, max(250, math.ceil((half + 150) / 50.0) * 50))))
                add_spot(rid, r['spot'], r['lat'], r['lng'], rad, r['src'])
add_spot('wikidata:Q1465660', 'Black Dragon Pool', ST['wikidata:Q1465660|Black Dragon Pool, Lijiang']['lat'], ST['wikidata:Q1465660|Black Dragon Pool, Lijiang']['lng'], 400, 'osm:nominatim', 'Black Dragon Pool, Lijiang')
add_spot('icon:Q524', 'Naples waterfront', 40.82774, 14.24803, 700, 'osm:nominatim', 'the Naples waterfront')
add_spot('icon:Q16990', 'Taormina', ST['icon:Q16990|Teatro Antico di Taormina']['lat'], ST['icon:Q16990|Teatro Antico di Taormina']['lng'], 300, 'osm:nominatim', 'the Greek theatre of Taormina')
add_spot('icon:mount-ararat', 'Khor Virap', ST['icon:mount-ararat|Khor Virap']['lat'], ST['icon:mount-ararat|Khor Virap']['lng'], 500, 'osm:nominatim', 'Khor Virap')
src_short = lambda u: re.sub(r'^https://www\.openstreetmap\.org/', 'osm:', re.sub(r'^https://en\.wikipedia\.org/wiki/', 'wikipedia:', u))
for s in spots: s['src'] = src_short(s['src'])[:120]
# ---------- write
json.dump({'left_out': sorted(f'{a} <- {b}' for a, b in DROP), 'pins': {k: {'lat': v[0], 'lng': v[1], 'why': v[2], 'name': ROWS[k]['name'], 'was': list(pin(k))} for k, v in PINS.items()}, 'reach': reach, 'spots': spots}, open(OUT + '/reach/plan-2026-12-30.json', 'w'), ensure_ascii=False, indent=1)
L = ['-- Natural wonders and a few compounds reach as far as people really stand; three pins are put right.',
     '-- Founder, 2026-12-30: "lenient enough for fuji and mayon and all other viewpoints out there"; "I want to be lenient enough for taal',
     '-- lake. View points are far but you could see the lake at a distance and that itself earns stamp because people took a journey',
     '-- to get there". Each number below is the farthest place people really stand (named after it), measured from OUR point for the',
     '-- place, plus 5% and 250 m, to the next half kilometre. Positions are OpenStreetMap\'s, fetched 2026-12-30; the study behind it is',
     '-- docs/research/reports/How close travelers really get.md and the record is scripts/stamp-art/reach/plan-2026-12-30.json.',
     '-- A reach only ever grows (each line is guarded); the three pin lines move a point that was in the wrong place. Idempotent.',
     '-- Works with the server as it is today. Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-view-reach-2026-12-30.sql',
     '-- Check: python3 scripts/stamp-art/pin-audit/verify_sql.py scripts/stamp-art/d1-view-reach-2026-12-30.sql']
for r in reach:
    L.append(f"-- {r['name']}: {r['today']} m -> {r['new']} m. Holds " + '; '.join(f"{n} ({d} km)" for n, d in r['holds']) + (f". {r['note']}" if r['note'] else '') + '.')
    if r['id'] in PINS:
        la, lo, _ = PINS[r['id']]
        L.append(f"UPDATE attractions SET lat = {la}, lng = {lo}, footprint_radius_m = {r['new']} WHERE id = {q(r['id'])};")
    else:
        L.append(f"UPDATE attractions SET footprint_radius_m = {r['new']} WHERE id = {q(r['id'])} AND (footprint_radius_m IS NULL OR footprint_radius_m < {r['new']});")
for rid, (la, lo, why) in PINS.items():
    if not any(r['id'] == rid for r in reach):
        L.append(f"-- {ROWS[rid]['name']}: the pin moves to {why}.")
        L.append(f"UPDATE attractions SET lat = {la}, lng = {lo} WHERE id = {q(rid)};")
open(OUT + '/d1-view-reach-2026-12-30.sql', 'w').write('\n'.join(L) + '\n')
ids = sorted({s['place_id'] for s in spots})
L = ['-- The classic viewpoints of famous landmarks become stampable spots (founder, 2026-12-30: "add the classic viewpoints by name as',
     '-- extra stampable spots for each famous landmark, each with its own small circle" — agreed; "all other viewpoints out there").',
     '-- Each line is one viewing spot of one place: a circle (reach_m) round a point taken from the map source named in src, measured',
     '-- in the study docs/research/reports/How close travelers really get.md. Only spots OUTSIDE the place\'s own circle are listed.',
     '-- The table also holds outlines and towns (a later file). Rows numbered 101 and up are viewpoints; this file replaces its own.',
     '-- Needs the server change of 2026-12-30 (commit "a place is also stampable from its outline…") to be live; harmless before.',
     '-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-stamp-spots-views-2026-12-30.sql',
     '-- Check: python3 scripts/stamp-art/pin-audit/verify_spots.py scripts/stamp-art/d1-stamp-spots-views-2026-12-30.sql',
     "CREATE TABLE IF NOT EXISTS stamp_spots (place_id TEXT NOT NULL, n INTEGER NOT NULL, kind TEXT NOT NULL, name TEXT, lat REAL NOT NULL, lng REAL NOT NULL, reach_m INTEGER NOT NULL, cover_m INTEGER NOT NULL, ring TEXT, src TEXT, PRIMARY KEY (place_id, n));"]
for i in range(0, len(ids), 40): L.append('DELETE FROM stamp_spots WHERE n >= 101 AND place_id IN (' + ','.join(q(x) for x in ids[i:i + 40]) + ');')
n_of = {}
for s in spots:
    n_of[s['place_id']] = n_of.get(s['place_id'], 100) + 1
    L.append(f"INSERT OR REPLACE INTO stamp_spots (place_id, n, kind, name, lat, lng, reach_m, cover_m, ring, src) VALUES ({q(s['place_id'])}, {n_of[s['place_id']]}, 'view', {q(s['name'])}, {s['lat']}, {s['lng']}, {s['reach_m']}, {s['reach_m']}, NULL, {q(s['src'])});   -- {s['place']}, {s['d_km']} km")
open(OUT + '/d1-stamp-spots-views-2026-12-30.sql', 'w').write('\n'.join(L) + '\n')
print(len(reach), 'reach lines;', len(PINS), 'pins;', len(spots), 'viewing spots for', len(ids), 'places')
for r in reach: print(f"  {r['name'][:30]:30} {r['today']:6} -> {r['new']:6}  holds {r['holds'][-1][0][:34]} ({r['holds'][-1][1]} km)")
print()
cur = None
for s in spots:
    if s['place'] != cur: cur = s['place']; print(f"  {cur}")
    print(f"       At {s['name'][:40]:40} {s['d_km']:6.2f} km  circle {s['reach_m']} m")
