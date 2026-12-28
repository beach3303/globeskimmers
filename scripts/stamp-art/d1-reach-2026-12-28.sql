-- The reach of large first-thousand places, 2026-12-28. Every row here had NO reach set, so the stamp could only be earned within
-- 250 m of one point, often the middle of a lake, a fjord or a desert. Each now sits where travellers stand, with a circle that
-- takes in the usual visitor spots and, where it matters, leaves the next big city out. Hubs confirmed on OpenStreetMap.
-- Idempotent. Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-reach-2026-12-28.sql

-- ── A. The point moves to where travellers stand (8)
UPDATE attractions SET lat = -15.83951, lng = -70.02413, footprint_radius_m = 12000 WHERE id = 'icon:Q35342';  -- No. 196 Lake Titicaca: was mid-lake, 75 km from Puno → Puno harbour; the reach takes in the Uros islands
UPDATE attractions SET lat = 42.64171, lng = 77.06652, footprint_radius_m = 25000 WHERE id = 'icon:Q42191';  -- No. 815 Issyk-Kul: was mid-lake → Cholpon-Ata and the north-shore resorts
UPDATE attractions SET lat = 23.75849, lng = 69.51056, footprint_radius_m = 15000 WHERE id = 'wikidata:Q4026866';  -- No. 781 Rann of Kutch: was the middle of the salt marsh, 70 km away → Dhordo, the White Rann
UPDATE attractions SET lat = 11.43845, lng = -69.65779, footprint_radius_m = 6000 WHERE id = 'icon:Q1244809';  -- No. 992 Médanos de Coro: was 20 km north of the dunes
UPDATE attractions SET lat = 4.63711, lng = -75.47833, footprint_radius_m = 6000 WHERE id = 'icon:Q965776';  -- No. 198 Cocora Valley: was 6 km short of the valley
UPDATE attractions SET lat = -44.6682, lng = 167.92698, footprint_radius_m = 14000 WHERE id = 'icon:Q187197';  -- No. 71 Milford Sound: was out in the fiord, 7 km from the terminal → the visitor terminal; the reach takes in the cruise
UPDATE attractions SET lat = 62.10063, lng = 7.2059, footprint_radius_m = 12000 WHERE id = 'icon:Q193989';  -- No. 119 Geirangerfjord: was mid-fjord → Geiranger village; the reach takes in the viewpoints and the fjord cruise
UPDATE attractions SET lat = 24.17585, lng = 121.56745, footprint_radius_m = 12000 WHERE id = 'icon:Q707427';  -- No. 372 Taroko Gorge: was 24 km west of the gorge road → Swallow Grotto; the reach takes in the visitor centre and Tianxiang

-- ── A. The point is right; it had no reach (41)
UPDATE attractions SET footprint_radius_m = 12000 WHERE id = 'icon:Q273276' AND footprint_radius_m IS NULL;  -- No. 470 Lake Atitlán: Panajachel, San Pedro, Santiago
UPDATE attractions SET footprint_radius_m = 17000 WHERE id = 'icon:Q156258' AND footprint_radius_m IS NULL;  -- No. 595 Lake Ohrid: Ohrid, Struga, Sveti Naum
UPDATE attractions SET footprint_radius_m = 12000 WHERE id = 'icon:Q183360' AND footprint_radius_m IS NULL;  -- No. 392 Lake Toba: Tuktuk, Tomok, Parapat
UPDATE attractions SET footprint_radius_m = 15000 WHERE id = 'icon:Q1043461' AND footprint_radius_m IS NULL;  -- No. 386 Inle Lake: Nyaungshwe and the lake villages
UPDATE attractions SET footprint_radius_m = 4000 WHERE id = 'icon:Q716206' AND footprint_radius_m IS NULL;  -- No. 371 Sun Moon Lake
UPDATE attractions SET footprint_radius_m = 2000 WHERE id = 'icon:Q648902' AND footprint_radius_m IS NULL;  -- No. 330 Lake Bled: the shore, the castle and the town
UPDATE attractions SET footprint_radius_m = 6000 WHERE id = 'wikidata:Q325391' AND footprint_radius_m IS NULL;  -- No. 783 Dal Lake: the Boulevard ghats and the Mughal gardens
UPDATE attractions SET footprint_radius_m = 5000 WHERE id = 'wikidata:Q156715' AND footprint_radius_m IS NULL;  -- No. 550 Königssee: the Schönau jetty, St. Bartholomä, Obersee
UPDATE attractions SET footprint_radius_m = 3000 WHERE id = 'icon:Q2478596' AND footprint_radius_m IS NULL;  -- No. 817 Iskanderkul
UPDATE attractions SET footprint_radius_m = 3000 WHERE id = 'icon:Q1522557' AND footprint_radius_m IS NULL;  -- No. 692 Lake Retba
UPDATE attractions SET footprint_radius_m = 15000 WHERE id = 'icon:Q1778838' AND footprint_radius_m IS NULL;  -- No. 677 Matobo Hills: World's View and the park
UPDATE attractions SET footprint_radius_m = 20000 WHERE id = 'icon:Q1196145' AND footprint_radius_m IS NULL;  -- No. 803 Hunza Valley: Karimabad, the forts, Attabad Lake
UPDATE attractions SET footprint_radius_m = 8000 WHERE id = 'icon:Q48108' AND footprint_radius_m IS NULL;  -- No. 931 Viñales Valley: the town, the viewpoints, the caves
UPDATE attractions SET footprint_radius_m = 3000 WHERE id = 'icon:Q916382' AND footprint_radius_m IS NULL;  -- No. 486 Sacred Valley (Ollantaytambo): the town and its ruins
UPDATE attractions SET footprint_radius_m = 12000 WHERE id = 'icon:Q212214' AND footprint_radius_m IS NULL;  -- No. 207 Amalfi Coast: Positano to Vietri (Salerno and Sorrento stay outside)
UPDATE attractions SET footprint_radius_m = 14000 WHERE id = 'icon:Q1655349' AND footprint_radius_m IS NULL;  -- No. 18 Santorini: the whole island
UPDATE attractions SET footprint_radius_m = 12000 WHERE id = 'icon:Q6710593' AND footprint_radius_m IS NULL;  -- No. 32 Cappadocia: Göreme, Uçhisar, Ürgüp, Avanos
UPDATE attractions SET footprint_radius_m = 3500 WHERE id = 'icon:Q3630402' AND footprint_radius_m IS NULL;  -- No. 161 Varanasi Ghats: Assi to Raj Ghat
UPDATE attractions SET footprint_radius_m = 5000 WHERE id = 'icon:Q2620036' AND footprint_radius_m IS NULL;  -- No. 195 Nazca Lines: the viewing tower on the highway
UPDATE attractions SET footprint_radius_m = 20000 WHERE id = 'wikidata:Q575365' AND footprint_radius_m IS NULL;  -- No. 853 Doubtful Sound: Deep Cove and the cruise
UPDATE attractions SET footprint_radius_m = 10000 WHERE id = 'icon:Q212205' AND footprint_radius_m IS NULL;  -- No. 576 Nærøyfjord: Gudvangen, Undredal and the fjord boat
UPDATE attractions SET footprint_radius_m = 18000 WHERE id = 'icon:Q812091' AND footprint_radius_m IS NULL;  -- No. 419 Bay of Islands: Paihia, Russell, the Hole in the Rock
UPDATE attractions SET footprint_radius_m = 25000 WHERE id = 'icon:Q2860206' AND footprint_radius_m IS NULL;  -- No. 686 Bazaruto Archipelago: the islands (Vilankulo on the mainland stays outside)
UPDATE attractions SET footprint_radius_m = 30000 WHERE id = 'icon:Q1754342' AND footprint_radius_m IS NULL;  -- No. 863 Mamanuca Islands: the islands (Nadi and Denarau stay outside)
UPDATE attractions SET footprint_radius_m = 32000 WHERE id = 'icon:Q1419813' AND footprint_radius_m IS NULL;  -- No. 921 Roatán: the whole island
UPDATE attractions SET footprint_radius_m = 20000 WHERE id = 'icon:Q5209517' AND footprint_radius_m IS NULL;  -- No. 410 Daintree Rainforest: the ferry, Daintree village, Cape Tribulation
UPDATE attractions SET footprint_radius_m = 12000 WHERE id = 'wikidata:Q5451' AND footprint_radius_m IS NULL;  -- No. 158 Mount Everest: Base Camp, Gorak Shep, Kala Patthar
UPDATE attractions SET footprint_radius_m = 8000 WHERE id = 'icon:Q641588' AND footprint_radius_m IS NULL;  -- No. 188 Arenal Volcano: La Fortuna, the park, the hot springs
UPDATE attractions SET footprint_radius_m = 2500 WHERE id = 'icon:Q1969482' AND footprint_radius_m IS NULL;  -- No. 926 Poás Volcano: the crater viewpoint
UPDATE attractions SET footprint_radius_m = 2000 WHERE id = 'icon:Q613424' AND footprint_radius_m IS NULL;  -- No. 925 Masaya Volcano: the crater rim
UPDATE attractions SET footprint_radius_m = 18000 WHERE id = 'icon:Q1048225' AND footprint_radius_m IS NULL;  -- No. 969 Villarrica Volcano: Pucón and the ski centre
UPDATE attractions SET footprint_radius_m = 6000 WHERE id = 'icon:Q1049338' AND footprint_radius_m IS NULL;  -- No. 922 Santa Ana Volcano: Cerro Verde and the trail
UPDATE attractions SET footprint_radius_m = 5000 WHERE id = 'icon:Q80299' AND footprint_radius_m IS NULL;  -- No. 100 Angel Falls: the viewpoint and the river camp
UPDATE attractions SET footprint_radius_m = 2000 WHERE id = 'icon:Q38120' AND footprint_radius_m IS NULL;  -- No. 300 Kaieteur Falls
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'icon:Q2584261' AND footprint_radius_m IS NULL;  -- No. 384 Kuang Si Falls
UPDATE attractions SET footprint_radius_m = 800 WHERE id = 'icon:Q214924' AND footprint_radius_m IS NULL;  -- No. 564 Rhine Falls: both banks
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'icon:Q777882' AND footprint_radius_m IS NULL;  -- No. 583 Seljalandsfoss
UPDATE attractions SET footprint_radius_m = 800 WHERE id = 'icon:Q1266226' AND footprint_radius_m IS NULL;  -- No. 473 Dunn's River Falls
UPDATE attractions SET footprint_radius_m = 3000 WHERE id = 'icon:Q185362' AND footprint_radius_m IS NULL;  -- No. 617 Mount Sinai and St. Catherine's: the monastery and the summit
UPDATE attractions SET footprint_radius_m = 16000 WHERE id = 'icon:Q607533' AND footprint_radius_m = 2500;  -- No. 674 Lake Manyara: 2.5 km missed the park gate at Mto wa Mbu, 14 km away
UPDATE attractions SET class_ban = 'duplicate' WHERE id = 'wikidata:Q217265' AND name = 'Cappadocia' AND (class_ban IS NULL OR class_ban = '');  -- No. 32 Cappadocia: a second row 2.7 km from the first, same drawing

-- ── B. Places the size of a region: the choices the founder was shown (16)
UPDATE attractions SET lat = -3.13028, lng = -60.02341, footprint_radius_m = 150000 WHERE id = 'wikidata:Q177567';  -- 1 · No. 190 Amazon Rainforest: was a point 260 km up-river → Manaus; 150 km takes in the lodges, the Meeting of Waters, Anavilhanas
UPDATE attractions SET footprint_radius_m = 230000 WHERE id = 'icon:Q157603' AND footprint_radius_m IS NULL;  -- 2 · No. 290 Pantanal: 230 km around its centre takes in Porto Jofre, Poconé and Corumbá (Cuiabá stays outside)
UPDATE attractions SET footprint_radius_m = 110000 WHERE id = 'icon:Q650872' AND footprint_radius_m IS NULL;  -- 3 · No. 235 Okavango Delta: Maun, Moremi, Khwai
UPDATE attractions SET lat = 48.1298, lng = 8.23227, footprint_radius_m = 35000 WHERE id = 'icon:Q4204';  -- 4 · No. 316 Black Forest: Triberg; 35 km takes in Titisee and Freiburg (Strasbourg and Baden-Baden stay outside)
UPDATE attractions SET lat = -22.91083, lng = -68.20014, footprint_radius_m = 70000 WHERE id = 'icon:Q47141';  -- 5 · No. 193 Atacama Desert: was 200 km south of anything → San Pedro de Atacama; 70 km takes in the Moon Valley, the lagoons, El Tatio
UPDATE attractions SET footprint_radius_m = 100000 WHERE id = 'icon:Q11812902' AND footprint_radius_m = 20000;  -- 6 · No. 38 Serengeti: 20 km missed Seronera; 100 km takes in Seronera, Naabi Hill, Lobo, the Mara River
UPDATE attractions SET footprint_radius_m = 70000 WHERE id = 'icon:Q189633' AND footprint_radius_m = 20000;  -- 7 · No. 165 Li River: pinned at Guilin; 20 km missed Yangshuo and Xingping, where the scenery is
UPDATE attractions SET lat = 51.85693, lng = 104.86058, footprint_radius_m = 20000 WHERE id = 'icon:Q5513';  -- 8 · No. 608 Lake Baikal: was mid-lake → Listvyanka (Olkhon Island, 250 km away, stays outside)
UPDATE attractions SET footprint_radius_m = 14000 WHERE id = 'icon:Q15523' AND footprint_radius_m IS NULL;  -- 9 · No. 208 Lake Como: Bellagio, Varenna, Menaggio, Tremezzo (Como town, 25 km away, stays outside: a wider circle would take in Lugano, on another lake)
UPDATE attractions SET lat = 68.14746, lng = 13.61153, footprint_radius_m = 75000 WHERE id = 'icon:Q186822';  -- 10 · No. 310 Lofoten Islands: Leknes, mid-chain; 75 km takes in Svolvær, Reine and Å
UPDATE attractions SET footprint_radius_m = 110000 WHERE id = 'icon:Q1541665' AND footprint_radius_m IS NULL;  -- 11 · No. 269 Ningaloo Reef: Coral Bay and Exmouth
UPDATE attractions SET footprint_radius_m = 100000 WHERE id = 'icon:Q15088317' AND footprint_radius_m IS NULL;  -- 12 · No. 758 Raja Ampat: Waisai, Piaynemo, the dive islands (Sorong, the airport town, stays outside)
UPDATE attractions SET footprint_radius_m = 60000 WHERE id = 'icon:Q1670879' AND footprint_radius_m IS NULL;  -- 13 · No. 929 San Blas Islands: El Porvenir, Cartí, the cays
UPDATE attractions SET footprint_radius_m = 60000 WHERE id = 'icon:Q213237' AND footprint_radius_m IS NULL;  -- 14 · No. 959 Península Valdés: Puerto Pirámides, Punta Norte (Puerto Madryn stays outside)
UPDATE attractions SET footprint_radius_m = 60000 WHERE id = 'icon:Q1810329' AND footprint_radius_m IS NULL;  -- 15 · No. 361 Wahiba Sands: the desert camps
UPDATE attractions SET name = 'Jeju Island', lat = 33.36143, lng = 126.52942, footprint_radius_m = 45000 WHERE id = 'icon:Q122225';  -- 16 · No. 257 Jeju Island: the stamp lived on the Seongsan Sunrise Peak row with a 20 km reach, so Jeju City and Seogwipo were outside → the island's centre, 45 km, and the row takes the island's name
