-- Natural wonders and a few compounds reach as far as people really stand; three pins are put right.
-- Founder, 2026-12-30: "lenient enough for fuji and mayon and all other viewpoints out there"; "I want to be lenient enough for taal
-- lake. View points are far but you could see the lake at a distance and that itself earns stamp because people took a journey
-- to get there". Each number below is the farthest place people really stand (named after it), measured from OUR point for the
-- place, plus 5% and 250 m, to the next half kilometre. Positions are OpenStreetMap's, fetched 2026-12-30; the study behind it is
-- docs/research/reports/How close travelers really get.md and the record is scripts/stamp-art/reach/plan-2026-12-30.json.
-- A reach only ever grows (each line is guarded); the three pin lines move a point that was in the wrong place. Idempotent.
-- Works with the server as it is today. Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-view-reach-2026-12-30.sql
-- Check: python3 scripts/stamp-art/pin-audit/verify_sql.py scripts/stamp-art/d1-view-reach-2026-12-30.sql
-- Taal Volcano: 14000 m -> 18000 m. Holds Tagaytay rotunda (12.96 km); Tagaytay Picnic Grove (13.99 km); People's Park in the Sky (16.44 km).
UPDATE attractions SET footprint_radius_m = 18000 WHERE id = 'wikidata:Q818475' AND (footprint_radius_m IS NULL OR footprint_radius_m < 18000);
-- Table Mountain: 3000 m -> 7500 m. Holds Signal Hill (5.03 km); V&A Waterfront (6.63 km).
UPDATE attractions SET footprint_radius_m = 7500 WHERE id = 'icon:Q213360' AND (footprint_radius_m IS NULL OR footprint_radius_m < 7500);
-- Mount Agung: 3000 m -> 16000 m. Holds Lempuyang temple gate (14.61 km).
UPDATE attractions SET footprint_radius_m = 16000 WHERE id = 'icon:mount-agung' AND (footprint_radius_m IS NULL OR footprint_radius_m < 16000);
-- Uluru (Ayers Rock): 400 m -> 4500 m. Holds Cultural Centre (2.5 km); Car sunset viewing area (3.35 km); Talinguru Nyakunytjaku (3.84 km).
UPDATE attractions SET footprint_radius_m = 4500 WHERE id = 'icon:Q33910' AND (footprint_radius_m IS NULL OR footprint_radius_m < 4500);
-- Uluru: 2000 m -> 4500 m. Holds Cultural Centre (2.6 km); Car sunset viewing area (3.41 km); Talinguru Nyakunytjaku (3.84 km).
UPDATE attractions SET footprint_radius_m = 4500 WHERE id = 'icon:uluru' AND (footprint_radius_m IS NULL OR footprint_radius_m < 4500);
-- Old Faithful: 400 m -> 1000 m. Holds Old Faithful Inn (0.25 km); Observation Point (0.56 km).
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'icon:Q858794' AND (footprint_radius_m IS NULL OR footprint_radius_m < 1000);
-- Chocolate Hills: 12000 m -> 14500 m. Holds Chocolate Hills Complex, Carmen (13.11 km).
UPDATE attractions SET footprint_radius_m = 14500 WHERE id = 'icon:Q977422' AND (footprint_radius_m IS NULL OR footprint_radius_m < 14500);
-- El Nido (Bacuit Bay): 8000 m -> 13000 m. Holds Small Lagoon, Miniloc Island (7.94 km); Big Lagoon, Miniloc Island (8.11 km); Matinloc Island (11.88 km).
UPDATE attractions SET footprint_radius_m = 13000 WHERE id = 'icon:Q111483' AND (footprint_radius_m IS NULL OR footprint_radius_m < 13000);
-- Milford Sound: 14000 m -> 17000 m. Holds Stirling Falls (7.91 km); Dale Point (fiord narrows) (11.53 km); St Anne Point (Tasman Sea entrance) (15.62 km).
UPDATE attractions SET footprint_radius_m = 17000 WHERE id = 'icon:Q187197' AND (footprint_radius_m IS NULL OR footprint_radius_m < 17000);
-- Victoria Peak: 400 m -> 1500 m. Holds the Peak Tower (0.79 km). our pin is the summit, which is fenced off; everyone goes to the Peak Tower.
UPDATE attractions SET footprint_radius_m = 1500 WHERE id = 'icon:Q17541' AND (footprint_radius_m IS NULL OR footprint_radius_m < 1500);
-- Mayon Volcano: 16000 m -> 20500 m. Holds Cagsawa Ruins (10.22 km); Ligñon Hill (11.68 km); Daraga Church (12.23 km); Kawa-Kawa Hill (14.66 km); Legazpi Boulevard, north end (16.15 km); Legazpi Boulevard, south end (17.37 km). the tourism office lists 17 viewing sites, the farthest given as 19.7 km; Legazpi Boulevard (16.2 to 17.4 km) is outside today.
UPDATE attractions SET footprint_radius_m = 20500 WHERE id = 'icon:Q1484' AND (footprint_radius_m IS NULL OR footprint_radius_m < 20500);
-- Mount Kanlaon: 3000 m -> 12500 m. Holds Canlaon City (9.88 km); Mambukal Resort (11.45 km). reached 3 km, all of it inside the 4 km closed zone (6 km since 22 Dec 2026); the lawful towns now count.
UPDATE attractions SET footprint_radius_m = 12500 WHERE id = 'icon:Q1723814' AND (footprint_radius_m IS NULL OR footprint_radius_m < 12500);
-- Bulusan Volcano: 3000 m -> 10500 m. Holds Bulusan Lake (5.12 km); Irosin (7.61 km); Bulusan (9.46 km). reached 3 km, all of it inside the 4 km closed zone; the lake and the towns now count.
UPDATE attractions SET footprint_radius_m = 10500 WHERE id = 'icon:Q473435' AND (footprint_radius_m IS NULL OR footprint_radius_m < 10500);
-- Sakurajima: 400 m -> 10000 m. Holds Arimura Lava Observatory (3.46 km); Sakurajima Ferry Terminal (9.2 km). reached 400 m at the crater; nobody may come within 2 km. The ferry terminal is the Kagoshima side.
UPDATE attractions SET footprint_radius_m = 10000 WHERE id = 'wikidata:Q128841' AND (footprint_radius_m IS NULL OR footprint_radius_m < 10000);
-- Mount Merapi: 3000 m -> 10000 m. Holds Kaliurang (4.55 km); Ketep Pass (8.97 km). trails to the top shut since 2018.
UPDATE attractions SET footprint_radius_m = 10000 WHERE id = 'icon:mount-merapi' AND (footprint_radius_m IS NULL OR footprint_radius_m < 10000);
-- Mount Aso: 3000 m -> 14000 m. Holds Aso Volcano Museum (3.99 km); Kusasenri (4.16 km); Daikanbo (12.9 km). crater closed in 2026; Daikanbo is the classic lookout on the rim of the caldera.
UPDATE attractions SET footprint_radius_m = 14000 WHERE id = 'icon:mount-aso' AND (footprint_radius_m IS NULL OR footprint_radius_m < 14000);
-- Mount Batur: 3000 m -> 6000 m. Holds Penelokan (5.17 km).
UPDATE attractions SET footprint_radius_m = 6000 WHERE id = 'icon:mount-batur' AND (footprint_radius_m IS NULL OR footprint_radius_m < 6000);
-- Mount Whitney: 400 m -> 20500 m. Holds Whitney Portal (5.91 km); Lone Pine (19.08 km). reached 400 m at the summit.
UPDATE attractions SET footprint_radius_m = 20500 WHERE id = 'wikidata:Q235539' AND (footprint_radius_m IS NULL OR footprint_radius_m < 20500);
-- Aconcagua: 400 m -> 21500 m. Holds Plaza de Mulas (4.36 km); Horcones visitor centre (20.08 km). reached 400 m at the summit (6,961 m).
UPDATE attractions SET footprint_radius_m = 21500 WHERE id = 'icon:Q39739' AND (footprint_radius_m IS NULL OR footprint_radius_m < 21500);
-- Mount Toubkal: 400 m -> 10000 m. Holds Refuge du Toubkal (2.05 km); Aroumd (7.09 km); Imlil (9.13 km). reached 400 m at the summit.
UPDATE attractions SET footprint_radius_m = 10000 WHERE id = 'icon:Q503433' AND (footprint_radius_m IS NULL OR footprint_radius_m < 10000);
-- Jade Dragon Snow Mountain: 400 m -> 11500 m. Holds Blue Moon Valley (7.47 km); Yak Meadow (10.37 km). reached 400 m at the summit.
UPDATE attractions SET footprint_radius_m = 11500 WHERE id = 'wikidata:Q1465660' AND (footprint_radius_m IS NULL OR footprint_radius_m < 11500);
-- Mount Vesuvius: 400 m -> 11000 m. Holds Herculaneum archaeological site (7.17 km); Pompeii archaeological park (9.6 km). reached 400 m at the crater.
UPDATE attractions SET footprint_radius_m = 11000 WHERE id = 'icon:Q524' AND (footprint_radius_m IS NULL OR footprint_radius_m < 11000);
-- Mount Apo: 400 m -> 11500 m. Holds Lake Agco (6.23 km); Kapatagan (10.31 km). reached 400 m at the summit.
UPDATE attractions SET footprint_radius_m = 11500 WHERE id = 'wikidata:Q455963' AND (footprint_radius_m IS NULL OR footprint_radius_m < 11500);
-- Kinabalu Park (Mount Kinabalu): 10000 m -> 13000 m. Holds Kundasang (10.08 km); Pekan Nabalu (11.79 km).
UPDATE attractions SET footprint_radius_m = 13000 WHERE id = 'icon:Q60967' AND (footprint_radius_m IS NULL OR footprint_radius_m < 13000);
-- Yushan: 3000 m -> 15500 m. Holds Tataka (7.17 km); Zhushan Station (14.4 km).
UPDATE attractions SET footprint_radius_m = 15500 WHERE id = 'icon:yushan' AND (footprint_radius_m IS NULL OR footprint_radius_m < 15500);
-- Hallasan National Park: 2500 m -> 9500 m. Holds Eorimok (4.49 km); Yeongsil (5.75 km); Gwaneumsa (6.3 km); Seongpanak (8.34 km). the four trailheads.
UPDATE attractions SET footprint_radius_m = 9500 WHERE id = 'icon:Q5642786' AND (footprint_radius_m IS NULL OR footprint_radius_m < 9500);
-- Mount Fitz Roy: 12000 m -> 14500 m. Holds El Chaltén (13.24 km).
UPDATE attractions SET footprint_radius_m = 14500 WHERE id = 'icon:Q215138' AND (footprint_radius_m IS NULL OR footprint_radius_m < 14500);
-- Mount Bromo: 5000 m -> 6500 m. Holds Penanjakan sunrise viewpoint (5.53 km). two measurements, 4.4 and 5.5 km; the larger is used.
UPDATE attractions SET footprint_radius_m = 6500 WHERE id = 'icon:Q679590' AND (footprint_radius_m IS NULL OR footprint_radius_m < 6500);
-- Kīlauea: 400 m -> 4500 m. Holds Uēkahuna (1.61 km); Keanakakoi Crater (2.07 km); Volcano House (3.51 km); Kilauea Visitor Center (3.67 km). Halemaʻumaʻu crater; our pin sat 18 km to the south-west, so nobody at the crater could stamp it.
UPDATE attractions SET lat = 19.40649, lng = -155.2821, footprint_radius_m = 4500 WHERE id = 'icon:kilauea';
-- Pikes Peak: 400 m -> 12000 m. Holds Cascade, where our pin was (9.24 km); Manitou Springs (11.1 km). the summit; our pin sat 9 km away in Cascade, so the summit house was out of reach.
UPDATE attractions SET lat = 38.8404, lng = -105.04395, footprint_radius_m = 12000 WHERE id = 'wikidata:Q665321';
-- Pyramids of Giza & Great Sphinx: 400 m -> 2000 m. Holds Panorama Point II (desert viewpoint) (1.36 km). reached 400 m from a pin near the Sphinx: the Great Pyramid entrance, 660 m away, was out of reach.
UPDATE attractions SET footprint_radius_m = 2000 WHERE id = 'icon:Q130958' AND (footprint_radius_m IS NULL OR footprint_radius_m < 2000);
-- Alhambra: 400 m -> 700 m. Holds Mirador de San Nicolás (0.65 km). the palaces and gardens run 740 m end to end.
UPDATE attractions SET footprint_radius_m = 700 WHERE id = 'icon:Q47476' AND (footprint_radius_m IS NULL OR footprint_radius_m < 700);
-- Borobudur: 400 m -> 700 m. Holds Museum Borobudur, inside the temple park (0.45 km). the temple park is wider than 400 m.
UPDATE attractions SET footprint_radius_m = 700 WHERE id = 'icon:Q42798' AND (footprint_radius_m IS NULL OR footprint_radius_m < 700);
-- Colosseum: the pin moves to the centre of the arena; our pin sat 302 m to the south-east, so the Forum side was out of reach.
UPDATE attractions SET lat = 41.89019, lng = 12.49242 WHERE id = 'curated:italy-rome-colosseum';
