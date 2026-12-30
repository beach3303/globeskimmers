-- Big Bear Lake gets its own place (found 2026-12-30: a member stood at the lake on Dec 26 and was offered no stamp).
-- The US list had tied the lake's drawing to "Big Bear Discovery Center", a visitor centre on the north shore, by name:
-- the lake could only be stamped within 250 m of that building. The lake now has its own row at the reservoir's centre
-- (OpenStreetMap: 34.25336, -116.93217; the lake runs 10 km east to west), with a reach of 6.5 km that takes in the dam,
-- the Village, Fawnskin, Boulder Bay and the east end. The Discovery Center goes back to being a listing only. The last
-- line is a small index, so the app can find every big place (reach over 2 km) cheaply. Idempotent.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-big-bear-lake-2026-12-30.sql
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:big-bear-lake','Big Bear Lake','lake',34.25336,-116.93217,'Big Bear Lake','United States','stamp_art','big-bear-lake',6500,'page','regional','regional',NULL,100000);
UPDATE attractions SET founder_scope = NULL WHERE id = 'wikidata:Q14681600';
CREATE INDEX IF NOT EXISTS idx_attractions_bigreach ON attractions (footprint_radius_m) WHERE footprint_radius_m > 2000;
