# -*- coding: utf-8 -*-
"""Gap check of 30 December 2026: well-known tops named by the coordinator that the first pass missed.
Each is ONE point: the top visitors actually stand on. Reach / status / notes are the curator's judgement (own knowledge) unless a
source is given. (name, country code, [search names], (lat, lon) rough hint, expected height m, reach, status, note, article, own)
 article = English Wikipedia title; own=True when the article is about this very top, False when it is about the whole mountain."""
GAP = [
 # ---- China
 ("Huangshan - Bright Summit (Guangming Ding)", "CN", ["光明顶", "Guangming Ding", "Bright Summit"], (30.133, 118.164), 1860, "W", "O", "cable cars lift visitors to the upland; Bright Summit is the top most of them walk to on stone steps; the high point of Huangshan is Lotus Peak (1,864 m)", "Huangshan", False),
 ("Huangshan - Lotus Peak (Lianhua Feng)", "CN", ["莲花峰", "Lianhua Feng", "Lotus Peak"], (30.1247, 118.1667), 1864, "W", "C", "the high point of Huangshan; steep steps; Lotus Peak and Celestial Capital Peak are opened in turn, about five years each - Lotus Peak has been in its closed turn since spring 2024 (which one is closed now is the curator's memory: check)", "Huangshan", False),
 ("Mount Hua - South Peak (Nanfeng)", "CN", ["华山南峰", "落雁峰", "南峰", "South Peak"], (34.4775, 110.0797), 2155, "W", "O", "the high point; most visitors ride the North Peak or West Peak cable car and walk the stone stairways between the peaks (chains on the steep flights)", "Mount Hua", False),
 ("Mount Wudang - Tianzhu Peak (Golden Hall)", "CN", ["天柱峰", "Tianzhu Peak", "武当山金顶"], (32.400, 111.004), 1612, "W", "O", "the Golden Hall stands on the top; cable car to the Taihe Palace below it, then steps", "Wudang Mountains", False),
 ("Fanjingshan - Red Clouds Golden Summit (Hongyun Jinding)", "CN", ["红云金顶", "红云金顶", "Hongyun Jinding", "新金顶"], (27.910, 108.692), 2336, "S", "P", "cable car, a long boardwalk, then steep steps with iron chains up the rock pillar; timed tickets with a daily cap; the massif's high point, Fenghuang Shan (2,570 m), is not open to visitors", "Fanjingshan", False),
 ("Mount Putuo - Foding Shan", "CN", ["佛顶山", "Foding Shan", "Fodingshan"], (30.0117, 122.3853), 291, "R", "O", "ropeway to the Huiji Temple just under the top, or about 1,000 stone steps", "Mount Putuo", False),
 ("Mount Lu - Dahanyang Peak", "CN", ["大汉阳峰", "汉阳峰", "Dahanyang Peak", "Hanyang Peak"], (29.5236, 115.9562), 1474, "W", "O", "the high point, a walk from the park road; most visitors stay around Guling and the viewpoints or walk up Five Old Men Peak (1,436 m)", "Mount Lu", False),
 ("Mount Lao - Jufeng", "CN", ["巨峰", "崂顶", "Jufeng", "Laoding"], (36.187, 120.624), 1133, "W", "C", "cable car and a ring path lead to viewing decks near 1,100 m; the very top is a closed military site (curator's memory: check)", "Mount Lao", False),
 ("Wugong Mountain - Golden Summit (Baihe Peak)", "CN", ["白鹤峰", "武功山金顶", "金顶", "Baihe Peak"], (27.455, 114.171), 1918, "W", "O", "two cable-car stages to about 1,600 m, then about an hour on boardwalks and steps", "Wugong Mountains", False),
 ("Mount Danxia - Zhanglao Peak", "CN", ["长老峰", "Zhanglao Peak", "Zhanglao Feng"], (25.022, 113.737), 409, "W", "O", "stairways (a cable car goes part-way) to the visited top; the massif's high point, Bazhai (619 m), is elsewhere", "Mount Danxia", False),
 ("Purple Mountain (Nanjing) - Toutuo Ling", "CN", ["头陀岭", "Toutuo Ling", "紫金山"], (32.0735, 118.8407), 448, "R", "O", "chairlift and a road to the top; also walking paths", "Purple Mountain (Nanjing)", True),
 ("Mount Qingcheng - Laojun Pavilion (Pengzu Peak)", "CN", ["老君阁", "彭祖峰", "Laojun Pavilion", "青城山"], (30.9005, 103.5665), 1260, "W", "O", "front mountain: cable car part-way, then steps to the pavilion on the top", "Mount Qingcheng", True),
 # ---- Alps and central Europe
 ("Titlis - Klein Titlis", "CH", ["Klein Titlis", "Kleintitlis"], (46.7707, 8.4254), 3028, "R", "O", "cable car to Klein Titlis; the true top of Titlis (3,238 m) is a glacier walk beyond and is not where visitors go", "Titlis", False),
 ("Kitzsteinhorn - Gipfelstation (Top of Salzburg)", "AT", ["Gipfelstation Kitzsteinhorn", "Gipfelwelt 3000", "Top of Salzburg", "Kitzsteinhorn"], (47.1880, 12.6873), 3029, "R", "O", "lifts to the Gipfelstation platform at 3,029 m; the true top (3,203 m) is a secured alpine climb of about an hour", "Kitzsteinhorn", False),
 ("Hoher Dachstein", "AT", ["Hoher Dachstein"], (47.4752, 13.6063), 2995, "X", "O", "glacier crossing and a via ferrata, normally with a guide; the cable car stops at the Hunerkogel (2,687 m) at the glacier's edge", "Hoher Dachstein", True),
 ("Marmolada - Punta Rocca", "IT", ["Punta Rocca", "Marmolada Punta Rocca"], (46.4338, 11.8600), 3309, "R", "O", "cable car from Malga Ciapela to the Punta Rocca station and terrace (about 3,265 m); the true top of the Marmolada, Punta Penia (3,343 m), is a glacier or via-ferrata climb", "Marmolada", False),
 ("Sass Pordoi", "IT", ["Sass Pordoi", "Sasso Pordoi"], (46.4985, 11.8097), 2950, "R", "O", "cable car from the Pordoi Pass to the top", "Sass Pordoi", True),
 ("Tofana di Mezzo", "IT", ["Tofana di Mezzo"], (46.5372, 12.0664), 3244, "R", "Se", "Freccia nel Cielo cable car to just under the top, then a few minutes on a secured path; runs in the summer and winter seasons only", "Tofana di Mezzo", True),
 ("Monte Baldo - Cima Valdritta", "IT", ["Cima Valdritta", "Valdritta"], (45.7262, 10.8444), 2218, "W", "O", "the high point of Monte Baldo, about three hours along the ridge from the Malcesine cable car; most cable-car visitors stay on the ridge by the top station (about 1,760 m)", "Monte Baldo", False),
 ("Untersberg - Salzburger Hochthron", "AT", ["Salzburger Hochthron"], (47.7198, 13.0052), 1853, "W", "O", "cable car to the Geiereck station (1,776 m), then about half an hour on a path; the massif's high point is the Berchtesgadener Hochthron (1,972 m), a longer walk", "Untersberg", False),
 ("Watzmann - Hocheck", "DE", ["Hocheck", "Watzmann Hocheck"], (47.5627, 12.9253), 2651, "W", "Se", "the walkers' top, a long steep path from the Watzmannhaus hut; the higher Mittelspitze (2,713 m) and the traverse need scrambling on an exposed ridge", "Watzmann", False),
 # ---- Iberia, Italy, Balkans
 ("Aneto", "ES", ["Aneto", "Pico de Aneto"], (42.6311, 0.6567), 3404, "X", "O", "glacier (crampons and ice axe) and the exposed Paso de Mahoma just under the top; climbed by thousands each summer", "Aneto", True),
 ("Stromboli", "IT", ["Stromboli", "Pizzo Sopra la Fossa", "I Vancori"], (38.7940, 15.2110), 924, "W", "C", "summit area closed: visitors may walk alone to 290 m and with a guide to 400 m on a 924 m mountain (Lipari mayor's ordinance 16 of 2025)", "Stromboli", True),
 ("Lovćen - Jezerski vrh", "ME", ["Jezerski vrh", "Језерски врх", "Mauzolej Njegoša"], (42.3993, 18.8375), 1657, "W", "O", "road to a car park, then 461 steps to the Njegos mausoleum on the top; the massif's high point, Stirovnik (1,749 m), is a closed transmitter site", "Lovćen", False),
 # ---- Nordics
 ("Reinebringen", "NO", ["Reinebringen"], (67.9273, 13.0700), 448, "W", "O", "about 1,980 stone steps laid by Sherpas; not advised in snow", "Reinebringen", True),
 ("Segla", "NO", ["Segla"], (69.5069, 17.6200), 639, "W", "O", "steep path", "Segla (mountain)", True),
 # ---- Africa and the Middle East
 ("Point Lenana (Mount Kenya)", "KE", ["Point Lenana", "Lenana"], (-0.1552, 37.3180), 4985, "T", "P", "the walkers' top of Mount Kenya, on a 3-5 day trek; park fees and guide", "Mount Kenya", False),
 ("Mount Hermon", "SY", ["Mount Hermon", "جبل الشيخ", "הר חרמון"], (33.4162, 35.8570), 2814, "W", "C", "the top lies on the Syria-Lebanon line inside a military zone and is closed; visitors ride the ski-area chairlift on the south-west shoulder to about 2,040 m", "Mount Hermon", True),
 ("Mount Nimba (Mont Richard-Molard)", "GN", ["Mont Richard-Molard", "Mount Richard-Molard", "Mont Nimba"], (7.6170, -8.4170), 1752, "W", "P", "the top of Guinea and Ivory Coast inside a strict nature reserve: guided walk from the Guinean side with a permit", "Mount Richard-Molard", True),
 ("Mount Afadja (Afadjato)", "GH", ["Afadjato", "Mount Afadja", "Afadja"], (7.0731, 0.5590), 885, "W", "O", "steep hour's walk with a local guide; entry fee", "Mount Afadja", True),
 # ---- South Asia
 ("Kudremukh", "IN", ["Kudremukh", "Kudremukha"], (13.1300, 75.2680), 1894, "W", "P", "long day walk (about 18 km) in the national park; forest-department permit with a daily cap, and a local guide", "Kudremukh", True),
 # ---- Japan, Taiwan, Hong Kong
 ("Mount Inari (Inariyama)", "JP", ["稲荷山", "一ノ峰", "Inariyama", "Mount Inari"], (34.9670, 135.7850), 233, "W", "O", "the top of the Fushimi Inari shrine loop, two to three hours round through the torii gates", "Mount Inari", True),
 ("Teapot Mountain (Wu'er Chahu Shan)", "TW", ["無耳茶壺山", "茶壺山", "Teapot Mountain"], (25.1113, 121.8683), 580, "S", "O", "an easy walk to the foot of the teapot rock; the top is a short scramble through the rock with fixed ropes", "Teapot Mountain", True),
 ("Shek O Peak (Dragon's Back)", "HK", ["打爛埕頂山", "Shek O Peak", "龍脊"], (22.2360, 114.2430), 284, "W", "O", "the high point of the Dragon's Back ridge walk", "Shek O Peak", True),
 ("Mount Usu - ropeway top", "JP", ["有珠山頂駅", "有珠山ロープウェイ", "有珠山", "Mount Usu"], (42.5417, 140.8433), 560, "R", "O", "ropeway to the upper station and the crater lookouts (about 560 m); the true top, O-Usu (733 m), is a no-entry zone on an active volcano", "Mount Usu", False),
 # ---- South-East Asia and Oceania
 ("Mount Coot-tha", "AU", ["Mount Coot-tha", "Mount Coot-tha Lookout"], (-27.4853, 152.9583), 287, "R", "O", "road to the lookout just under the top", "Mount Coot-tha, Queensland", True),
 ("Queenstown Hill (Te Tapunui)", "NZ", ["Queenstown Hill", "Te Tapunui"], (-45.0190, 168.6890), 907, "W", "O", "", "Queenstown Hill", True),
 ("Isthmus Peak", "NZ", ["Isthmus Peak"], (-44.5430, 169.2070), 1385, "W", "Se", "track closed for deer fawning from about 20 November to 20 December each year", "Isthmus Peak", True),
 ("Avalanche Peak (Arthur's Pass)", "NZ", ["Avalanche Peak"], (-42.9540, 171.5330), 1833, "S", "O", "steep marked route with some scrambling; dangerous in snow", "Avalanche Peak (New Zealand)", True),
 ("Koko Crater (Koko Head stairs)", "US", ["Koko Crater", "Kohelepelepe", "Puu Mai"], (21.2805, -157.6890), 368, "W", "O", "1,048 railway-tie steps to the top of the rim", "Koko Crater", True),
 ("Sierra Negra (Galápagos)", "EC", ["Sierra Negra", "Volcán Sierra Negra"], (-0.8300, -91.1700), 1124, "W", "P", "guided walk to the caldera rim, the visitors' goal; national-park guide compulsory", "Sierra Negra (Galápagos)", True),
 # ---- Americas
 ("Mount Hollywood", "US", ["Mount Hollywood"], (34.1283, -118.3003), 495, "W", "O", "Griffith Park trail from the observatory", "Mount Hollywood", True),
 ("South Sister", "US", ["South Sister"], (44.1034, -121.7693), 3157, "W", "P", "long non-technical climb; Central Cascades wilderness permit in season", "Three Sisters (Oregon)", False),
 ("Flattop Mountain (Anchorage)", "US", ["Flattop Mountain"], (61.0892, -149.6672), 1070, "S", "O", "short and very popular; hands needed on the rocky last stretch", "Flattop Mountain (Anchorage, Alaska)", True),
 ("Mont Tremblant", "CA", ["Mont Tremblant", "Mont-Tremblant"], (46.2283, -74.5567), 875, "R", "O", "gondola to the resort summit; the park's high point, Pic Johannsen (968 m), is a hike", "Mont Tremblant", True),
 ("El Tepozteco", "MX", ["El Tepozteco", "Tepozteco", "Cerro del Tepozteco"], (19.0008, -99.1011), 2310, "W", "O", "steep 2 km stair path to the small pyramid on the cliff top; archaeological-site fee", "El Tepozteco", True),
 ("Rucu Pichincha", "EC", ["Rucu Pichincha", "Ruku Pichincha"], (-0.1640, -78.5650), 4696, "S", "O", "TeleferiQo cable car to 3,945 m, then 3-5 hours on foot; a rock scramble (or a loose sand slope) under the top", "Pichincha (volcano)", False),
 ("Machu Picchu Mountain (Montaña Machu Picchu)", "PE", ["Montaña Machu Picchu", "Machu Picchu Mountain", "Cerro Machu Picchu", "Machupicchu"], (-13.1726, -72.5466), 3082, "W", "P", "Inca stairway of about 1.5-2 hours from the ruins; timed ticket with a daily cap", "Machu Picchu", False),
 ("Villarrica", "CL", ["Villarrica", "Volcán Villarrica"], (-39.4200, -71.9390), 2847, "X", "P", "guided climb on snow with crampons and ice axe; closed whenever the alert level rises - its state in December 2026 was not confirmed", "Villarrica (volcano)", True),
 ("Osorno", "CL", ["Osorno", "Volcán Osorno"], (-41.1050, -72.4930), 2652, "X", "P", "guided glacier climb; park registration", "Osorno (volcano)", True),
 ("Huayna Potosí", "BO", ["Huayna Potosí", "Huayna Potosi"], (-16.2620, -68.1540), 6088, "X", "O", "guided two-day glacier climb, sold in La Paz as a first 6,000 m peak", "Huayna Potosí", True),
 ("Cerro Campanario", "AR", ["Cerro Campanario"], (-41.1030, -71.4880), 1049, "R", "O", "chairlift (or a steep half-hour path) to the lookout on top", "Cerro Campanario", True),
 ("Cerro Otto", "AR", ["Cerro Otto"], (-41.1480, -71.3800), 1405, "R", "O", "gondola and a road to the top", "Cerro Otto", True),
 ("Pedra Bonita", "BR", ["Pedra Bonita"], (-22.9886, -43.2814), 696, "W", "O", "half-hour path from the hang-glider ramp road", "Pedra Bonita", True),
 ("Mount Iraya", "PH", ["Mount Iraya", "Iraya"], (20.4690, 122.0100), 1009, "W", "O", "Batanes; steep, often in cloud; guide advised", "Mount Iraya", True),
]
# Philippine hiking-blog staples named by the coordinator: (name, [other spellings], reach, status, region or None, note)
GAP_PH = [
 ("Mount Kupapey", ["Mt. Kupapey", "Kupapey"], "W", "O", "Maligcong, Bontoc, Mountain Province", ""),
 ("Mount Fato", ["Mt. Fato", "Fato"], "W", "O", "Maligcong, Bontoc, Mountain Province", ""),
 ("Mount Mayapay", ["Mt. Mayapay", "Mayapay"], "W", "O", "Butuan City, Agusan del Norte", ""),
 ("Mount Tres Marias", ["Tres Marias", "Mt. Tres Marias"], "W", "O", "Biliran", ""),
 ("Mount Lumot", ["Mt. Lumot", "Lumot"], "T", "O", "Gingoog, Misamis Oriental", ""),
 ("Mount Sawi", ["Mt. Sawi", "Sawi"], "W", "O", "Gabaldon, Nueva Ecija", ""),
 ("Mount Sapari", ["Mt. Sapari", "Sapari"], "W", "O", "Rodriguez (Montalban), Rizal", ""),
 ("Mount Ayaas", ["Mt. Ayaas", "Ayaas"], "W", "O", "Rodriguez (Montalban), Rizal", ""),
 ("Mount Oro", ["Mt. Oro"], "W", "O", "Rodriguez (Montalban), Rizal", ""),
 ("Mount Lubog", ["Mt. Lubog", "Lubog"], "W", "O", "Rodriguez (Montalban), Rizal", ""),
 ("Mount Maranat", ["Mt. Maranat", "Maranat"], "W", "O", "Norzagaray, Bulacan", ""),
 ("Mount Oriod", ["Mt. Oriod", "Oriod"], "W", "O", "Norzagaray, Bulacan", ""),
 ("Mount Telakawa", ["Mt. Telakawa", "Telakawa"], "W", "O", "Capas, Tarlac", ""),
 ("Mount Bungkol Baka", ["Mt. Bungkol Baka", "Bungkol Baka"], "W", "O", "Capas, Tarlac", ""),
 ("Mount Polis", ["Mt. Polis", "Polis"], "W", "O", "Bontoc, Mountain Province / Banaue, Ifugao", ""),
 ("Mount Costa", ["Mt. Costa", "Costa"], "W", "O", "La Trinidad, Benguet", ""),
 ("Mount Pigingan", ["Mt. Pigingan", "Pigingan"], "W", "O", "Itogon, Benguet", ""),
 ("Mount Dayungan", ["Mt. Dayungan", "Dayungan"], "W", "O", None, ""),
 ("Mount Bira-bira", ["Mt. Bira-bira", "Bira-bira", "Bira Bira", "Birabira"], "W", "O", None, ""),
 ("Mount Nagchayan", ["Mount Nagchajan", "Mt. Nagchayan", "Nagchajan", "Nagchayan"], "W", "O", "Mayoyao, Ifugao", ""),
 ("Mount Baco", ["Mt. Baco", "Baco"], "T", "P", "Mindoro", "Mounts Iglit-Baco Natural Park; seldom climbed"),
]
STATUS_SRC_GAP = {
 "Stromboli": ("2025-05-05", "https://cme.ingv.it/statodi-attivita-dei-vulcani-eoliani/archivio-documenti-protezione-civile/ordinanze-sindacali-comune-di-lipari/stromboli/2648-2025-05-05-ordinanza-sindaco-lipari-n-16/file"),
 "Huangshan - Lotus Peak (Lianhua Feng)": ("2026", "https://en.wikivoyage.org/wiki/Huangshan"),
}

# Rescued by the curator from the first pass's dropped list (top 150 by page views of 'technical and not famous' and 'no evidence'):
# tops that a lift, a road or a daily guided trip takes ordinary visitors up, plus plain walk-ups the machine rules had misread.
# English Wikipedia title -> (reach, status, note). Judgement from the curator's own knowledge.
RESCUE = {
 "Traprain Law": ("W", "O", "small walk-up hill"),
 "Heart Mountain (Wyoming)": ("W", "O", "trail on a nature-preserve ranch"),
 "Mera Peak": ("X", "P", "guided trekking peak sold to fit novices; glacier; permit"),
 "Island Peak": ("X", "P", "guided trekking peak (Imja Tse); glacier and fixed ropes; permit"),
 "Lobuche": ("X", "P", "Lobuche East is a guided trekking peak; permit"),
 "Cayambe (volcano)": ("X", "P", "guided glacier climb"),
 "Parinacota (volcano)": ("X", "O", "guided snow climb"),
 "Jezercë": ("S", "O", "long walk with a scramble at the top"),
 "Kalo Dungar": ("R", "O", "road to the temple on the top"),
 "Gopalaswamy Hills": ("R", "P", "forest-department bus to the temple on the top; private vehicles are not allowed up"),
 "Ranipuram": ("W", "O", ""),
 "Mountain of Smoke": ("W", "O", "Bahrain's high point (134 m); a track leads to the top"),
 "Jamanota": ("R", "O", "road to the top (Aruba's high point)"),
 "Great Dun Fell": ("W", "O", "the Pennine Way crosses the top beside the radar station; the road is closed to public cars"),
 "Hatu peak": ("R", "O", "road to the temple on the top"),
 "Dhupgarh": ("R", "O", "road and a short walk to the sunset point on the top"),
 "Jugurtha Tableland": ("W", "O", "rock-cut stairway onto the mesa"),
 "Kinnoull Hill": ("W", "O", ""),
 "Sawel Mountain": ("W", "O", ""),
 "Idanre Hill": ("W", "O", "about 660 steps"),
 "San Vicente (volcano)": ("W", "O", ""),
}
