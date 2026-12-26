-- United Arab Emirates: pins fixed 2026-12-26 (founder: "put correct stamps to matching correct location"). The list's pins came from
-- Photon/OpenStreetMap by name, and some sat on a same-named place elsewhere (a Polanco in the Philippines, Merano's baths in
-- Sicily). Each was checked against its own town and looked up again by its local name. UPDATE moves a row this list created;
-- INSERT gives a place its own row where it had borrowed another place's. Idempotent; safe to re-run.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/uae/d1-uae-pins-2026-12-26.sql

UPDATE attractions SET lat = 24.48051, lng = 52.31463 WHERE id = 'icon:delma-island' AND source_id = 'delma-island' AND country = 'United Arab Emirates';  -- 041 Delma Island · Al Dhafra, Abu Dhabi (osm-local-name; was 24.21351, 52.59031)
UPDATE attractions SET lat = 25.48628, lng = 55.66318 WHERE id = 'icon:ed-dur-archaeological-site' AND source_id = 'ed-dur-archaeological-site' AND country = 'United Arab Emirates';  -- 111 Ed-Dur Archaeological Site · Umm Al Quwain, Umm Al Quwain (osm-local-name; was 25.1966, 55.24159)
UPDATE attractions SET lat = 25.86822, lng = 56.01457 WHERE id = 'icon:suwaidi-pearl-farm' AND source_id = 'suwaidi-pearl-farm' AND country = 'United Arab Emirates';  -- 117 Suwaidi Pearl Farm · Al Rams, Ras Al Khaimah (osm-town; was 24.44134, 54.41771)
UPDATE attractions SET lat = 25.30498, lng = 56.16502 WHERE id = 'icon:masafi-friday-market' AND source_id = 'masafi-friday-market' AND country = 'United Arab Emirates';  -- 131 Masafi Friday Market · Masafi, Fujairah (osm-town; was 25.57757, 56.26127)
