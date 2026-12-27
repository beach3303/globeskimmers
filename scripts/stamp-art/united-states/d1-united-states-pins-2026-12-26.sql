-- United States: five pins fixed before their new art goes live (2026-12-26, the 80 redraws).
-- The 12-25 audit only caught pins outside their own state; these sat inside it, on the wrong spot.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/united-states/d1-united-states-pins-2026-12-26.sql
-- Idempotent; safe to re-run.

-- 1412 Big Spring (Van Buren, Missouri) was pinned on Neosho's Big Spring Park, 300 km west. Its own row, at the spring;
-- Neosho's city park goes back to how it was before the 12-16 list promoted it.
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:big-spring','Big Spring','spring',36.95219,-90.99432,'Van Buren','United States','stamp_art','big-spring',400,'page','regional','regional',NULL,100000);
UPDATE attractions SET lat = 36.95219, lng = -90.99432 WHERE id = 'icon:big-spring' AND source_id = 'big-spring';
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q4906430' AND founder_scope = 'regional';

-- 1565 Sam Houston Statue was pinned on the Sam Houston Memorial Museum, 7 km north. Its own row, at the statue on I-45;
-- the museum goes back to how it was.
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:sam-houston-statue','Sam Houston Statue','statue',30.66119,-95.51071,'Huntsville','United States','stamp_art','sam-houston-statue',400,'page','regional','regional',NULL,100000);
UPDATE attractions SET lat = 30.66119, lng = -95.51071 WHERE id = 'icon:sam-houston-statue' AND source_id = 'sam-houston-statue';
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q68078694' AND founder_scope = 'regional';

-- 1504 Black Mesa was pinned on Black Mesa State Park (Lake Carl Etling), 14 km from the mesa. Its own row, at the summit
-- marker, Oklahoma's highest point; the state park goes back to how it was.
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:black-mesa','Black Mesa','mountain',36.9319,-102.99761,'Kenton','United States','stamp_art','black-mesa',3000,'page','regional','regional',NULL,100000);
UPDATE attractions SET lat = 36.9319, lng = -102.99761 WHERE id = 'icon:black-mesa' AND source_id = 'black-mesa';
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q4921274' AND founder_scope = 'regional';

-- 2576 Lake Chelan sat at Stehekin, the boat-only village 75 km up the lake. Moved to Chelan's lakefront (Don Morse Park).
UPDATE attractions SET lat = 47.84335, lng = -120.02545 WHERE id = 'icon:lake-chelan' AND source_id = 'lake-chelan' AND country = 'United States';

-- 1717 Dinosaur National Monument sat in the empty middle of the monument in Colorado. Moved to the Quarry Exhibit Hall
-- (the wall of bones, Jensen, Utah), where visitors are.
UPDATE attractions SET lat = 40.44055, lng = -109.30125 WHERE id = 'wikidata:Q1226698' AND name = 'Dinosaur National Monument';
