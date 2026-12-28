-- Li River (first thousand No. 165), one correction to the reach file of the same day. Its point was Guilin city, and the
-- 70 km circle that reaches Yangshuo from there also takes in the Longji Rice Terraces, 55 km north and nowhere near the river.
-- The point moves to Xingping, on the river between Guilin and Yangshuo (the view on the 20-yuan note); 47 km from there takes
-- in Guilin's riverfront, the cruise, Xingping and Yangshuo, and leaves the terraces out. Idempotent.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-li-river-2026-12-28.sql
UPDATE attractions SET lat = 24.91985, lng = 110.52784, footprint_radius_m = 47000 WHERE id = 'icon:Q189633';
