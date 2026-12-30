#!/usr/bin/env python3
"""The lawful standing points of the mountains and volcanoes whose stamps reach too little today: looked up on OpenStreetMap
(one a second) and measured from OUR own point for each."""
import json, math, sys, time, urllib.parse, urllib.request
UA = 'Mozilla/5.0 (compatible; map-lookup/0.1)'
rows = {r['id']: r for r in json.load(open('../count/rows.json'))}
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
PLAN = {  # our row id: [queries for the places people really stand]
 'icon:Q1723814': ['Canlaon City, Negros Oriental', 'Mambukal Resort, Murcia, Negros Occidental', 'La Castellana, Negros Occidental'],
 'icon:Q473435': ['Irosin, Sorsogon', 'Bulusan Lake, Sorsogon', 'Bulusan, Sorsogon', 'Casiguran, Sorsogon'],
 'wikidata:Q128841': ['Yunohira Observatory, Kagoshima', 'Sakurajima Ferry Terminal', 'Sakurajima Visitor Center', 'Kagoshima Aquarium', 'Shiroyama Observatory, Kagoshima', 'Arimura Lava Observatory'],
 'icon:popocatepetl': ['Amecameca de Juárez', 'Paso de Cortés', 'San Pedro Cholula'],
 'icon:mount-merapi': ['Kaliurang, Sleman', 'Ketep Pass', 'Kaliadem, Sleman'],
 'icon:mount-aso': ['Kusasenri', 'Aso Volcano Museum', 'Daikanbo, Aso', 'Aso Station, Kumamoto'],
 'icon:mount-batur': ['Penelokan, Kintamani', 'Toya Bungkah', 'Kintamani, Bali'],
 'wikidata:Q235539': ['Whitney Portal', 'Mobius Arch, Alabama Hills', 'Lone Pine, California'],
 'icon:Q39739': ['Laguna de Horcones, Mendoza', 'Puente del Inca, Mendoza', 'Plaza de Mulas'],
 'icon:Q503433': ['Imlil, Morocco', 'Refuge du Toubkal', 'Aroumd, Morocco'],
 'wikidata:Q1465660': ['Blue Moon Valley, Lijiang', 'Yak Meadow, Lijiang', 'Black Dragon Pool, Lijiang', 'Lijiang Old Town'],
 'icon:kilauea': ['Kilauea Visitor Center', 'Volcano House, Hawaii', 'Uēkahuna, Hawaii', 'Keanakakoi Crater'],
 'icon:Q524': ['Herculaneum archaeological site', 'Pompeii archaeological park', 'Castel dell\'Ovo, Naples', 'Sorrento, Italy'],
 'wikidata:Q455963': ['Lake Agco, Kidapawan', 'Kapatagan, Digos', 'Kidapawan City'],
 'icon:Q60967': ['Kundasang, Sabah', 'Pekan Nabalu, Sabah', 'Kinabalu Park Headquarters'],
 'icon:yushan': ['Zhushan Station, Alishan', 'Alishan Forest Recreation Area', 'Tataka, Nantou'],
 'icon:Q5642786': ['Seongpanak, Jeju', 'Gwaneumsa, Jeju', 'Eorimok, Jeju', 'Yeongsil, Jeju'],
 'icon:Q215138': ['El Chaltén', 'Laguna de los Tres'],
 'icon:Q200935': ['Yungay, Ancash', 'Laguna Llanganuco'],
 'icon:mount-ararat': ['Khor Virap', 'Doğubayazıt'],
 'icon:Q679590': ['Penanjakan', 'Cemoro Lawang', 'Bukit Kingkong, Bromo'],
 'wikidata:Q665321': ['Manitou Springs, Colorado', 'Garden of the Gods Visitor Center'],
 'icon:Q16990': ['Rifugio Sapienza', 'Teatro Antico di Taormina'],
 'icon:Q948670': ['Mount Pulag Ranger Station', 'Kabayan, Benguet'],
}
out = {}
try: out = json.load(open('stand.json'))
except FileNotFoundError: pass
for rid, qs in PLAN.items():
    r = rows.get(rid)
    if not r: print('NO ROW', rid); continue
    for q in qs:
        k = rid + '|' + q
        if k in out: continue
        url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'jsonv2', 'limit': 1, 'accept-language': 'en'})
        try: res = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=25))
        except Exception as e: res = []
        out[k] = ({'lat': float(res[0]['lat']), 'lng': float(res[0]['lon']), 'cls': f"{res[0].get('category')}/{res[0].get('type')}", 'osm': res[0].get('display_name', '')[:60]} if res else None)
        json.dump(out, open('stand.json', 'w'), ensure_ascii=False, indent=0)
        time.sleep(1.15)
for rid, qs in PLAN.items():
    r = rows.get(rid)
    if not r: continue
    fp = r.get('fp')
    print(f"\n{r['name']} [{rid}] point {float(r['lat']):.4f},{float(r['lng']):.4f}  reach today {fp if fp else 'by kind (' + str(r.get('category')) + ')'}")
    for q in qs:
        v = out.get(rid + '|' + q)
        if not v: print(f"     {q[:40]:40} not found"); continue
        print(f"     {q[:40]:40} {km(float(r['lat']), float(r['lng']), v['lat'], v['lng']):6.2f} km   {v['cls'][:22]:22} {v['osm'][:44]}")
