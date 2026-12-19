# The country-list program — brief for every agent that makes one (founder, 2026-12-16)

Founder's words: "I want an AI agent to create the list for the rest of the countries of the world, the same ask as we have
asked for Philippines, China, India, and Japan. I only need the list in PDF… save that list so that anytime I need it I can
ask it of you… only a list of places that are not in the top 1000… I want all of the cities we build to be in the globe and
placed there… tell me which ones we don't have information of… ensure they are stampable by current day users."

## What one country takes (do all of it, in this order)

1. **Curate** `scripts/stamp-art/<folder>/curated-<date>.txt`. Format, exactly:
   ```
   ## Region name
   Place name | Town or city | Area (state / prefecture / region unit) | W | category
   ```
   `W` world-famous (the places every traveler on Earth knows), `N` national favorite (every local knows), `R` regional
   favorite (the pride of its own area). Categories from this set: landmark temple shrine church mosque castle fortress palace
   museum park national_park beach island lake waterfall mountain viewpoint heritage monument market district garden theme_park
   hot_spring gorge cave bridge tower zoo aquarium festival village trail experience.
   - The capital's region first, then the country's natural regions in a sensible order; inside a region write the famous first.
   - Size: 60–150 for a small country, 250–450 for a mid-size one, 450–650 for a large one. Quality over count: a place must be
     something a visitor to that country would recognise or seek out. No stadiums, offices, universities, hospitals, stations,
     shopping malls (unless they are the sight), private clubs, or anything that exists only on paper.
   - Never the word "province" anywhere. The header word for the unit is "Area".
   - Seeds you may read: `scripts/stamp-art/world/world-rows3.json` (the world tracker; filter by `cc`; its `name`, `where`, `tier`
     are hints, its regional tier is noisy), and the country's attractions rows (`country-list.py build` fetches them to
     `db-<date>.json`; you may run the build once to get the snapshot, then refine the file and build again).
2. **Build**: `python3 scripts/stamp-art/country-list.py build <folder> "<Country>" <CC> scripts/stamp-art/<folder>/curated-<date>.txt`
   → `list-<date>.json` (the saved list), the PDF on the Desktop, and a line in `scripts/stamp-art/COUNTRIES.json`. Read the
   printout: fix bad lines, look at what matched as "drawn" (the first thousand) and make sure those are the right places.
## Known matcher traps (read before you trust a "drawn" or "In the database" match)

The matcher compares token sets after dropping filler words (the, of, park, castle, garden, museum, old, town, …). Three
traps have bitten real lists:
- **A short row name swallows every longer name that contains it.** Warsaw's drawn `old-town-market-square` → {market, square},
  so every "X Market Square" in Poland was marked drawn; Soweto's "Nelson Mandela National Museum" → {nelson, mandela} takes
  every "Nelson Mandela …"; "Garden Castle Nature Reserve" (Drakensberg) → {nature, reserve} took twelve South African
  reserves. Fix by wording: use the database's own name for the real match, and give the others a word the short row lacks
  ("Rynek Główny (Main Market Square)", "Mandela Capture Site, Howick", "Silvermine (Table Mountain reserve section)").
- **Filler words hide the difference.** "Castle of Good Hope" → {good, hope} ⊆ the drawn `cape-of-good-hope`. Add the
  distinguishing word ("Castle of Good Hope – Kasteel de Goede Hoop").
- **Same name, other city.** "Plaza de Armas", "Cathedral", "Town Hall", "Museo MAR", "Jameson Distillery" matched another
  city's row. Check the row's city in the printout; rename with the city when it is wrong.
Always open the build printout's drawn list and the fuzzy matches and read them line by line. The country's spellings in the
database may differ from the country name (`COUNTRY_NAMES` in country-list.py; Czechia had 17 rows under "Czech Republic") —
check with a read-only `SELECT country, COUNT(*) … GROUP BY country` before the first build.

3. **Pins — do NOT run this step yourself.** The coordinator runs `country-list.py pins` for every country in one queue (the
   free map services allow one request a second from this Mac, and parallel runs got us blocked on 2026-12-16). Skip to 4.
   For reference: `python3 scripts/stamp-art/country-list.py pins <folder>` → coordinates for every place without a database row
   (Wikidata, then OpenStreetMap, always inside the country's box), `d1-<folder>-stamps.sql` for the founder, and lat/lng in the
   list so the globe can place every dot. Read the "no pin" line and pin those by hand in `pins.json` when you know the place
   (`{"lat":…, "lng":…, "src":"hand"}`), then run `pins` again.
4. **Globe**: skip too — the coordinator rebuilds it after the pins. Run only `python3 scripts/stamp-art/manifest.py verify philippines`
   and `… verify china` to be sure nothing of theirs moved.
5. **Report back** (this is what the founder reads): places / to draw / drawn already / stampable today / to promote / to insert — and the honest list of places with no card information yet (every place without an entry in
   `site/explore/data/feat.json`; today that is almost all of them, so say the count and name the world-famous ones).
6. **Commit** `scripts/stamp-art/<folder>/` with the subject `Stamp lists: <Country> (<N>, <M> to draw)`. Never push.

## Rules that never bend
- The first thousand are sacred: anything the build marks `drawn` keeps its number and stays out of the PDF.
- Numbers are permanent once a list is published; a second pass appends, never renumbers.
- No invented places, no invented pins: a place you cannot pin stays on the "no pin" line for a hand pin.
- Never write to the live database, never push, never print the founder's name or the app's name into an outside request.
