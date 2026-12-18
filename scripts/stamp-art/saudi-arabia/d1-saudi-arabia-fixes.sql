-- Saudi Arabia: coordinate fix found while building the destination list of 2026-12-18. Idempotent. Founder runs once:
--   npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/saudi-arabia/d1-saudi-arabia-fixes.sql
-- The stampable row for Edge of the World (icon:Q3071063, founder_scope national) sits at 19.914364,45.251864 — near Al-Faw,
-- about 560 km south of the cliff. The cliff-top viewpoint of Jebel Fihrayn is at 24.9436,45.9884 (the DB's own local row
-- curated:saudi-arabia-edge-of-the-world-jebel-fihrayn agrees to within 13 km at 24.9333,46.1167). Until this runs, a member
-- standing at the Edge of the World cannot stamp it.
UPDATE attractions SET lat=24.9436, lng=45.9884 WHERE id='icon:Q3071063' AND lat < 21; -- 003 Edge of the World (Jebel Fihrayn)
