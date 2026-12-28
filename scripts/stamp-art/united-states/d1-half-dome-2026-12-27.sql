-- Half Dome: one stamp, the first thousand's (founder 2026-12-27, shown both drawings side by side: "let's do A").
-- First-thousand No. 174 "Yosemite (Half Dome)" stays on the Yosemite National Park row (icon:Q180402, 20 km). Two rows that
-- stamped the same rock a second and third time are retired the way duplicates always are (class_ban = 'duplicate': not
-- stampable, not listed, nothing deleted): the US list's own row, and the older Half Dome row that showed No. 174's art again.
-- The US drawing half-dome.png is held (hold.json) and out of the app's index. Safe to run twice.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/united-states/d1-half-dome-2026-12-27.sql

UPDATE attractions SET class_ban = 'duplicate', founder_scope = NULL WHERE id = 'icon:half-dome' AND source = 'stamp_art' AND country = 'United States';
UPDATE attractions SET class_ban = 'duplicate' WHERE id = 'wikidata:Q925252' AND name = 'Half Dome';
