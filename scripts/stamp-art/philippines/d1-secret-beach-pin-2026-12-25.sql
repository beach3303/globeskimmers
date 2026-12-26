-- Secret Beach (Philippines series No. 234, El Nido art) was pinned in Nasugbu, Batangas (14.125, 120.592), about 330 km
-- from the real beach on Matinloc Island, El Nido: a traveler there could not earn it, and a photo near Nasugbu was offered
-- El Nido's stamp. Found 2026-12-25 while matching members' earlier town stamps. Pin from OpenStreetMap.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/philippines/d1-secret-beach-pin-2026-12-25.sql
UPDATE attractions SET lat = 11.14558, lng = 119.31328 WHERE id = 'icon:Q31515417';
SELECT id, name, city, lat, lng FROM attractions WHERE id = 'icon:Q31515417';
