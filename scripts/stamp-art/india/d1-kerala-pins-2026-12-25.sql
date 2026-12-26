-- Kerala Backwaters and Kumarakom: pins a traveler can actually reach (2026-12-25).
-- A member stood at Alappuzha's Finishing Point on 2026-12-16 (GPS accuracy under 20 m) and was refused
-- "Kerala Backwaters" twice: its pin was Wikidata's point 39 km north, near Kochi, with the 250 m default reach.
-- Kumarakom's pin sat 2.4 km north of the village, also with 250 m.
-- Kerala Backwaters → Punnamada, the houseboat hub (Finishing Point 1.5 km, Uday Backwater Resort 1.4 km,
-- Alappuzha town 2.4 km). Kumarakom → the village centre (OpenStreetMap), covering the lakeshore resorts.
-- 2500 m is the widest reach a photo's location can prove (the photo search box is ±2.5 km).
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/india/d1-kerala-pins-2026-12-25.sql
UPDATE attractions SET lat = 9.5150, lng = 76.3540, footprint_radius_m = 2500 WHERE id = 'icon:Q666519';
UPDATE attractions SET lat = 9.5961, lng = 76.4305, footprint_radius_m = 2500 WHERE id = 'wikidata:Q3521576';
SELECT id, name, lat, lng, footprint_radius_m FROM attractions WHERE id IN ('icon:Q666519', 'wikidata:Q3521576');
