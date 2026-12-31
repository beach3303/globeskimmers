# Medals: the lists (not built into the app yet)

The founder, 2026-12-30: a medal or trophy for standing on top — "top of Mount Everest … when they reach the top of each
mountain globally", then "top of the rock for all of the most popular rock climbing places in the world … even if they are
thousands", then "mountain tops, please, world's popular ones.. realistically being hiked by people". Signed "I was here!".
The plan is docs/PLANS.md items 11m, 11n and 11r.

## rocks-2026-12-30.json — 1,364 rocks and climbing places in 89 countries

Each: name, kind, country, region, lat, lng, top_elevation_m (557 have one), height_of_rock_m, how_people_reach_the_top,
climbing_allowed, sacred_or_sensitive, wikidata, wikipedia_monthly_views, source, note.

- Kinds: crag 515, rock you walk or scramble up 284, climbing area 280, via ferrata 115, peak with a rock route 84, big wall
  45, boulder area 41.
- Flags: 41 banned, 41 restricted, 104 sacred or sensitive (121 banned or sacred). They are kept in the list and marked;
  whether a medal is ever given for them is the founder's call.
- How far to trust it: 675 entries are hand-picked by the researcher, with notes, flags and rock heights from its own
  knowledge, not checked one by one; the other 689 came from Wikidata, Wikipedia category trees in ten languages and
  OpenStreetMap, with default flags (allowed, not sacred) that nobody has checked. Ranking is by Wikipedia page views.
  Eleven positions are marked approximate in their note (Cantabaco, Atok and Igbaras are a village or town position).
  Access late in 2026 was not confirmed for Mount Arapiles, Pico de Loro, Kirkjufell and the Haʻikū Stairs.
- Left out on purpose: about 640 one-wiki stubs and 1,600 landforms with no sign anyone goes up them.
- "Top of the Rock" is also the name of Rockefeller Center's observation deck in New York.

## summits-2026-12-30.json — 3,062 mountain tops that ordinary people reach, in 167 countries and territories

"Mountain tops, please, world's popular ones.. realistically being hiked by people." One entry per line. The fields, the
method and every count are in `summits/README.md` (written by the researcher; there the files are called `summits.json`,
`dropped.json` and `dropped_stage1.json`, which here are `summits-2026-12-30.json`, `summits-left-out-2026-12-30.json` and
`summits-not-one-summit-2026-12-30.json`). The scripts that built it are in `summits/`; they fetch politely, cache every
answer, and skip what they already have. The cache itself (about 200 MB) is not in the repo.

- How the top is reached: walk-up 2,167, ride (lift, railway or road to the top) 410, scramble 215, technical 147, trek 123.
- Status: open 2,746, permit or cap 177, closed now 54, seasonal 47, banned or sacred 38. The last two groups (92) carry
  `flagged_no_medal: true`. Whether a medal is ever given for them is the founder's call, as with the rocks.
- Philippines 136, Japan 273, Taiwan 133, South Korea 111, Indonesia 69, Hong Kong 63, Malaysia 42, Vietnam 32, Thailand 29.
- The summit point: an OpenStreetMap peak node for 2,231, a Wikidata point for 643, the elevation model's highest cell for
  185, and for three lift-served tops the station or viewpoint where visitors stand. `point_check` says `ok` (2,695),
  `repaired` (217) or `doubtful` (150). A doubtful point must be looked at before any "stood on top" test uses it.

It was built in two passes. The first gave 2,934 summits (commit 62f026c5). What was checked after it came back
(2026-12-30, by the coordinator, not the researcher):
- The counts were recomputed from the file. No Wikidata or OpenStreetMap id appears twice.
- Against our own places: 386 summits shared a Wikidata id with a row in `attractions`. The median gap between the summit
  point and our pin was 96 m, and 210 were within 150 m. The wide gaps were almost all ours to explain, not the list's: our
  pin marks a gateway town, a visitor centre or a whole massif, or our row is a namesake that borrowed a famous place's id.
- Against about 490 well-known tops named from memory, region by region: about one in ten was missing. The largest hole
  was China's tourist mountains (Huangshan, Mount Hua, Wudang, Fanjingshan, Putuo), which Wikidata types as ranges or
  scenic areas, so they never entered the pool; lift-served tops (Titlis, Kitzsteinhorn) had been dropped as "technical".
- Errors found: four Taiwan entries with no English name; Mount Paektu's point about 156 km off (a bad Wikidata point,
  flagged doubtful); Byeonsan at 10 m.

The second pass (the same evening) added the 92 named gaps it could find in open data (marked
`included_because: "gap check 2026-12-30"`) and 42 more under the first pass's own rules, took out six technical tops,
fixed the errors above, and moved 43 doubtful Wikidata points onto mapped nodes. Checked again: the counts above; no
duplicate ids; every entry named; Paektu on Janggun Peak (41.9934, 128.0783); and of 481 well-known tops, all but one are
now found (Pieter Both, a rock climb, left out on purpose). Five Philippine names were not found in OpenStreetMap or
Wikidata under any spelling tried: Mount Kupapey, Mount Sawi, Mount Bungkol Baka, Mount Costa, Mount Nagchayan.

How far to trust it:
- About 1,180 of the "how reached" classes are the researcher's judgement from memory (all 92 gap entries among them; for
  38 of those the map agrees); 324 more are assumed walk-ups because the top is on a hiking list. `reach_confidence` says
  which is which.
- Only the flags with a link were read in a source. The rest, and every `open`, are assumptions: `open` means only that
  nothing was found against it. Volcano levels change overnight. Read on Wikipedia on 2026-12-30: Mount Banahaw's article
  says some sections reopened to hikers in 2019 and most remain closed; the articles on Mount Santo Tomas and Pico de
  Loro's protected landscape say nothing about access, so those two flags rest on memory alone.
- Page views count readers of English Wikipedia, not hikers.
- 240 candidates were never looked up on the map (the public map server kept shutting the look-ups out); they are the
  first place to look for a missing top: `summits-left-out-2026-12-30.json`, `osm_checked: false`.

What it was used for at once: `scripts/stamp-art/d1-stamp-spots-summits-2026-12-30.sql` (see `../reach/README.md`). 157
mountains we already stamp could not be stamped from their own top, because our point sits in the gateway town.

By-product, for the stamp list (nothing changed; each id was looked up on Wikidata on 2026-12-30):
- Eight of our rows carry the Wikidata id of a famous namesake somewhere else. `wikidata:Q835407` "Lion Rock" is the one
  at Piha, New Zealand, under Hong Kong's id; `wikidata:Q712311` "Arthur's Seat" is the viewpoint near Mahabaleshwar,
  India, under Edinburgh's id, and is rated `world` on the strength of it; `wikidata:Q861601` "Lookout Mountain"
  (Virginia, Minnesota, under the Georgia mountain's id); `wikidata:Q6924077` "Mount Tengu" (Otaru, under the Nagano
  peak's id); `wikidata:Q2975204` "Mount Atago" (Nobeoka, under Kyoto's); `wikidata:Q947553` "Panorama Point" (South
  Dakota, under the Nebraska high point's id); `wikidata:Q4837287` "Datta Peetham" (Mysuru, under Baba Budangiri's id);
  `wikidata:Q2063471` "Whistler's Mountain" (Jasper, under Whistler Mountain's id). Their pins are right for the place each
  row names; only the borrowed id, and any fame that came with it, is wrong. Hong Kong's Lion Rock and Edinburgh's
  Arthur's Seat have rows of their own.
- Seongsan Ilchulbong (Jeju's Sunrise Peak, Q122225) has no row of its own. `icon:Q122225` is named "Jeju Island" and
  reaches 45 km; the only row at the peak is `wikidata:Q1550383` "Sunrise Festival".

Before any of it reaches the app: each top needs its point and height checked (a medal is a claim that someone stood there),
and the banned and sacred ones need a decision.
