-- Three Philippine stamps nobody could collect (found 2026-12-29 while counting the drawn stamps for the founder).
-- Cebu Ocean Park, Cebu Taoist Temple and the Heritage of Cebu Monument are drawn and on the Philippines page, but the
-- rows that carry their drawings were retired as duplicates: of nothing, for the Ocean Park, and of two listing-only rows
-- that cannot be stamped, for the other two. The three rows come back; the two listing-only twins step aside so each
-- place shows once. Pins checked: SRP (10.28115, 123.87859), Beverly Hills (10.33425, 123.88798), Parian (10.29885,
-- 123.90357). Idempotent; changes five rows.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-cebu-three-2026-12-29.sql
UPDATE attractions SET class_ban = NULL WHERE id = 'auto:philippines-cebu-city-cebu-ocean-park';
UPDATE attractions SET class_ban = NULL WHERE id = 'auto:philippines-cebu-city-cebu-taoist-temple';
UPDATE attractions SET class_ban = NULL WHERE id = 'auto:philippines-cebu-city-heritage-of-cebu-monument';
UPDATE attractions SET class_ban = 'duplicate' WHERE id = 'wikidata:Q1869800';
UPDATE attractions SET class_ban = 'duplicate' WHERE id = 'wv:cebu-city-heritage-of-cebu';
