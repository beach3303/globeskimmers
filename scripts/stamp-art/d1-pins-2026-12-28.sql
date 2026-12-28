-- Pins and rows put right, 2026-12-28 (founder 12-25: "put correct stamps to matching correct location"; 12-27: "let's help everything ship").
-- India and Japan (907 live places) had never had the town check the other countries got. Each live pin was measured against its own
-- town, every flag was read by hand, and each corrected spot was confirmed on OpenStreetMap, Wikidata or Wikipedia.
--   India: 25 of 506 places.  Japan: 19 of 450.  Plus two first-thousand fixes (Doi Suthep, Banaue Rice Terraces).
-- Three kinds of fix. UPDATE … lat/lng moves a row this list created to where the place is. INSERT gives a place its own row where
-- the list had tied it to a same-named place in another city (Delhi's Jama Masjid on Agra's, Kyoto's Gion on Fukuoka's). Where the
-- right row already existed, nothing moves: the drawing is re-tied to it in the app (scripts/stamp-art/<country>/art-index.json).
-- Idempotent; safe to run twice.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-pins-2026-12-28.sql

-- ── INDIA ── rows this list created, moved to the place (11)
UPDATE attractions SET lat = 31.99187, lng = 77.50974 WHERE id = 'icon:kheerganga-trek' AND country = 'India';  -- 096 Kheerganga Trek · Parvati Valley, Himachal Pradesh (wikidata; was 32.01, 77.44)
UPDATE attractions SET lat = 25.11602, lng = 73.47194 WHERE id = 'icon:Q12448686' AND country = 'India';  -- 149 Ranakpur Jain Temple · Pali, Rajasthan (osm; was 25.135, 73.447)
UPDATE attractions SET lat = 26.86988, lng = 70.78512, footprint_radius_m = 1500 WHERE id = 'icon:kuldhara-abandoned-village' AND country = 'India';  -- 168 Kuldhara Abandoned Village · Jaisalmer, Rajasthan (osm; was 15.59113, 74.29888)
UPDATE attractions SET lat = 28.05584, lng = 75.14839, footprint_radius_m = 800 WHERE id = 'icon:mandawa-havelis' AND country = 'India';  -- 171 Mandawa Havelis · Mandawa, Rajasthan (osm; was 18.803, 72.88074)
UPDATE attractions SET lat = 14.09362, lng = 74.48383, footprint_radius_m = 500 WHERE id = 'icon:murudeshwar-temple' AND country = 'India';  -- 304 Murudeshwar Temple · Murudeshwar, Karnataka (wikipedia; was 12.92725, 77.5734)
UPDATE attractions SET lat = 10.17441, lng = 78.77982, footprint_radius_m = 1000 WHERE id = 'icon:chettinad-mansions' AND country = 'India';  -- 369 Chettinad Mansions · Karaikudi, Tamil Nadu (osm; was 10.07384, 77.06217)
UPDATE attractions SET lat = 13.12557, lng = 75.27482, footprint_radius_m = 8000 WHERE id = 'icon:kudremukh' AND country = 'India';  -- 396 Kudremukh · Chikmagalur, Karnataka (osm; was 13.25397, 75.18309)
UPDATE attractions SET lat = 27.0511, lng = 88.25853, footprint_radius_m = 1500 WHERE id = 'icon:darjeeling-tea-gardens' AND country = 'India';  -- 407 Darjeeling Tea Gardens · Darjeeling, West Bengal (osm; was 23.23543, 77.40111)
UPDATE attractions SET lat = 22.6, lng = 88.3614, footprint_radius_m = 500, qid = 'Q3200363' WHERE id = 'icon:Q79071969' AND country = 'India';  -- 419 Kumartuli · Kolkata, West Bengal (wikipedia; was 26.51639, 88.24278, a same-named place in North Bengal whose Wikidata number the row carried; Kolkata's is Q3200363)
UPDATE attractions SET lat = 22.90417, lng = 86.21639, footprint_radius_m = 6000 WHERE id = 'icon:dalma-wildlife-sanctuary' AND country = 'India';  -- 444 Dalma Wildlife Sanctuary · Jamshedpur, Jharkhand (wikidata; was 21.12989, 70.95722)
UPDATE attractions SET lat = 27.25257, lng = 88.77726 WHERE id = 'icon:zuluk-silk-route' AND country = 'India';  -- 477 Zuluk Silk Route · Zuluk, Sikkim (osm; was 21.23634, 81.68602)

-- ── INDIA ── places that get their own row; each had been tied to a same-named place elsewhere, or shared another place's row (7)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:jama-masjid-rooftop-karims-lane','Jama Masjid Rooftop & Karim''s Lane','district',28.64943,77.23374,'Old Delhi','India','stamp_art','jama-masjid-rooftop-karims-lane',300,'page','regional','regional',NULL,100000);  -- 027 Jama Masjid Rooftop & Karim's Lane · Old Delhi, Delhi (osm; had shared the mosque's own row, wikidata:Q233678)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:kalka-shimla-toy-train','Kalka-Shimla Toy Train','experience',31.10247,77.16006,'Shimla','India','stamp_art','kalka-shimla-toy-train',400,'page','national','national',NULL,200000);  -- 051 Kalka-Shimla Toy Train · Shimla, Himachal Pradesh (osm; had borrowed wikidata:Q1639512)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:partition-museum','Partition Museum','museum',31.6257,74.87905,'Amritsar','India','stamp_art','partition-museum',400,'page','regional','regional',NULL,100000);  -- 083 Partition Museum · Amritsar, Punjab (osm; had borrowed wikidata:Q120913042)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:jag-mandir','Jag Mandir','palace',24.56748,73.67807,'Udaipur','India','stamp_art','jag-mandir',400,'page','national','national',NULL,200000);  -- 141 Jag Mandir · Udaipur, Rajasthan (osm; had borrowed wikidata:Q3160448)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:clock-tower-sardar-market','Clock Tower & Sardar Market','market',26.29481,73.02386,'Jodhpur','India','stamp_art','clock-tower-sardar-market',400,'page','regional','regional',NULL,100000);  -- 162 Clock Tower & Sardar Market · Jodhpur, Rajasthan (osm; had borrowed wikidata:Q28170038)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:shirdi-sai-baba-temple','Shirdi Sai Baba Temple','temple',19.76681,74.47544,'Shirdi','India','stamp_art','shirdi-sai-baba-temple',600,'page','national','national',NULL,200000);  -- 195 Shirdi Sai Baba Temple · Shirdi, Maharashtra (osm; had borrowed wikidata:Q7498348)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:vishwa-shanti-stupa-rajgir','Vishwa Shanti Stupa Rajgir','monument',25.00451,85.44453,'Rajgir','India','stamp_art','vishwa-shanti-stupa-rajgir',400,'page','regional','regional',NULL,100000);  -- 434 Vishwa Shanti Stupa Rajgir · Rajgir, Bihar (osm; had borrowed wikidata:Q2090440)

-- ── INDIA ── places whose right row was already in the database (7): only its footprint is set where it had none
-- 006 Jama Masjid · Old Delhi, Delhi: now on wikidata:Q233678 'Jama Masjid' (no database change; was on wikidata:Q6127147)
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q1849858' AND footprint_radius_m IS NULL;  -- 007 Akshardham Temple · New Delhi, Delhi (the row that is this place; was on wikidata:Q1852046)
UPDATE attractions SET footprint_radius_m = 800 WHERE id = 'wikidata:Q437425' AND footprint_radius_m IS NULL;  -- 050 Shimla Mall Road & The Ridge · Shimla, Himachal Pradesh (the row that is this place; was on wv:mussoorie-the-mall-road)
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'wikidata:Q6732911' AND footprint_radius_m IS NULL;  -- 233 Mahalaxmi Temple · Mumbai, Maharashtra (the row that is this place; was on wikidata:Q6732910)
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'wikidata:Q2767976' AND footprint_radius_m IS NULL;  -- 381 Srisailam Temple · Srisailam, Andhra Pradesh (the row that is this place; was on icon:srisailam-temple)
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'wikidata:Q1678260' AND footprint_radius_m IS NULL;  -- 409 Jagannath Temple Puri · Puri, Odisha (the row that is this place; was on icon:jagannath-temple-puri)
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'wikidata:Q3498218' AND footprint_radius_m IS NULL;  -- 429 Dhauli Shanti Stupa · Bhubaneswar, Odisha (the row that is this place; was on wikidata:Q2090440)

-- ── INDIA ── this list's own row retired where the right row already existed (2)
UPDATE attractions SET class_ban = 'duplicate', founder_scope = NULL WHERE id = 'icon:srisailam-temple' AND source = 'stamp_art' AND country = 'India';  -- 381 Srisailam Temple · Srisailam, Andhra Pradesh (this list's own row, pinned at 9.67194, 76.56124; wikidata:Q2767976 is the place)
UPDATE attractions SET class_ban = 'duplicate', founder_scope = NULL WHERE id = 'icon:jagannath-temple-puri' AND source = 'stamp_art' AND country = 'India';  -- 409 Jagannath Temple Puri · Puri, Odisha (this list's own row, pinned at 17.64789, 83.13829; wikidata:Q1678260 is the place)

-- ── INDIA ── rows in other cities that the list had made stampable by mistake go back to what they were (4)
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q120913042' AND founder_scope = 'regional';  -- Delhi's Partition Museum, promoted for Amritsar's (083)
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q28170038' AND founder_scope = 'regional';  -- Anantapur's clock tower, promoted for Jodhpur's (162)
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q7498348' AND founder_scope = 'national';  -- a Shirdi Sai Baba temple in Chennai, promoted for Shirdi's own (195)
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q6732910' AND founder_scope = 'regional';  -- Kolhapur's Mahalaxmi Temple, promoted for Mumbai's (233)

-- ── JAPAN ── rows this list created, moved to the place (12)
UPDATE attractions SET lat = 27.08476, lng = 142.19864, footprint_radius_m = 6000 WHERE id = 'icon:ogasawara-islands' AND country = 'Japan';  -- 045 Ogasawara Islands · Chichijima, Tokyo (osm; was 24.78033, 141.32059)
UPDATE attractions SET lat = 36.44383, lng = 138.53249 WHERE id = 'icon:mount-asama-onioshidashi' AND country = 'Japan';  -- 100 Mount Asama & Onioshidashi · Tsumagoi, Gunma (osm; was 35.72005, 139.10226)
UPDATE attractions SET lat = 36.66142, lng = 138.18766 WHERE id = 'icon:zenko-ji' AND country = 'Japan';  -- 112 Zenko-ji · Nagano, Nagano (osm; was 35.71229, 139.74919)
UPDATE attractions SET lat = 37.39554, lng = 136.90359, footprint_radius_m = 800 WHERE id = 'icon:wajima-morning-market' AND country = 'Japan';  -- 150 Wajima Morning Market · Wajima, Ishikawa (osm; was 41.77224, 140.72482)
UPDATE attractions SET lat = 33.68162, lng = 135.34469 WHERE id = 'icon:shirahama-beach' AND country = 'Japan';  -- 229 Shirahama Beach · Shirahama, Wakayama (osm; was 35.18915, 139.01197)
UPDATE attractions SET lat = 35.37119, lng = 133.54317 WHERE id = 'icon:mount-daisen' AND country = 'Japan';  -- 280 Mount Daisen · Daisen, Tottori (osm; was 35.08109, 138.97341)
UPDATE attractions SET lat = 36.21349, lng = 133.31151, footprint_radius_m = 12000 WHERE id = 'icon:oki-islands' AND country = 'Japan';  -- 284 Oki Islands · Oki, Shimane (osm; was 26.52, 128.053)
UPDATE attractions SET lat = 33.85358, lng = 134.09429 WHERE id = 'icon:mount-tsurugi' AND country = 'Japan';  -- 305 Mount Tsurugi · Miyoshi, Tokushima (osm; was 42.84871, 142.88506)
UPDATE attractions SET lat = 34.07506, lng = 134.55457 WHERE id = 'icon:tokushima-castle-site' AND country = 'Japan';  -- 310 Tokushima Castle Site · Tokushima, Tokushima (osm; was 33.63468, 134.37568)
UPDATE attractions SET lat = 31.94041, lng = 130.78002 WHERE id = 'icon:kirishima-open-air-museum' AND country = 'Japan';  -- 365 Kirishima Open-Air Museum · Yusui, Kagoshima (osm; was 35.24428, 139.05208)
UPDATE attractions SET lat = 39.001361, lng = 141.099889 WHERE id = 'icon:chuson-ji-golden-hall' AND country = 'Japan';  -- 424 Chuson-ji Golden Hall · Hiraizumi, Iwate (wikidata; was 35.05504, 135.66963)
UPDATE attractions SET lat = 39.69995, lng = 141.15001 WHERE id = 'icon:morioka-castle-site' AND country = 'Japan';  -- 437 Morioka Castle Site · Morioka, Iwate (wikipedia; was 33.16098, 130.40118)

-- ── JAPAN ── places that get their own row; each had been tied to a same-named place elsewhere (3)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:shiraito-falls','Shiraito Falls','waterfall',35.31299,138.58722,'Fujinomiya','Japan','stamp_art','shiraito-falls',400,'page','national','national',NULL,200000);  -- 111 Shiraito Falls · Fujinomiya, Shizuoka (osm; had borrowed wikidata:Q11580293)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:gion','Gion','district',35.00469,135.7784,'Kyoto','Japan','stamp_art','gion',600,'page','world','world',NULL,500000);  -- 172 Gion · Kyoto, Kyoto (osm; had borrowed wikidata:Q926312)
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:sand-museum-tottori','Sand Museum Tottori','museum',35.53965,134.23834,'Tottori','Japan','stamp_art','sand-museum-tottori',400,'page','regional','regional',NULL,100000);  -- 281 Sand Museum Tottori · Tottori, Tottori (osm; had borrowed wikidata:Q780905)

-- ── JAPAN ── places whose right row was already in the database (4): only its footprint is set where it had none
-- 010 Shinjuku Gyoen · Shinjuku, Tokyo: now on curated:japan-tokyo-shinjuku-gyoen-national-garden 'Shinjuku Gyoen National Garden' (no database change; was on wikidata:Q776863)
UPDATE attractions SET footprint_radius_m = 300 WHERE id = 'wikidata:Q111973' AND footprint_radius_m IS NULL;  -- 020 Tokyo Metropolitan Government Building · Shinjuku, Tokyo (the row that is this place; was on curated:japan-tokyo-tokyo-metropolitan-government-building)
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'wikidata:Q249139' AND footprint_radius_m IS NULL;  -- 026 Zojo-ji · Minato, Tokyo (the row that is this place; was on curated:japan-tokyo-z-j-ji)
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'wikidata:Q1457787' AND footprint_radius_m IS NULL;  -- 058 Hase-dera · Kamakura, Kanagawa (the row that is this place; was on icon:Q1457787)

-- ── JAPAN ── this list's own row retired where the right row already existed (1)
UPDATE attractions SET class_ban = 'duplicate', founder_scope = NULL WHERE id = 'icon:Q1457787' AND source = 'stamp_art' AND country = 'Japan';  -- 058 Hase-dera · Kamakura, Kanagawa (this list's own row, pinned at 34.53583, 135.90694; wikidata:Q1457787 is the place)

-- ── JAPAN ── a row elsewhere that the list had made stampable by mistake goes back to what it was (1)
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q11580293' AND founder_scope = 'national';  -- Karuizawa's Shiraito Falls, promoted for Fujinomiya's (111)

-- ── THE FIRST THOUSAND ──
-- No. 741 Doi Suthep was two live rows 50 m apart showing one drawing, so a member could collect it twice under two names.
-- The row with the place's own record stays; the other is retired (nothing is deleted; stamps already made are untouched).
UPDATE attractions SET class_ban = 'duplicate' WHERE id = 'icon:wat-phra-that-doi-suthep' AND name = 'Wat Phra That Doi Suthep';
UPDATE attractions SET footprint_radius_m = 400 WHERE id = 'icon:Q1517698' AND footprint_radius_m IS NULL;
-- No. 66 Banaue Rice Terraces sat on Wikidata's point, which is Batad (8 km east, a separate stamp), with a 250 m reach: it could
-- not be earned at Banaue at all. Moved to the terraces beside Banaue town (OpenStreetMap), with a 3 km reach for the viewpoints.
UPDATE attractions SET lat = 16.92301, lng = 121.06161, footprint_radius_m = 3000 WHERE id = 'icon:Q826551' AND country = 'Philippines';  -- was 16.934722, 121.134722
