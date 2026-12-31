# Popular summits that ordinary people reach - data set

Built on 30 December 2026 from open data, with scripts kept in this folder. **3062 summits.**

Files: `summits.json` (array, all fields), `summits.csv` (the main columns), `dropped.json` (every candidate left out, with the reason), `dropped_stage1.json` (left out earlier: not one summit), `records_all.json` (every candidate with all working fields). Scripts are listed at the end.

## How to read one entry

| field | meaning |
|---|---|
| `name`, `local_name` | English label (Wikidata / hand list) and the local-language name when it differs |
| `country`, `country_code`, `continent`, `region` | country or countries; first country code; continent; administrative area and range from Wikidata (hand text for the hand lists) |
| `lat`, `lon`, `coordinate_source` | the summit point. `OpenStreetMap peak node` when a node was matched (preferred), otherwise `Wikidata`. `osm_match` says how the node was matched; `wikidata_lat/lon` and `wikidata_to_osm_m` let you see the gap |
| `elevation_m`, `elevation_source`, `elevation_values`, `elevation_spread_m` | chosen height, where it came from, every value seen, and the largest disagreement |
| `wikidata_id`, `osm_id`, `wikipedia` | identifiers |
| `reach` | exactly one of `walk-up`, `trek`, `scramble`, `ride`, `technical` |
| `reach_basis`, `reach_confidence` | what the class rests on, and `high` / `medium` / `low` |
| `status` | `open`, `permit-or-cap`, `seasonal`, `closed-now`, `banned-or-sacred` |
| `status_note`, `status_date`, `status_source`, `status_basis` | detail, date and link when there is one, and who says so |
| `status_source_text` | when the link is the Wikipedia article: the sentence a script found there (machine-matched, so read it) |
| `status_hint_unreviewed` | a sentence from the Wikipedia article that mentions a ban, closure or permit. NOT reviewed: read it before trusting `open` |
| `flagged_no_medal` | true when status is `closed-now` or `banned-or-sacred` |
| `pageviews_12mo`, `pageviews_basis` | English Wikipedia page views, December 2025 - November 2026. Either exact (per-article service) or a lower bound (clickstream dumps) - the basis says which |
| `sitelinks`, `lists` | number of Wikipedia language editions (Wikidata); named lists the summit is on |
| `hikers_per_year`, `..._note`, `..._source` | only where a real figure was found |
| `osm_checked`, `osm_hiking_routes`, `osm_route_names`, `osm_nearest_path_m`, `osm_summit_features` | what OpenStreetMap shows within 250 m of the point (only when `osm_checked` is true) |
| `point_check` | `ok`, `repaired: ...`, `doubtful: ...` or `unchecked` - the verdict of the elevation-model check on the summit point |
| `dem_check` | elevation-model height at the point, its difference from the stated height, and how much higher the highest of 8 points 250 m away is |
| `point_repair` | present when the point was moved: where it was before (`from_lat`, `from_lon`, `from_source`), how far it moved, model heights before and after, and how the new point was chosen |
| `also_listed_as` | names of duplicate records folded into this one |
| `peak_databases` | hikers' and peak-baggers' databases that have an identifier for it in Wikidata (Peakbagger, SummitPost, Hikr, DoBIH ...) |
| `osm_measured_around_earlier_point_m` | set when the OpenStreetMap ways were measured around the point as it was before a repair |
| `included_because`, `evidence_level`, `popularity_rank` | the rule that let it in; A = named hiking list or 20,000+ views, B = 3,000+ views or 15+ sitelinks or a mapped hiking route, C = weaker; rank by page views |

## Method, in the order it ran

1. **Candidate pool - Wikidata Query Service.** Every item typed mountain, hill, summit, volcano (and their sub-classes) with coordinates: all of them in the Philippines, Japan, South Korea, Taiwan, Hong Kong, Malaysia, Indonesia, Thailand, Vietnam; all with an English Wikipedia article in the United States, Canada, United Kingdom, Ireland, Australia, New Zealand, South Africa; three or more sitelinks elsewhere. About 114,000 items.
2. **Named lists.** From Wikidata's own 'part of' statements (Japan's 100 / 200 / 300 Famous Mountains and the regional hundreds, the Korea Forest Service 100, Adirondack 46, Seven Summits ...), from 'highest point' statements (countries, US states, Canadian provinces, Australian states, UK countries), and from the links of 37 Wikipedia list pages (Munros, Wainwrights, Colorado and California fourteeners, New England 4000-footers, Taiwan's Baiyue and Xiao Baiyue, Hong Kong, Philippines, Malaysia, Thailand, Indonesia ...), each filtered by place and height. Page links are noisy: a list label built this way can include a few neighbours that the page merely mentions.
3. **Popularity.** (a) Twelve monthly English-Wikipedia clickstream dumps (December 2025 - November 2026) summed per article: a lower bound of human page views, 93-100 % of the exact figure on the articles checked. (b) The exact 12-month figure from the Wikimedia page-view service for as many list entries as the request budget allowed (459 of 3062). (c) Wikidata sitelinks.
4. **Shortlist** (about 5,400): 4,000+ views anywhere; lower bars (views or sitelinks) for the Alps, the Nordic countries, Spain, Greece, Turkey, Morocco, Africa, Latin America, Australia, New Zealand, Canada, Ireland; nearly everything with any evidence in the nine priority Asian countries; every member of a core list.
5. **Hand lists.** Hiking staples of the Philippines, Vietnam, Thailand, Malaysia and Indonesia (244 names in all), written from the curator's own knowledge and matched by name to OpenStreetMap peak nodes and Wikidata items. These are inferences about popularity, not measurements. About 900 hand overrides (`curated_world.py`) set reach and status for well-known summits world-wide - also from the curator's knowledge and the two research notes.
6. **OpenStreetMap at the summit (Overpass).** For each shortlisted point: peak nodes within 1.2 km (to move the point onto the mapped peak node), every way tagged `highway` within 250 m with its `sac_scale`, hiking route relations using those ways, lift and railway stations within 350 m, summit furniture within 150 m, glacier. Done for 1243 of the 3062 final entries - the public server refused connections for long stretches (see 'Limits met').
7. **Article text.** English Wikipedia wikitext for about 5,100 candidates: the infobox 'easiest route', height, key-word counts and sentences about bans, permits and seasons. German Wikipedia infobox 'Normalweg' and key words for about 2,600.
8. **How the top is reached** - first rule that applies: hand override; OpenStreetMap lift/railway station within 300 m or public road within 120 m of a matched peak node = `ride`; infobox says glacier / rock climb = `technical`; OpenStreetMap path within 80 m = `walk-up` (sac_scale T1-T3 or untagged) or `scramble` (T4-T6, via ferrata); infobox 'easiest route'; article key words; membership of a hill-walkers' database or hiking list (assumed `walk-up`, low confidence). `trek` comes only from hand judgement or an infobox that says so.
9. **Status.** Hand flags from the two research notes (mountains.md, volcanoes.md, with their links) and from the curator's knowledge; everything else is `open` *by assumption*, with any ban / permit sentence from the article copied into `status_hint_unreviewed`.
10. **Selection.** Dropped: non-summits (ranges, regions, islands, town quarters, ruins - by Wikidata class unless an OpenStreetMap peak node carries the item's id, plus a hand list); candidates with popularity below the regional bar; candidates with no evidence of a path, road or lift to the top; technical peaks that are not famous (under 30,000 views and not on a famous list); low town hills with a road over the top.
11. **Elevation-model check and point repair.** api.opentopodata.org ('mapzen' grid, about 30 m): model height at the point and at 8 points 250 m around it. Points the model called doubtful (ground 40+ m higher within 250 m, or model 150+ m under the stated height) were searched again on a 7x7 grid (350 m) and a 5x5 grid (100 m). A better place was accepted only when its model height fits the stated height (-150 .. +60 m) and it is clearly higher than the old point (100 m for a mapped node, 40 m for a Wikidata point). If a mapped peak node lies within 200 m of it, that node is used; otherwise the point is labelled `elevation model (derived)`. This fixed volcano nodes mapped in the crater (Mount Fuji now sits on the Kengamine node) and Wikidata points on the massif. `point_repair` keeps the earlier point so the step can be undone. The same model settles the height when sources disagree by more than 50 m, and stands in when no source has a height.

## Counts

**By how the top is reached**

| reach | count |
|---|---|
| walk-up | 2167 |
| ride | 410 |
| scramble | 215 |
| technical | 147 |
| trek | 123 |

**By status**

| status | count |
|---|---|
| open | 2746 |
| permit-or-cap | 177 |
| closed-now | 54 |
| seasonal | 47 |
| banned-or-sacred | 38 |

**By continent**

| continent | count |
|---|---|
| Asia | 1096 |
| Europe | 918 |
| North America | 704 |
| Oceania | 125 |
| Africa | 113 |
| South America | 103 |
| Antarctica | 3 |

**By country (first country of border peaks)**

| country | count |
|---|---|
| United States | 553 |
| Japan | 273 |
| United Kingdom | 242 |
| Philippines | 136 |
| Taiwan | 133 |
| South Korea | 111 |
| Switzerland | 95 |
| Spain | 78 |
| Italy | 75 |
| Canada | 72 |
| Indonesia | 69 |
| Australia | 65 |
| Republic of Ireland | 63 |
| Hong Kong | 63 |
| India | 60 |
| Austria | 58 |
| France | 54 |
| China | 47 |
| Greece | 43 |
| Malaysia | 42 |
| New Zealand | 38 |
| Germany | 35 |
| Norway | 33 |
| Vietnam | 32 |
| Thailand | 29 |
| Mexico | 25 |
| Iceland | 21 |
| Turkey | 19 |
| Chile | 19 |
| Argentina | 16 |
| Ecuador | 15 |
| Nepal | 14 |
| South Africa | 14 |
| Brazil | 14 |
| Poland | 13 |
| Russia | 11 |
| Colombia | 11 |
| Kenya | 11 |
| Guatemala | 11 |
| Venezuela | 10 |
| Morocco | 10 |
| Bulgaria | 10 |
| Iran | 9 |
| Peru | 9 |
| Costa Rica | 9 |
| Portugal | 9 |
| Sweden | 9 |
| Nicaragua | 9 |
| Slovenia | 8 |
| Czech Republic | 8 |
| Ethiopia | 7 |
| El Salvador | 7 |
| Finland | 7 |
| Bosnia and Herzegovina | 7 |
| Pakistan | 6 |
| Israel | 6 |
| Slovakia | 6 |
| Romania | 6 |
| Albania | 6 |
| Tanzania | 5 |
| North Macedonia | 5 |
| Egypt | 4 |
| Saudi Arabia | 4 |
| Sri Lanka | 4 |
| Democratic Republic of the Congo | 4 |
| Denmark | 4 |
| Cape Verde | 4 |
| Bolivia | 4 |
| Uruguay | 4 |
| Antarctica | 3 |
| Myanmar | 3 |
| Cameroon | 3 |
| Papua New Guinea | 3 |
| Mauritius | 3 |
| Montenegro | 3 |
| Panama | 3 |
| Ukraine | 3 |
| Algeria | 3 |
| Singapore | 3 |
| Serbia | 3 |
| Croatia | 3 |
| Bangladesh | 3 |
| Saint Lucia | 3 |
| Jordan | 2 |
| Mongolia | 2 |
| Tajikistan | 2 |
| Kyrgyzstan | 2 |
| Cyprus | 2 |
| Georgia | 2 |
| Armenia | 2 |
| Oman | 2 |
| Hungary | 2 |
| Lesotho | 2 |
| Rwanda | 2 |
| Namibia | 2 |
| Samoa | 2 |
| Zimbabwe | 2 |
| Aruba | 2 |
| Andorra | 2 |
| Saint Kitts and Nevis | 2 |
| Luxembourg | 2 |
| Tunisia | 2 |
| Trinidad and Tobago | 2 |
| Nigeria | 2 |
| Uganda | 2 |
| Honduras | 2 |
| Syria | 1 |
| Bhutan | 1 |
| Greenland | 1 |
| Dominican Republic | 1 |
| Chad | 1 |
| Afghanistan | 1 |
| Netherlands (Saba) | 1 |
| United Arab Emirates | 1 |
| San Marino | 1 |
| Saint Vincent and the Grenadines | 1 |
| Vanuatu | 1 |
| Belgium | 1 |
| Lebanon | 1 |
| Azerbaijan | 1 |
| Cuba | 1 |
| Isle of Man | 1 |
| Jamaica | 1 |
| Estonia | 1 |
| Kazakhstan | 1 |
| Malawi | 1 |
| Ghana | 1 |
| Equatorial Guinea | 1 |
| Bahrain | 1 |
| Faroe Islands | 1 |
| Lithuania | 1 |
| Malta | 1 |
| Fiji | 1 |
| The Bahamas | 1 |
| Comoros | 1 |
| Cambodia | 1 |
| Antigua and Barbuda | 1 |
| Kosovo | 1 |
| Belarus | 1 |
| Timor-Leste | 1 |
| Dominica | 1 |
| Latvia | 1 |
| Haiti | 1 |
| Barbados | 1 |
| Sierra Leone | 1 |
| Iraq | 1 |
| Curaçao | 1 |
| Paraguay | 1 |
| São Tomé and Príncipe | 1 |
| Moldova | 1 |
| Netherlands (Sint Eustatius) | 1 |
| Seychelles | 1 |
| Jersey | 1 |
| Guinea | 1 |
| Grenada | 1 |
| Senegal | 1 |
| Mozambique | 1 |
| Cook Islands | 1 |
| Saint Helena, Ascension and Tristan da Cunha | 1 |
| Togo | 1 |
| Madagascar | 1 |
| Palau | 1 |
| Burkina Faso | 1 |
| Belize | 1 |
| Djibouti | 1 |
| Benin | 1 |
| Republic of the Congo | 1 |

**What the reach class rests on**

| basis | count |
|---|---|
| hand judgement (curator) | 1180 |
| OpenStreetMap ways / lifts at the top | 694 |
| English Wikipedia infobox 'easiest route' | 423 |
| assumed from a hiking list, not checked | 324 |
| English Wikipedia key words | 267 |
| German Wikipedia key words | 86 |
| entry in the hill-walkers' database (DoBIH), route not checked | 68 |
| German Wikipedia infobox 'Normalweg' | 20 |

**Reach confidence**

| confidence | count |
|---|---|
| high | 1297 |
| medium | 1174 |
| low | 591 |

**Evidence level**

| level | count |
|---|---|
| A | 1329 |
| B | 1319 |
| C | 414 |

**Summit point**

| coordinate source | count |
|---|---|
| OpenStreetMap peak node | 2231 |
| Wikidata | 643 |
| elevation model (derived) | 185 |
| OpenStreetMap aerialway station (the place visitors stand) | 2 |
| OpenStreetMap tourism viewpoint (the place visitors stand) | 1 |

**Page-view figure**

| basis | count |
|---|---|
| lower bound | 2202 |
| exact | 459 |
| no English Wikipedia article | 287 |
| below the clickstream floor in every month | 114 |

**Named lists (entries in the final list)**

| list | count |
|---|---|
| Wikipedia | 218 |
| Country high point | 173 |
| US 14ers | 138 |
| Philippine hiking staples (curator's list) | 110 |
| Taiwan Xiao Baiyue (small 100) | 104 |
| Korea Forest Service 100 Noted Mountains | 99 |
| 100 Famous Japanese Mountains | 97 |
| 200 Famous Japanese Mountains | 96 |
| Colorado 14ers | 75 |
| Irish county high points | 72 |
| Gap check 2026-12-30 (named by the coordinator) | 71 |
| Wainwrights | 61 |
| Munros | 54 |
| New England 4000-footers | 53 |
| US state high point | 50 |
| Indonesia hiking staples (curator's list) | 46 |
| Adirondack 46ers | 46 |
| California 14ers | 42 |
| Vietnam hiking staples (curator's list) | 32 |
| 300 Famous Japanese Mountains | 32 |
| Malaysia hiking staples (curator's list) | 30 |
| Cascade volcanoes | 29 |
| sacred mountain (Wikidata class) | 28 |
| Taiwan Baiyue (100 Peaks) | 25 |
| FEEC 100 Cims (Catalonia) | 22 |
| Thailand hiking staples (curator's list) | 21 |
| New 100 Famous Japanese Mountains | 19 |
| Sacred Mountains of China | 17 |
| Decade Volcanoes | 16 |
| Southern Sixers | 16 |
| Welsh 3000s | 16 |
| Philippines active volcanoes (PHIVOLCS list on Wikipedia) | 15 |
| 100 Famous Kyushu Mountains | 15 |
| 100 Famous Kansai Mountains | 14 |
| Alpine 4000ers | 13 |
| Catskill High Peaks | 13 |
| Canadian province/territory high point | 11 |
| Seven Summits | 10 |
| ultra-prominent peak | 10 |
| Crown of Polish Mountains | 10 |
| Hana no Hyakumeizan (100 flower mountains) | 9 |
| Auckland volcanic field cones | 9 |
| 100 Famous Kanto Mountains | 9 |
| Named by the requester | 8 |
| Bulgaria | 8 |
| 100 Famous Tohoku Mountains | 8 |
| Volcanic Seven Summits | 7 |
| Australian state/territory high point | 7 |
| shintaisan - sacred mountain body (Wikidata class) | 6 |
| Tama 100 Mountains | 6 |
| Seven Second Summits | 5 |
| 100 Famous Chugoku Mountains | 5 |
| UK country high point | 4 |
| Lake Placid Nine | 4 |
| Three Holy Mountains of Japan | 3 |
| National Three Peaks (UK) | 3 |
| Yorkshire Three Peaks | 3 |
| 100 Famous Shikoku Mountains | 2 |
| Tūpuna Maunga of Auckland | 1 |

## Banned, sacred, closed or asked-against (92) - keep out of medals

| summit | country | status | note | date | source |
|---|---|---|---|---|---|
| Mount Rushmore | United States | banned-or-sacred | the top of the memorial is closed to all visitors; also the Lakota 'Six Grandfathers' | 2026 | https://en.wikipedia.org/wiki/Mount_Rushmore |
| Mount Kailash | China | banned-or-sacred | sacred to four religions; climbing prohibited, no known ascent | 2026 | https://en.wikipedia.org/wiki/Mount_Kailash |
| Uluru | Australia | banned-or-sacred | climb closed for good on 26 October 2019 at the request of the Anangu owners | 2019-10-26 | https://uluru.gov.au/discover/culture/uluru-climb |
| Mauna Kea | United States | banned-or-sacred | road to the summit ridge; the true top (Pu'u Wekiu) is sacred and visitors are asked not to walk onto it |  | curator's knowledge, no link |
| Devils Tower | United States | banned-or-sacred | sacred to Plains tribes; voluntary no-climb month every June; registration required |  | curator's knowledge, no link |
| Kanchenjunga | India / Nepal | banned-or-sacred | climbers stop short of the top by tradition; the Sikkim side is closed to expeditions | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Kangchenjunga |
| Mount Athos | Greece | banned-or-sacred | Holy Mountain: women are not admitted to the peninsula; men need a diamonitirion permit |  | curator's knowledge, no link |
| Gangkhar Puensum | Bhutan | banned-or-sacred | Bhutan forbids climbing peaks above 6,000 m; unclimbed |  | curator's knowledge, no link |
| Aoraki / Mount Cook | New Zealand | banned-or-sacred | Ngai Tahu ask climbers not to stand on the very top |  | curator's knowledge, no link |
| Jabal al-Nour | Saudi Arabia | banned-or-sacred | inside Mecca, which non-Muslims may not enter | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Jabal_al-Nour |
| Nanda Devi | India | banned-or-sacred | the Nanda Devi Sanctuary has been closed to climbers since 1983 | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Nanda_Devi |
| Ball's Pyramid | Australia | banned-or-sacred | climbing banned in 1982; landing only by special permit | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Ball's_Pyramid |
| Machhapuchhre | Nepal | banned-or-sacred | sacred to Shiva; closed to climbers by Nepal | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Machapuchare |
| Shiprock | United States | banned-or-sacred | sacred Navajo peak; climbing banned by the Navajo Nation | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Shiprock |
| Burkhan Khaldun | Mongolia | banned-or-sacred | sacred mountain of the Mongols; access restricted |  | curator's knowledge, no link |
| Taranaki Maunga | New Zealand | banned-or-sacred | summit climb is open in summer; Taranaki iwi ask people not to stand on the very top | 2026 | https://www.doc.govt.nz/parks-and-recreation/places-to-go/taranaki/places/egmont-national-park/things-to-do/tracks/taranaki-maunga-summit-climb/ |
| Mount Nemrut | Turkey | banned-or-sacred | road and a 600 m path to the terraces; climbing the summit tumulus is forbidden |  | curator's knowledge, no link |
| Adi Kailash | India | banned-or-sacred | sacred; viewed from below |  | curator's knowledge, no link |
| Arenal Volcano | Costa Rica | banned-or-sacred | restricted by law since 1998; fines since 2026 | 2026-05 | https://crhoy.com/nacionales/4-personas-estrenan-multas-por-ingreso-ilegal-al-volcan-arenal |
| Arunachala | India | banned-or-sacred | sacred hill of Shiva; climbing to the top has been stopped by the authorities (curator's memory) |  | curator's knowledge, no link |
| Kata Tjuta | Australia | banned-or-sacred | climbing the domes is prohibited |  | curator's knowledge, no link |
| Mount Ngauruhoe | New Zealand | banned-or-sacred | since 2017 Ngati Tuwharetoa and the Department of Conservation ask people not to climb it | 2026 | https://www.doc.govt.nz/parks-and-recreation/places-to-go/central-north-island/places/tongariro-national-park/things-to-do/tracks/tongariro-alpine-crossing/ |
| Govardhan Hill | India | banned-or-sacred | sacred to Krishna; devotees walk round it and do not climb it |  | curator's knowledge, no link |
| Mount Warning | Australia | banned-or-sacred | Wollumbin: summit track closed since 2020; sacred Bundjalung men's site | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Mount_Warning |
| Pico Cristóbal Colón | Colombia | banned-or-sacred | closed at the wish of the Sierra Nevada's indigenous peoples |  | curator's knowledge, no link |
| Pico Simón Bolívar | Colombia | banned-or-sacred | closed at the wish of the Sierra Nevada's indigenous peoples |  | curator's knowledge, no link |
| Sunset Crater | United States | banned-or-sacred | climbing the cone has been prohibited since 1973 |  | curator's knowledge, no link |
| Agathla Peak | United States | banned-or-sacred | Navajo sacred peak; climbing banned on the Navajo Nation |  | curator's knowledge, no link |
| Manimahesh Kailash Peak | India | banned-or-sacred | sacred; unclimbed |  | curator's knowledge, no link |
| Kawagarbo | China | banned-or-sacred | sacred; climbing banned since 2001 |  | curator's knowledge, no link |
| Mount Tongariro | New Zealand | banned-or-sacred | Ngati Tuwharetoa and the Department of Conservation ask walkers not to summit the peaks | 2026 | https://www.doc.govt.nz/parks-and-recreation/places-to-go/central-north-island/places/tongariro-national-park/things-to-do/tracks/tongariro-alpine-crossing/ |
| Jabal Thawr | Saudi Arabia | banned-or-sacred | inside Mecca, which non-Muslims may not enter |  | curator's knowledge, no link |
| Navajo Mountain | United States | banned-or-sacred | sacred Navajo mountain; a tribal permit is needed in the area and climbing the mountain is forbidden |  | curator's knowledge, no link |
| Mount Tibrogargan | Australia | banned-or-sacred | Jinibara traditional owners ask people not to climb; steep grade-3 scramble |  | curator's knowledge, no link |
| Mount Beerwah | Australia | banned-or-sacred | Jinibara traditional owners ask people not to climb |  | curator's knowledge, no link |
| Mount Ōmine | Japan | banned-or-sacred | Sanjogatake keeps the old rule that women may not enter (nyonin kinsei) |  | curator's knowledge, no link |
| Otgontenger | Mongolia | banned-or-sacred | sacred mountain of Mongolia; climbing is not allowed |  | curator's knowledge, no link |
| Mount Coonowrin | Australia | banned-or-sacred | closed to the public since 1999 (rockfall); also a sacred Jinibara site | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Mount_Coonowrin |
| Mayon | Philippines | closed-now | 6 km permanent danger zone; Alert Level 3 in 2026 | 2026-10-30 | https://mb.com.ph/2026/10/30/mayon-volcano-alert-status-raised-to-level-3 |
| Mount Hermon | Syria | closed-now | the top lies on the Syria-Lebanon line inside a military zone and is closed; visitors ride the ski-area chairlift on the south-west shoulder to about 2,040 m |  | curator's knowledge, no link |
| Stromboli | Italy | closed-now | summit area closed: visitors may walk alone to 290 m and with a guide to 400 m on a 924 m mountain (Lipari mayor's ordinance 16 of 2025) | 2025-05-05 | https://cme.ingv.it/statodi-attivita-dei-vulcani-eoliani/archivio-documenti-protezione-civile/ordinanze-sindacali-comune-di-lipari/stromboli/2648-2025-05-05-ordinanza-sindaco-lipari-n-16/file |
| Popocatépetl | Mexico | closed-now | closed since 1994; 12 km exclusion radius | 2026-12-27 | https://www.infobae.com/mexico/2026/12/27/popocatepetl-registra-22-exhalaciones-hoy-27-de-diciembre-se-mantiene-en-amarillo-fase-2/ |
| Taal Volcano | Philippines | closed-now | Volcano Island is a permanent danger zone; no visitor boats since January 2020 | 2026-12-25 | https://tribune.net.ph/2026/12/25/taal-shows-persistent-volcanic-activity-on-christmas-day |
| Victoria Peak | Hong Kong | closed-now | tram and road reach Victoria Gap (about 400 m); the 552 m top is a fenced telecom site | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Victoria_Peak |
| Volcán de Fuego | Guatemala | closed-now | active; the cone and the ridge towards it are closed | 2026-12-24 | https://www.latintimes.com/guatemala-fuego-volcano-holiday-travel-warning-603393 |
| Kanlaon | Philippines | closed-now | Alert Level 3 since 22 December 2026; 6 km zone closed | 2026-12-22 | https://tribune.net.ph/2026/12/22/kanlaon-volcano-raised-to-alert-level-3-evacuation-urged-within-6km-zone |
| Sakurajima | Japan | closed-now | no entry within 2 km of the craters | 2026 | https://www.data.jma.go.jp/vois/data/tokyo/STOCK/level/PDF/level_506.pdf |
| Mount Yamantau | Russia | closed-now | closed military area |  | curator's knowledge, no link |
| Mount Bromo | Indonesia | closed-now | 250 steps to the crater rim; at Level II (December 2026) everyone is asked to stay 1 km away | 2026-12 | https://magma.esdm.go.id/v1/gunung-api/laporan/334407?signature=01897d10e18f975fa19e77efd8d777c9a9f7d0d8b857fd80bd56bfc9d8d42dba |
| Mount Suribachi | Japan | closed-now | Iwo Jima is closed to civilians |  | curator's knowledge, no link |
| Mount Merapi | Indonesia | closed-now | climbing trails shut since 2018 | 2026 | https://www.kompas.tv/info-publik/677925/ramai-ajakan-buka-jalur-pendakian-gunung-merapi-tngm-ingatkan-risiko-bahaya |
| Mount Unzen | Japan | closed-now | hikers reach Fugendake (1,359 m); the higher Heisei-shinzan dome is a no-entry zone | 2026 | https://www.japan-guide.com/e/e4452.html |
| Mount Nyiragongo | Democratic Republic of the Congo | closed-now | treks suspended (2021 eruption and conflict) | 2026 | https://www.mountnyiragongo.com/complete-travel-guide-to-visiting-mount-nyiragongo-from-kigali/ |
| Nevado del Ruiz | Colombia | closed-now | upper mountain closed by the national park because of activity |  | curator's knowledge, no link |
| Soufrière Hills | United Kingdom | closed-now | inside Montserrat's exclusion zone | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Soufrière_Hills |
| Anamudi | India | closed-now | inside Eravikulam National Park; ascent not allowed without special permission (curator's memory) |  | curator's knowledge, no link |
| Mount Aso | Japan | closed-now | crater zone closed (1 km in December 2026); check before any walk to Takadake | 2026-12 | https://www.data.jma.go.jp/vois/data/tokyo/STOCK/level/PDF/level_503.pdf |
| Semeru | Indonesia | closed-now | closed within 5 km of the crater (2026) | 2026-12 | https://magma.esdm.go.id/v1/gunung-api/laporan/334412?signature=bd4ee5667067c00d8f85d3d9f27f96d05d5312c82ff07faa2433a94618e6820c |
| Dukono | Indonesia | closed-now | continuously erupting; observatory asks people to stay 4 km away (curator's memory) | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Dukono |
| Mont Agel | France / Monaco | closed-now | French air-force base on the top |  | curator's knowledge, no link |
| Mount Olympus | Cyprus | closed-now | British radar station on the top |  | curator's knowledge, no link |
| Jebel Shams | Oman | closed-now | the highest (north) top is a military site; hikers go to the south top |  | curator's knowledge, no link |
| Mount Banahaw | Philippines | closed-now | sacred mountain; summit trails closed by the environment department since 2004 |  | curator's knowledge, no link |
| Pilot Mountain | United States | closed-now | road to Little Pinnacle overlook; the Big Pinnacle top is closed | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Pilot_Mountain_(North_Carolina) |
| Volcán de Colima | Mexico | closed-now | active; closed | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Volcán_de_Colima |
| Mount Graham | United States | closed-now | the summit area is a closed red-squirrel refuge |  | curator's knowledge, no link |
| Tai Mo Shan | Hong Kong | closed-now | road to the gate of the weather-radar station; the top itself is fenced |  | curator's knowledge, no link |
| Mount Sinabung | Indonesia | closed-now | closed since the 2010s eruptions |  | curator's knowledge, no link |
| Puig Major | Spain | closed-now | military radar on the top |  | curator's knowledge, no link |
| Pacaya | Guatemala | closed-now | the trail stops at Cerro Chino; the summit cone is closed | 2026 | https://www.bucketlistly.blog/posts/pacaya-volcano-complete-hiking-guide |
| Pidurutalagala | Sri Lanka | closed-now | military and broadcasting zone on the top; public access restricted (curator's memory) | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Pidurutalagala |
| Mount Asama | Japan | closed-now | the top (Kamayama) is a no-entry zone; hikers stop at Maekake-yama when the level allows |  | curator's knowledge, no link |
| Mount Bulusan | Philippines | closed-now | 4 km permanent danger zone | 2026 | https://www.phivolcs.dost.gov.ph/volcano-alert-levels/ |
| Lewotobi | Indonesia | closed-now | erupting since 2024; exclusion zone (curator's memory) |  | curator's knowledge, no link |
| Mount Lao - Jufeng | China | closed-now | cable car and a ring path lead to viewing decks near 1,100 m; the very top is a closed military site (curator's memory: check) |  | curator's knowledge, no link |
| Mount Hakone | Japan | closed-now | ropeway to Owakudani; the trail to Kamiyama, the top, is closed by volcanic gas rules |  | curator's knowledge, no link |
| Chembra Peak | India | closed-now | trekking allowed only to the heart-shaped lake (curator's memory) |  | curator's knowledge, no link |
| Mount Marapi | Indonesia | closed-now | closed after the December 2023 eruption (curator's memory) | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Mount_Marapi |
| Kukenán Tepuy | Venezuela | closed-now | closed to climbers since 1997 | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Kukenán-tepui |
| Ulawun | Papua New Guinea | closed-now |  |  | curator's knowledge, no link |
| Rincón de la Vieja Volcano | Costa Rica | closed-now | crater trail closed since 2011 |  | curator's knowledge, no link |
| Stok Kangri | India | closed-now | closed to trekkers and climbers by the local authority since 2020 (curator's memory) |  | curator's knowledge, no link |
| Montaña de Tindaya | Spain | closed-now | sacred mountain with rock engravings; access is not allowed without a permit (curator's memory) |  | curator's knowledge, no link |
| Mount Ibu | Indonesia | closed-now | erupting since 2024; wide exclusion radius (curator's memory) |  | curator's knowledge, no link |
| Shinmoedake | Japan | closed-now | no-entry zone |  | curator's knowledge, no link |
| Reventador | Ecuador | closed-now | continuously active |  | curator's knowledge, no link |
| Mount Santo Tomas | Philippines | closed-now | road to the relay stations; tourism in the forest reserve was stopped by a 2014-2015 environmental protection order - confirm before use |  | curator's knowledge, no link |
| Mount Kusatsu-Shirane | Japan | closed-now | summit and Yugama crater off limits since the 2018 eruption; unrest again in 2025-2026 | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Mount_Kusatsu-Shirane |
| Mount Bross | United States | closed-now | summit closed since 2005 (private mining land) | article text read 2026-12-30 | https://en.wikipedia.org/wiki/Mount_Bross |
| Barujari cone | Indonesia | closed-now | active cone inside Rinjani's caldera; 1.5 km radius closed |  | curator's knowledge, no link |
| Núi Bài Thơ | Vietnam | closed-now | closed to visitors since 2017 (curator's memory) |  | curator's knowledge, no link |
| Huangshan - Lotus Peak (Lianhua Feng) | China | closed-now | the high point of Huangshan; steep steps; Lotus Peak and Celestial Capital Peak are opened in turn, about five years each - Lotus Peak has been in its closed turn since spring 2024 (which one is closed now is the curator's memory: check) | 2026 | https://en.wikivoyage.org/wiki/Huangshan |

## How far each field can be trusted

- **Summit point.** Read `point_check` first: `ok` (2695), `repaired` (217), `doubtful` (150 - do not use for a 150 m test without a look), `unchecked` (0). Best when `coordinate_source` is `OpenStreetMap peak node` and `osm_match` is `wikidata tag` or `same name` (2231 entries have an OpenStreetMap node). Wikidata-only points (643) can be hundreds of metres off, or on the massif instead of the top. `elevation model (derived)` points (185) are the model's highest cell near the listed place - good to about 100-150 m, not surveyed. Still doubtful after the repair: 47 entries with a model height more than 150 m under the stated height and 83 with ground more than 40 m higher within 250 m. Many 'natural=volcano' nodes are mapped in the crater, not on the highest rim point.
- **Height.** Wikipedia infobox, else Wikidata, else the OpenStreetMap `ele` tag. `elevation_spread_m` shows disagreement; for a +/-50 m test, check any entry whose spread is over 30 m. A few entries have no height at all.
- **Reach.** `high` = hand judgement on a well-known mountain, or map and text agree. `medium` = one machine source. `low` = key words or list membership only. Machine rules cannot see `trek`, and a mapped path says nothing about how hard the way below the top is. Hand judgements come from memory, not from a guidebook opened in this session.
- **Status.** Only the flags with a `status_source` link were read in a source (most come from the research notes of December 2026). Flags marked 'curator' are from memory. `open` means only that nothing was found against it; volcano alert levels change overnight.
- **Page views.** `exact` figures are from the page-view service. `lower bound` figures are the clickstream sum (median 98 % of exact on 58 well-read articles; lower on little-read ones; an article renamed during the year is under-counted). They measure readers of English Wikipedia, not hikers: famous unclimbed peaks rank high, well-loved local hills rank low, and a news spike can lift an obscure top (Nub Peak, rank 30, has all its views in August-November 2026).
- **Lists.** Wikidata 'part of' lists are exact as far as Wikidata is. Lists taken from page links can contain a few extra neighbours (Wainwrights and US fourteeners most of all).
- **hikers_per_year.** Present for 20 entries only, each with its source; several count visitors rather than people on the top (the note says which).

## Known gaps

- **OpenStreetMap check incomplete.** Only 1243 of 3062 entries were checked at the top. The others rest on text or lists, and their point is not snapped to a mapped node unless the bulk peak download had it.
- **Left out for want of evidence, not for want of merit:** 799 candidates passed the popularity bar but showed no path, road or lift in the sources reached. 271 of them were never looked up on the map at all (`osm_checked: false` in `dropped.json`) - the first place to look for missing Alpine, Andean, African and Scandinavian tops. The others were looked up and had no mapped way within 80 m of the point (which can also mean the Wikidata point is off the top).
- **Hand-list names not found in open data:** Mount Damas, Mount Kulis, Tà Xùa, Lảo Thẩn.
- **Exact 12-month page views** exist for 459 entries; the rest carry the clickstream lower bound, and summits without an English article have none.
- **Local-language popularity** (Japanese, Korean, Chinese, Thai, Vietnamese Wikipedias) was not measured; those countries are carried by their named lists.
- **Border peaks** take the first country Wikidata lists. **Region** is Wikidata's administrative unit and can be a municipality.
- **Not covered at all:** popular hill-tops that Wikidata does not type as mountain / hill / summit / volcano (cliffs, rock formations, viewpoints), and hikers' favourites with no Wikipedia article outside the five hand-listed countries.
- **Trek / scramble** are under-called outside the hand overrides.

## Limits met (stated plainly)

- **Wikimedia APIs** answered this client name with HTTP 429 above roughly 500 requests an hour (all services together). The scripts were slowed to one request every 7.6 s. That is why exact page views were fetched one by one for only part of the list and the monthly clickstream dumps (bulk files meant for this) were used for the rest.
- **Overpass.** `overpass-api.de` returned 406 for this client name and was not used. Two other public servers timed out (504). `overpass.openstreetmap.fr` worked in windows of a few minutes and then refused connections for 5-10 minutes, again and again, at every pace tried (12 s, 30 s and 45 s between requests); batches of 50 points were rejected (HTTP 413). Because of this (a) the world-wide download of peak nodes carrying a Wikidata id stopped after 59 of 116 tiles - everything south of 30 N and the far west of North America - so many European and North American entries were matched to a node only through the per-summit look-up; (b) a world-wide look-up of nodes by Wikidata id was tried once, answered 405 and was dropped as too heavy for a shared server; (c) the per-summit look-up covers only part of the list.
- **Elevation service** (api.opentopodata.org): about 600 requests in all, under its limit of 1,000 a day and one a second.
- **Nominatim** was not used in the first pass. In the second pass (gap check) it was used for name searches only: about 350 requests, one a second, one job at a time.
- Web search was not used.
- **Second pass:** Overpass answered for about eight minutes and then refused connections again, so the last 240 of 391 never-checked candidates are still unchecked.

## Why candidates were dropped

| reason | count |
|---|---|
| no evidence found of a path, road or lift to the top | 799 |
| technical and not famous enough to keep | 601 |
| popularity evidence below the bar | 322 |
| low hill with a public road over the top | 33 |
| same summit as 'Mount Stong' | 1 |
| same summit as 'Mount Argopuro' | 1 |
| same summit as 'Mount Hakone' | 1 |
| same summit as 'Mount Issaikyō' | 1 |
| same summit as 'Mount Asahi' | 1 |
| same summit as 'Yuan Shan' | 1 |
| same summit as 'Eldfell' | 1 |
| same summit as 'Montserrat' | 1 |
| same summit as 'Agastya Mala' | 1 |
| same summit as 'Korab' | 1 |
| same summit as 'Mount Kirishima' | 1 |

Plus 682 dropped earlier as 'not one summit' (`dropped_stage1.json`).

## Scripts (run order)

`polite.py` (cached, paced fetching) - `harvest_wd.py`, `wd_extra.py`, `details.py` (pool) - `harvest_lists.py` (list pages) - `harvest_osm.py` (peak nodes) - `clickstream.py` - `assemble.py`, `shortlist.py` - `curated_ph.py`, `curated_sea.py`, `curated_resolve.py`, `curated_world.py` (hand lists and overrides) - `wikitext.py`, `dewiki.py`, `extids.py` - `osm_access.py` - `pv_fetch.py` - `details2.py` - `build.py`, `classify.py`, `nonsummit.py`, `geo.py` - `dem_check.py` - `select_final.py` - `make_readme.py`. Every network answer is cached under `cache/`; every script skips what it already has. The twelve monthly clickstream totals (1.1 GB) were deleted after use; `clickstream.py` rebuilds them in about 12 minutes, and `clickstream_cands.json` keeps the monthly numbers of every candidate.

## Second pass: gap check of 30 December 2026

The coordinator named well-known tops that the first pass had missed (China's tourist mountains above all: Wikidata types them as ranges or scenic areas, so they never entered the pool) and five errors. This pass added **92 entries** (71 named by the coordinator, 21 rescued by the curator from the first pass's dropped list), all marked `included_because: "gap check 2026-12-30"` and `gap_check`.

How they were built:
- **Point.** Each name was searched in OpenStreetMap by name (Nominatim, one request a second) inside a small box around a rough position, in the local script first; Philippine names were matched in the Philippine peak download. The entry is ONE point - the top visitors stand on. Where that is not the mountain's true high point the note says so, `related_article` / the page-view basis says the article is about the whole mountain, and the height is the point's own (OpenStreetMap `ele` tag, else the curator's figure) - never the article's. Three points are not peak nodes: two lift stations and one viewpoint (`coordinate_source` says so).
- **Reach and status** are the curator's judgement from memory. `reach_basis` says whether the map agrees ("and the map agrees"), merely shows a path, or shows nothing. Two status links come from the research notes (Stromboli's ordinance, the Huangshan rotation).
- **Page views.** Exact figures were fetched for the 42 new articles; entries without an English article of their own have none.
- **Checks.** The elevation-model check ran on every new and moved point; the point-repair step is switched off for these entries so that a deliberately chosen visitors' point is not moved to the true top.

| added | country | reach | status | point | height m | note |
|---|---|---|---|---|---|---|
| Cerro Campanario | Argentina | ride | open | OpenStreetMap peak node | 1049 | chairlift (or a steep half-hour path) to the lookout on top |
| Cerro Otto | Argentina | ride | open | OpenStreetMap peak node | 1405 | gondola and a road to the top |
| Mount Coot-tha (lookout hill) | Australia | ride | open | OpenStreetMap peak node | 226 | road to the lookout on One Tree Hill (226 m), the visited top; the mountain's high point (287 m, transmitter towers) is close by |
| Hoher Dachstein | Austria | technical | open | OpenStreetMap peak node | 2995 | glacier crossing and a via ferrata, normally with a guide; the cable car stops at the Hunerkogel (2,687 m) at the glacier's edge |
| Kitzsteinhorn - Gipfelstation (Top of Salzburg) | Austria | ride | open | OpenStreetMap aerialway station (the place visitors stand) | 3029 | lifts reach the Gipfelstation platform at 3,029 m, the place visitors stand; the true top (3,203 m), about 200 m away, is a secured alpine climb of about an hour |
| Untersberg - Salzburger Hochthron | Austria / Germany | walk-up | open | OpenStreetMap peak node | 1853 | cable car to the Geiereck station (1,776 m), then about half an hour on a path; the massif's high point is the Berchtesgadener Hochthron (1,972 m), a longer walk |
| Huayna Potosí | Bolivia | technical | open | OpenStreetMap peak node | 6088 | guided two-day glacier climb, sold in La Paz as a first 6,000 m peak |
| Pedra Bonita | Brazil | walk-up | open | OpenStreetMap peak node | 693 | half-hour path from the hang-glider ramp road |
| Mont Tremblant | Canada | ride | open | Wikidata | 927 | gondola to the resort summit; the park's high point, Pic Johannsen (968 m), is a hike |
| Osorno | Chile | technical | permit-or-cap | OpenStreetMap peak node | 2652 | guided glacier climb; park registration |
| Villarrica | Chile | technical | permit-or-cap | OpenStreetMap peak node | 2861 | guided climb on snow with crampons and ice axe; closed whenever the alert level rises - its state in December 2026 was not confirmed |
| Fanjingshan - Red Clouds Golden Summit (Hongyun Jinding) | China | scramble | permit-or-cap | OpenStreetMap peak node | 2336 | cable car, a long boardwalk, then steep steps with iron chains up the rock pillar; timed tickets with a daily cap; the massif's high point, Fenghuang Shan (2,570 m), is not open to visitors |
| Huangshan - Bright Summit (Guangming Ding) | China | walk-up | open | OpenStreetMap peak node | 1860 | cable cars lift visitors to the upland; Bright Summit is the top most of them walk to on stone steps; the high point of Huangshan is Lotus Peak (1,864 m) |
| Huangshan - Lotus Peak (Lianhua Feng) | China | walk-up | closed-now | OpenStreetMap peak node | 1865 | the high point of Huangshan; steep steps; Lotus Peak and Celestial Capital Peak are opened in turn, about five years each - Lotus Peak has been in its closed turn since spring 2024 (which one is closed now is the curator's memory: check) |
| Mount Danxia - Zhanglao Peak | China | walk-up | open | OpenStreetMap peak node | 409 | stairways (a cable car goes part-way) to the visited top; the massif's high point, Bazhai (619 m), is elsewhere |
| Mount Hua - South Peak (Nanfeng) | China | walk-up | open | OpenStreetMap peak node | 2150 | the high point; most visitors ride the North Peak or West Peak cable car and walk the stone stairways between the peaks (chains on the steep flights) |
| Mount Lao - Jufeng | China | walk-up | closed-now | OpenStreetMap peak node | 1132 | cable car and a ring path lead to viewing decks near 1,100 m; the very top is a closed military site (curator's memory: check) |
| Mount Lu - Dahanyang Peak | China | walk-up | open | OpenStreetMap peak node | 1473 | the high point, a walk from the park road; most visitors stay around Guling and the viewpoints or walk up Five Old Men Peak (1,436 m) |
| Mount Putuo - Foding Shan | China | ride | open | OpenStreetMap peak node | 300 | ropeway to the Huiji Temple just under the top, or about 1,000 stone steps |
| Mount Qingcheng - Laojun Pavilion (Pengzu Peak) | China | walk-up | open | OpenStreetMap peak node | 1267 | front mountain: cable car part-way, then steps to the pavilion on the top |
| Mount Wudang - Tianzhu Peak (Golden Hall) | China | walk-up | open | OpenStreetMap peak node | 1613 | the Golden Hall stands on the top; cable car to the Taihe Palace below it, then steps |
| Purple Mountain (Nanjing) - Toutuo Ling | China | ride | open | OpenStreetMap peak node | 425 | chairlift and a road to the top; also walking paths |
| Wugong Mountain - Golden Summit (Baihe Peak) | China | walk-up | open | OpenStreetMap peak node | 1918 | two cable-car stages to about 1,600 m, then about an hour on boardwalks and steps |
| Rucu Pichincha | Ecuador | scramble | open | OpenStreetMap peak node | 4696 | TeleferiQo cable car to 3,945 m, then 3-5 hours on foot; a rock scramble (or a loose sand slope) under the top |
| Sierra Negra (Galápagos) | Ecuador | walk-up | permit-or-cap | OpenStreetMap peak node | 1124 | guided walk to the caldera rim, the visitors' goal; national-park guide compulsory |
| Watzmann - Hocheck | Germany | walk-up | seasonal | OpenStreetMap peak node | 2651 | the walkers' top, a long steep path from the Watzmannhaus hut; the higher Mittelspitze (2,713 m) and the traverse need scrambling on an exposed ridge |
| Mount Afadja (Afadjato) | Ghana | walk-up | open | OpenStreetMap peak node | 587 | steep hour's walk with a local guide; entry fee |
| Mount Nimba (Mont Richard-Molard) | Guinea / Ivory Coast | walk-up | permit-or-cap | Wikidata | 1752 | the top of Guinea and Ivory Coast inside a strict nature reserve: guided walk from the Guinean side with a permit |
| Shek O Peak (Dragon's Back) | Hong Kong | walk-up | open | Wikidata | 276 | the high point of the Dragon's Back ridge walk |
| Kudremukh | India | walk-up | permit-or-cap | OpenStreetMap peak node | 1892 | long day walk (about 18 km) in the national park; forest-department permit with a daily cap, and a local guide |
| Marmolada - Punta Rocca | Italy | ride | open | OpenStreetMap peak node | 3310 | cable car from Malga Ciapela to the Punta Rocca station and terrace (about 3,265 m); the true top of the Marmolada, Punta Penia (3,343 m), is a glacier or via-ferrata climb |
| Monte Baldo - Cima Valdritta | Italy | walk-up | open | OpenStreetMap peak node | 2218 | the high point of Monte Baldo, about three hours along the ridge from the Malcesine cable car; most cable-car visitors stay on the ridge by the top station (about 1,760 m) |
| Sass Pordoi | Italy | ride | open | OpenStreetMap peak node | 2950 | cable car from the Pordoi Pass to the top |
| Stromboli | Italy | walk-up | closed-now | OpenStreetMap peak node | 926 | summit area closed: visitors may walk alone to 290 m and with a guide to 400 m on a 924 m mountain (Lipari mayor's ordinance 16 of 2025) |
| Tofana di Mezzo | Italy | ride | seasonal | OpenStreetMap peak node | 3244 | Freccia nel Cielo cable car to just under the top, then a few minutes on a secured path; runs in the summer and winter seasons only |
| Mount Inari (Inariyama) | Japan | walk-up | open | OpenStreetMap peak node | 233 | the top of the Fushimi Inari shrine loop, two to three hours round through the torii gates |
| Mount Usu - ropeway top | Japan | ride | open | OpenStreetMap aerialway station (the place visitors stand) | 560 | ropeway to the upper station and the crater lookouts (about 560 m); the true top, O-Usu (733 m), is a no-entry zone on an active volcano |
| Point Lenana (Mount Kenya) | Kenya | trek | permit-or-cap | OpenStreetMap peak node | 4985 | the walkers' top of Mount Kenya, on a 3-5 day trek; park fees and guide |
| El Tepozteco | Mexico | walk-up | open | OpenStreetMap peak node | 2369 | steep 2 km stair path to the small pyramid on the cliff top; archaeological-site fee |
| Lovćen - Jezerski vrh | Montenegro | walk-up | open | OpenStreetMap tourism viewpoint (the place visitors stand) | 1596 | road to a car park, then 461 steps to the Njegos mausoleum on the top; the massif's high point, Stirovnik (1,749 m), is a closed transmitter site |
| Avalanche Peak (Arthur's Pass) | New Zealand | scramble | open | OpenStreetMap peak node | 1833 | steep marked route with some scrambling; dangerous in snow |
| Queenstown Hill (Te Tapunui) | New Zealand | walk-up | open | OpenStreetMap peak node | 907 |  |
| Isthmus Peak | New Zealand / United States | walk-up | seasonal | OpenStreetMap peak node | 1390 | track closed for deer fawning from about 20 November to 20 December each year |
| Reinebringen | Norway | walk-up | open | OpenStreetMap peak node | 484 | about 1,980 stone steps laid by Sherpas; not advised in snow |
| Segla | Norway | walk-up | open | OpenStreetMap peak node | 639 | steep path |
| Machu Picchu Mountain (Montaña Machu Picchu) | Peru | walk-up | permit-or-cap | OpenStreetMap peak node | 3061 | Inca stairway of about 1.5-2 hours from the ruins; timed ticket with a daily cap |
| Mount Ayaas | Philippines | walk-up | open | OpenStreetMap peak node | 590 |  |
| Mount Baco | Philippines | trek | permit-or-cap | OpenStreetMap peak node | 2488 | Mounts Iglit-Baco Natural Park; seldom climbed |
| Mount Bira-bira | Philippines | walk-up | open | OpenStreetMap peak node | 570 |  |
| Mount Dayungan | Philippines | walk-up | open | OpenStreetMap peak node | 900 |  |
| Mount Fato | Philippines | walk-up | open | OpenStreetMap peak node | 1625 |  |
| Mount Iraya | Philippines | walk-up | open | OpenStreetMap peak node | 1009 | Batanes; steep, often in cloud; guide advised |
| Mount Lubog | Philippines | walk-up | open | OpenStreetMap peak node | 950 |  |
| Mount Lumot | Philippines | trek | open | OpenStreetMap peak node | 2110 |  |
| Mount Maranat | Philippines | walk-up | open | OpenStreetMap peak node | 830 |  |
| Mount Mayapay | Philippines | walk-up | open | OpenStreetMap peak node | 675 |  |
| Mount Oriod | Philippines | walk-up | open | OpenStreetMap peak node | 1180 |  |
| Mount Oro | Philippines | walk-up | open | OpenStreetMap peak node | 320 |  |
| Mount Pigingan | Philippines | walk-up | open | OpenStreetMap peak node | 1330 |  |
| Mount Polis | Philippines | walk-up | open | OpenStreetMap peak node | 1895 |  |
| Mount Sapari | Philippines | walk-up | open | OpenStreetMap peak node | 851 |  |
| Mount Telakawa | Philippines | walk-up | open | OpenStreetMap peak node | 630 |  |
| Mount Tres Marias (Biliran) | Philippines | walk-up | open | OpenStreetMap peak node | 1346 |  |
| Aneto | Spain | technical | open | OpenStreetMap peak node | 3404 | glacier (crampons and ice axe) and the exposed Paso de Mahoma just under the top; climbed by thousands each summer |
| Titlis - Klein Titlis | Switzerland | ride | open | OpenStreetMap peak node | 3062 | cable car to Klein Titlis; the true top of Titlis (3,238 m) is a glacier walk beyond and is not where visitors go |
| Mount Hermon | Syria | walk-up | closed-now | OpenStreetMap peak node | 2814 | the top lies on the Syria-Lebanon line inside a military zone and is closed; visitors ride the ski-area chairlift on the south-west shoulder to about 2,040 m |
| Teapot Mountain (Wu'er Chahu Shan) | Taiwan | scramble | open | OpenStreetMap peak node | 599 | an easy walk to the foot of the teapot rock; the top is a short scramble through the rock with fixed ropes |
| Flattop Mountain (Anchorage) | United States | scramble | open | OpenStreetMap peak node | 1070 | short and very popular; hands needed on the rocky last stretch |
| Koko Crater (Koko Head stairs) | United States | walk-up | open | OpenStreetMap peak node | 366 | 1,048 railway-tie steps to the top of the rim |
| Mount Hollywood | United States | walk-up | open | OpenStreetMap peak node | 492 | Griffith Park trail from the observatory |
| South Sister | United States | walk-up | permit-or-cap | OpenStreetMap peak node | 3158 | long non-technical climb; Central Cascades wilderness permit in season |
| Jezercë (rescued) | Albania | scramble | open | Wikidata | 2694 | long walk with a scramble at the top |
| Mount Jamanota (rescued) | Aruba | ride | open | OpenStreetMap peak node | 188 | road to the top (Aruba's high point) |
| Mountain of Smoke (rescued) | Bahrain | walk-up | open | OpenStreetMap peak node | 134 | Bahrain's high point (134 m); a track leads to the top |
| Parinacota (rescued) | Chile / Bolivia | technical | open | OpenStreetMap peak node | 6380 | guided snow climb |
| Cayambe (rescued) | Ecuador | technical | permit-or-cap | OpenStreetMap peak node | 5790 | guided glacier climb |
| San Vicente (rescued) | El Salvador | walk-up | open | OpenStreetMap peak node | 2182 |  |
| Dhupgarh (rescued) | India | ride | open | OpenStreetMap peak node | 1352 | road and a short walk to the sunset point on the top |
| Hatu peak (rescued) | India | ride | open | Wikidata | 3400 | road to the temple on the top |
| Himavad Gopalaswamy Betta (rescued) | India | ride | permit-or-cap | Wikidata | 1442 | forest-department bus to the temple on the top; private vehicles are not allowed up |
| Kalo Dungar (rescued) | India | ride | open | OpenStreetMap peak node | 462 | road to the temple on the top |
| Ranipuram (rescued) | India | walk-up | open | OpenStreetMap peak node | 1046 |  |
| Imja Tse (rescued) | Nepal | technical | permit-or-cap | OpenStreetMap peak node | 6165 | guided trekking peak (Imja Tse); glacier and fixed ropes; permit |
| Lobuche (rescued) | Nepal | technical | permit-or-cap | elevation model (derived) | 6145 | Lobuche East is a guided trekking peak; permit |
| Mera Peak (rescued) | Nepal | technical | permit-or-cap | OpenStreetMap peak node | 6476 | guided trekking peak sold to fit novices; glacier; permit |
| Idanre Hills (rescued) | Nigeria | walk-up | open | Wikidata |  | about 660 steps |
| Table of Jugurtha (rescued) | Tunisia | walk-up | open | OpenStreetMap peak node | 1271 | rock-cut stairway onto the mesa |
| Great Dun Fell (rescued) | United Kingdom | walk-up | open | OpenStreetMap peak node | 848 | the Pennine Way crosses the top beside the radar station; the road is closed to public cars |
| Kinnoull Hill (rescued) | United Kingdom | walk-up | open | OpenStreetMap peak node | 222 |  |
| Sawel Mountain (rescued) | United Kingdom | walk-up | open | OpenStreetMap peak node | 678 |  |
| Traprain Law (rescued) | United Kingdom | walk-up | open | Wikidata | 215 | small walk-up hill |
| Heart Mountain (rescued) | United States | walk-up | open | OpenStreetMap peak node | 2476 | trail on a nature-preserve ranch |

**Named but not added**

- Not found in OpenStreetMap or Wikidata under any spelling tried: Mount Kupapey, Mount Sawi, Mount Bungkol Baka, Mount Costa, Mount Nagchayan.
- Already in the first list under another name: Gerlachovský štít; Sandakphu; Pat Sin Leng's high point (as Wong Leng); Vulcano; Mount Jumbo (it is Mount Yangbew, La Trinidad).

**Errors fixed**
1. The four Taiwan entries without a name now carry romanised names (Songbaikeng Shan, Juxing Shan, Tianshang Shan, Dabaliujiu Shan).
2. Mount Paektu: the Wikidata point was about 156 km off. The point is now the mapped node of Changgun (Janggun) Peak, 41.9934 N 128.0783 E.
3. Byeonsan: the 10 m height was the elevation model read at a Wikidata point on the coast. The point is now Gwaneumbong, the walkers' top (see its note). Snakehead Hill: 20 m is right (a low headland hill in Penghu that is on the Xiao Baiyue list); the note says so.
4. Baba Budangiri and Burkhan Khaldun now sit on mapped peak nodes found by name.
5. 43 more doubtful Wikidata points were moved onto mapped peak nodes found by name (same Wikidata id on the node, or same name and a fitting height); `osm_match` begins with 'second pass'. 'Pichincha Volcano' is now stated to be Guagua Pichincha, with Rucu Pichincha as its own entry.

**Also changed in this pass (curator's initiative)**
- 150 more never-checked candidates were looked up on the map while the server answered; 44 of them now show a path, road or lift and entered under the first pass's ordinary rules (their `included_because` is the usual one, not the gap check).
- Two machine sanity rules were added: a peak on the list of Alpine 4,000 m peaks, or any top over 5,500 m, is `technical` unless a hand judgement or a mapped T1-T3 path says otherwise. This removed a few glacier peaks that a mapped climbers' line had let in as walks.
- Hand status added: Stok Kangri closed (curator's memory); Cerro Toco, Ritacuba Blanco, Mount Speke, Haba Snow Mountain and Harmukh given hand classes.
- Still open: ten gap entries keep a doubtful point check (Stromboli, Hoher Dachstein, Hatu peak, Sierra Negra, San Vicente, Idanre Hills, Mount Polis, Pedra Bonita, Mount Sapari, Mount Baco); Baba Budangiri sits on its mapped node but the model still shows higher ground beside it; which Huangshan peak is in its closed turn, the closed top of Mount Lao and several permit notes are from memory.

