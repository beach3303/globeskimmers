# The world stamp tracker (founder, 2026-11-15; deep version the same evening)

One Excel workbook, `~/Desktop/Globeskimmers-World-Stamp-Tracker.xlsx` (copy in `Claude outputs/`): a sheet per
continent (Asia, Europe, North America, South America, Africa, Oceania), countries ranked by international visitors
(latest full year each country published; "approx." where sources disagree), and under each ranking the places to
draw — tourist favorites then local favorites — with the exact file name the app looks for and a ✓ dropdown per place
and per country. Rows turn green when ticked; the Progress sheet rolls everything up with live formulas.

- `world_data.py` — `COUNTRIES` (continent → country, ISO code, sub-region, visitors in millions, year, basis, approx)
  and the Asian `PLACES`; `world_data2.py` — the rest of the `PLACES`. Philippines and China rows are pulled by name
  from `../philippines/list-2026-11-13.json` and `../china/list-2026-11-14.json` so their file names match those lists.
- `build_world.py` — resolves every place, builds file-name candidates (the app's slug rules, `ALIAS` from
  `src/lib/stampArt.js`, `ART_ALIAS` from `src/lib/stampArtIndex.js`, the 1,000-list art slugs, `-national-park`
  variants), and GET-probes `https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/<slug>.png` with a browser
  UA (results cached in `probe-cache.json` next to the script). A 200 means the stamp already exists → the place is
  removed from the continent sheets and listed on the "Already drawn" sheet. `NOT_SAME` holds the reviewed
  false matches (a server file that is a different place with the same name root).
- `inventory.py` — the full inventory of stamp files on the server: the 1,000 icon set (`../art-matches.json`), the 63 US
  national parks (name variants probed; the park files use mixed names, e.g. `yosemite.png` but `zion-national-park.png`)
  and any other live file the world probe found → `uploaded-inventory.json` (checked in) and the "Uploaded stamps" sheet.
  Six places of the 1,000 list have no file (Hollywood Sign, Dotonbori, Naoshima, Fenway Park, Walt Disney World, Graceland).
- `build_xlsx.py` — writes the workbook (openpyxl). Re-run from any directory:
  `python3 scripts/stamp-art/world/build_world.py && python3 scripts/stamp-art/world/inventory.py && python3 scripts/stamp-art/world/build_xlsx.py`

Counts on 2026-11-15: 82 countries and territories, 1,623 places listed, 506 already on the server, 1,117 to draw;
1,063 stamp files on the server in all (994 of the 1,000 + 63 national parks + 6 other uploads).

## Deep version (2026-11-15, evening) — `build_world2.py` + `build_xlsx2.py`

The founder challenged the first cut (16–28 places per country against 611 for China and 439 for the Philippines).
The deep version lists, per country, the curated favorites PLUS every place the app can already stamp today: the
world / national / regional rows of the attractions export for that country (`scripts/film-spots/.cache/
attractions_export.json`, 2026-09-28; the `secret` tier and names over 90 characters dropped; deduped by Wikidata
QID and by name slug, preferring `icon:` over `curated:` over `wikidata:` rows; Wikivoyage topic strings such as
"Sacred sites of China" blanked out of the city column). The Philippines and China take their full curated lists
(439 and 611). Curated rows merge with a database row by id, exact name slug, or a stripped "core" slug in the same
city; the rest stay as "Needs a database row". Every entry's file-name variants (slug, `ALIAS`, `ART_ALIAS`, the
1,000-list art slug for its row id, the uploaded-inventory name) are probed on the server; hits are removed to the
"Already drawn" sheet. Run: `python3 build_world2.py && python3 build_xlsx2.py` (the probe cache makes re-runs fast).

Counts on 2026-11-15 (evening): 16,273 places across the 82 countries · 15,382 to draw (14,517 in the app today,
1,756 need a database row... minus overlaps) · 891 already drawn. Tiers to draw: 263 world-famous · 6,758 national ·
8,361 regional. Biggest: US 1,996 · UK 1,390 · India 966 · Germany 909 · Italy 832 · China 777 · Japan 595 · France 576.
Known warts: a few regional rows are museum artworks or oddly filed (e.g. the Palace of the Popes under Japan); a curated
favorite can sit beside the same place under the database's name (Meiji Shrine / Meiji Jingu) — an alias at upload time
fixes that.

## v3 (2026-11-15, night) — database rows for the missing places, the flat "To draw by country" sheet, the Grok loop

The founder: "1,756 are 'Needs a database row' — do this then, while I work on the art." Pipeline, in order:

1. `resolve_rows2.py` (kept here; it ran from the scratchpad) — for every "Needs a database row" place: Wikidata
   (`wbsearchentities`, then full-text `list=search` with the city; 2 threads, Retry-After honoured, failures never
   cached — the first pass had cached 1,513 throttled empties as "no result"), candidates filtered (no people/companies/
   films; no stations, airports, hotels, universities or highways unless the place name says so; country P17 must match,
   or the item has no country and sits within 40 km of the city and is named like the place), city centroids from the
   export's rows for that city (largest cluster, so the two Alaminos don't average into the sea). Then the tight
   "same row" rules against the export: same QID · same name/core slug within 5 km · all of the place's words in a row's
   name within 1 km · half of them within 150 m. Same + stampable → "In the app today" (file name = the database
   name's slug); same + local → `UPDATE founder_scope`; nothing → `INSERT OR IGNORE` as `icon:<QID>` with a
   "you are here" radius from the category, the name (island, lake, national park…) and Wikidata's area (P2046).
   Places Wikidata can't place go to Nominatim (OpenStreetMap, 1 req/s, class/type filtered, name must match) as
   `icon:<file-slug>` with the bounding box as radius. Output: `d1-world-rows.sql`, `resolution2.json`, `review.txt`.
   The PH Top 10 + People Power Monument stay in `../philippines/d1-top10.sql` (fixed 11-15: Manila Cathedral is a
   rename of the existing basilica row, not a new row; the People Power line had a broken VALUES clause).
2. `apply_resolution.py` — folds the outcomes into the tracker rows: `world-rows2.json` → `world-rows3.json`
   (sources "In the app today" / "In the app once the SQL runs" / "Needs a hand pin"; a place the database holds under
   another name takes that name and keeps the list name as "listed as").
3. `build_xlsx3.py` — the workbook: Progress · **To draw by country** (flat, filter one country, tick there) · a sheet
   per continent (places block P–Y, Done ✓ in Y, country Done ✓ in N; hidden Z counts a tick on either sheet) ·
   Already drawn (now with a "Database row" column) · Uploaded stamps.
4. `make_names.py` — `stamp-names.json`, the slug → place lookup used by `../intake.py`.

Founder step after review: `npx wrangler d1 execute globeskimmers-attractions --remote --file=scripts/stamp-art/world/d1-world-rows.sql`
(and the Top 10 file). Re-run everything: `python3 resolve_rows2.py && python3 apply_resolution.py && python3 build_xlsx3.py && python3 make_names.py`.

The Grok loop (`../intake.py`, `../generate.py`) is described at the top of each script: finished art → `~/Desktop/Stamp inbox/`
→ `intake.py` squares, matches, stages → the founder runs `Claude outputs/stamp-ready/upload.sh`.

Counts on 2026-11-15 (night), for the 1,756 places that had no database row: 983 new rows (806 from Wikidata, 146 from
OpenStreetMap, 31 hand pins in `overrides.json`) + 289 promotions of existing local rows = 1,272 statements in
`d1-world-rows.sql`; 184 turned out to exist already under another name (the tracker now shows that name and its file
name); 295 still need a hand pin (mostly small Philippine and Chinese spots neither source could place); 5 belong to the
Top 10 file. `review.txt` lists every new row whose source label differs from the list name, every new row that could
not be checked against a city, and every existing-row match under another name — the hand-review input for `overrides.json`
(98 entries so far). Workbook: 15,382 to draw = 13,907 in the app today · 1,181 once the SQL runs · 294 hand pins; 891 drawn.
