-- France: pins fixed 2026-12-26 (founder: "put correct stamps to matching correct location"). The list's pins came from
-- Photon/OpenStreetMap by name, and some sat on a same-named place elsewhere (a Polanco in the Philippines, Merano's baths in
-- Sicily). Each was checked against its own town and looked up again by its local name. UPDATE moves a row this list created;
-- INSERT gives a place its own row where it had borrowed another place's. Idempotent; safe to re-run.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/france/d1-france-pins-2026-12-26.sql

UPDATE attractions SET lat = 47.39444, lng = 0.68173 WHERE id = 'icon:place-plumereau' AND source_id = 'place-plumereau' AND country = 'France';  -- 181 Place Plumereau · Tours, Centre-Val de Loire (osm-name; was 48.77655, 1.96128)
UPDATE attractions SET lat = 49.04275, lng = 3.9618 WHERE id = 'icon:Q120494971' AND source_id = 'avenue-de-champagne' AND country = 'France';  -- 247 Avenue de Champagne · Épernay, Grand Est (osm-name; was 48.70312, 2.34399)
UPDATE attractions SET lat = 48.29716, lng = 4.07463 WHERE id = 'icon:troyes-old-town' AND source_id = 'troyes-old-town' AND country = 'France';  -- 260 Troyes Old Town · Troyes, Grand Est (osm-town; was 45.9363, -1.30726)
UPDATE attractions SET lat = 42.5189, lng = 2.45656 WHERE id = 'icon:canigou' AND source_id = 'canigou' AND country = 'France';  -- 464 Canigou · Prades, Occitanie (osm-local-name; was 42.61741, 2.4279)
UPDATE attractions SET lat = 16.0446, lng = -61.6642 WHERE id = 'icon:Q20669795' AND source_id = 'la-soufriere' AND country = 'France';  -- 564 La Soufrière · Saint-Claude, Guadeloupe (hand-approx; was -21.2403, 55.7144)
UPDATE attractions SET lat = 16.2479, lng = -61.1775 WHERE id = 'icon:Q3393693' AND source_id = 'pointe-des-chateaux' AND country = 'France';  -- 566 Pointe des Châteaux · Saint-François, Guadeloupe (hand-approx; was -21.1496, 55.2718)
UPDATE attractions SET lat = -20.9446, lng = 164.6552 WHERE id = 'icon:heart-of-voh' AND source_id = 'heart-of-voh' AND country = 'France';  -- 579 Heart of Voh · Voh, New Caledonia (hand-approx; was 48.88681, 2.34302)

INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:jardin-des-plantes','Jardin des Plantes','garden',48.84404,2.35973,'Paris','France','stamp_art','jardin-des-plantes',400,'page','national','national',NULL,200000);  -- 054 Jardin des Plantes · Paris, Île-de-France (osm-name; was 49.4221, 1.0771) · had borrowed wikidata:Q3162568
UPDATE attractions SET lat = 48.84404, lng = 2.35973 WHERE id = 'icon:jardin-des-plantes';
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:lion-of-belfort','Lion of Belfort','monument',47.63666,6.86458,'Belfort','France','stamp_art','lion-of-belfort',400,'page','national','national',NULL,200000);  -- 284 Lion of Belfort · Belfort, Burgundy-Franche-Comté (osm-local-name; was 48.8344, 2.33245) · had borrowed wikidata:Q3241785
UPDATE attractions SET lat = 47.63666, lng = 6.86458 WHERE id = 'icon:lion-of-belfort';
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:vieux-port','Vieux Port','landmark',43.29458,5.36928,'Marseille','France','stamp_art','vieux-port',400,'page','national','national',NULL,200000);  -- 352 Vieux Port · Marseille, Provence-Alpes-Côte d'Azur (osm-name; was 43.272112, 6.638124) · had borrowed wikidata:Q1813
UPDATE attractions SET lat = 43.29458, lng = 5.36928 WHERE id = 'icon:vieux-port';
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:hermione','Hermione','experience',45.92732,-0.95493,'Rochefort','France','stamp_art','hermione',400,'page','regional','regional',NULL,100000);  -- 526 Hermione · Rochefort, Nouvelle-Aquitaine (osm-name; was 43.5092, -1.4986) · had borrowed wikidata:Q659223
UPDATE attractions SET lat = 45.92732, lng = -0.95493 WHERE id = 'icon:hermione';
