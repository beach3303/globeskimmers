# South Korea — the destination list (founder's country-list program, 2026-12-16)

`curated-2026-12-16.txt` is the list as curated (region headers, `Name | Where | Area | W/N/R | category`; the Area is the
city or do in English — Seoul, Gyeonggi, Incheon, Gangwon, Daejeon, Sejong, North/South Chungcheong, Gwangju, North/South
Jeolla, Busan, Daegu, Ulsan, North/South Gyeongsang, Jeju — the header word is always "Area"). Regions run Seoul → Gyeonggi &
Incheon → Gangwon → Chungcheong → Jeolla → Busan → Gyeongju & North Gyeongsang → Daegu · Ulsan · South Gyeongsang → Jeju.

`python3 scripts/stamp-art/country-list.py build south-korea "South Korea" KR <curated file>` matches it to the attractions DB
(`db-2026-12-16.json`, rows with country `KR` or `South Korea`) and the first-thousand art, and writes `list-<date>.json` plus
the Desktop PDF. 399 places; 11 already drawn in the first thousand keep their numbers and stay out of the deliverables → 388 to
draw. Seongsan Ilchulbong counts as drawn because the first-thousand "Jeju Island" stamp is anchored to its row (icon:Q122225).
Lotte World (the theme park) is its own stamp, not the drawn Lotte World Tower — `NOT_DRAWN` in the builder says so.

`… pins south-korea` pins every place without a row (Wikidata, then OpenStreetMap, inside the country's box), writes
`pins.json` and `d1-south-korea-stamps.sql` (rows to insert + promotions, for the founder to run), and puts lat/lng into the
list so the globe can place every dot. Numbers are permanent once her art lands; the SQL and art index follow the Philippine and
China recipe.

Left off on purpose: Seoul's National Palace Museum of Korea (the tracker marks its row with Taipei's `national-palace-museum`
art, so it would be counted as drawn with the wrong stamp) and Dokdo.
