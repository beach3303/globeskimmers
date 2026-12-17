-- Stamp audit, 2026-12-16 (list ↔ index ↔ database ↔ art, both series). Idempotent. Run once:
--   npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/d1-audit-fixes-2026-12-16.sql
-- 1. Balangiga Bells (PH 358) were pinned at F.E. Warren Air Force Base, Wyoming (where the bells sat until 2018).
--    They are back at the church in Balangiga, Eastern Samar (Google Places, 2026-12-16).
UPDATE attractions SET lat=11.10956, lng=125.38554, footprint_radius_m=400 WHERE id='icon:Q4850035';
-- 2. Two Beijing rows were both named "Summer Palace". icon:Q4132 (39.9975,116.2689) is the Summer Palace (Yiheyuan);
--    icon:Q907894 (40.0120,116.3068) is the Old Summer Palace (Yuanmingyuan) and carries the old-summer-palace art.
UPDATE attractions SET name='Old Summer Palace (Yuanmingyuan)' WHERE id='icon:Q907894' AND name='Summer Palace';
-- 3. The Terracotta Army exists twice as a world-scope row: curated:china-terracotta-army (carries the art by name) and
--    wikidata:Q47672 "Army of Terracotta Warriors and Horses", 500 m apart. One place, one stamp: the Wikidata twin steps
--    down to local. Existing stamps keep their row; nothing is deleted. (Delete this line if you want both to stay.)
UPDATE attractions SET founder_scope='local', scope='local' WHERE id='wikidata:Q47672';
-- 4. Changbai Mountain (CN 586) had no Chinese-side row: the list pointed at Mount Paektu, North Korea. The Chinese side,
--    Tianchi (Heaven Lake) from Antu County, Jilin (Google Places, 2026-12-16). The world-set art changbai-mountain resolves by name.
INSERT OR IGNORE INTO attractions (id,name,category,lat,lng,city,country,source,source_id,footprint_radius_m,tier,scope,founder_scope,qid,popularity) VALUES ('icon:changbai-mountain','Changbai Mountain','mountain',42.01823,128.05920,'Antu','China','stamp_art','changbai-mountain',3000,'page','national','national',NULL,150000);
-- 5. (2026-12-17, the Greece list) wikidata:Q1231816 "Plaka" (Athens, world) sat in Tzoumerka, Epirus; the Plaka under the Acropolis.
UPDATE attractions SET lat=37.9725, lng=23.7300 WHERE id='wikidata:Q1231816' AND lat>39;
