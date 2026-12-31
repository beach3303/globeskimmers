-- Small places come back from a park's reach to their own size (founder, 2026-12-30: "yes" to "shall I prepare a file to bring
-- them back to their own size?"). 263 rows from the Wikivoyage seeding carry a blanket 6 km because their category says national
-- park or nature reserve. Each was looked up on OpenStreetMap that day. A place comes back only when the map draws the thing
-- itself at our point and it is under 1 km from centre to corner (its own size plus 15% and 300 m, never under what its kind
-- gets everywhere else: 600 m, a waterfall 1,800 m), or when the map knows it only as a single spot and its name is that of a
-- single spot; 27 more are set by hand from their name (a zoo, a museum, a single tree) where the lookup gave no size. The other
-- 186, real parks and reserves among them, keep their 6 km. Two more of the same kind found that day are at the end.
-- THIS FILE ONLY TIGHTENS: it is separate from the reach files so it can be run, or not, on its own. Each line is guarded by the
-- old value, so it changes nothing that has been set since. The record: scripts/stamp-art/reach/too-wide-2026-12-30.json.
-- Run: npx wrangler d1 execute globeskimmers-attractions --remote --yes --file=scripts/stamp-art/d1-reach-too-wide-2026-12-30.sql
-- Check: python3 scripts/stamp-art/pin-audit/verify_sql.py scripts/stamp-art/d1-reach-too-wide-2026-12-30.sql
-- Bantay Abot Caves (Pagudpud): 6000 m -> 600 m. By its name: a sea cave (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wv:pagudpud-bantay-abot-caves' AND footprint_radius_m = 6000;
-- Belvoir Fortress (Gilboa`): 6000 m -> 600 m. By its name: a fortress (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q1010980' AND footprint_radius_m = 6000;
-- Bijambare Caves (Sarajevo): 6000 m -> 600 m. By its name: a show cave (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q11854236' AND footprint_radius_m = 6000;
-- Bonorong Wildlife Sanctuary (Brighton): 6000 m -> 600 m. The map draws it as tourism/zoo, 166 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q119475135' AND footprint_radius_m = 6000;
-- Bornean Sun Bear Conservation Centre (Sandakan): 6000 m -> 600 m. By its name: a rescue centre (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q18205266' AND footprint_radius_m = 6000;
-- Castillo San Cristóbal (San Juan): 6000 m -> 600 m. The map draws it as tourism/attraction, 133 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q3748608' AND footprint_radius_m = 6000;
-- Cliff Palace (Mesa Verde National Park): 6000 m -> 600 m. By its name: one cliff dwelling in Mesa Verde (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q2979068' AND footprint_radius_m = 6000;
-- Crocosaurus Cove (Darwin): 6000 m -> 600 m. A single spot on the map (tourism/attraction) and named as one.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q116205441' AND footprint_radius_m = 6000;
-- Curtain Fig Tree (East Barron): 6000 m -> 600 m. By its name: a single fig tree (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q3007781' AND footprint_radius_m = 6000;
-- David Fleay Wildlife Park (Gold Coast): 6000 m -> 600 m. By its name: a wildlife park (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q4355489' AND footprint_radius_m = 6000;
-- Drach Caves (Manacor): 6000 m -> 600 m. By its name: a show cave (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q429431' AND footprint_radius_m = 6000;
-- Farm Tomita (Furano): 8000 m -> 600 m. A lavender farm that carried 8 km.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q10954584' AND footprint_radius_m = 8000;
-- Featherdale Wildlife Park (Sydney): 6000 m -> 600 m. The map draws it as tourism/zoo, 153 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q5439615' AND footprint_radius_m = 6000;
-- Fort McHenry (Baltimore): 6000 m -> 600 m. The map draws it as historic/fort, 100 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q1438634' AND footprint_radius_m = 6000;
-- Gilindire Cave (Mersin): 6000 m -> 600 m. A single spot on the map (natural/cave_entrance) and named as one.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q18125116' AND footprint_radius_m = 6000;
-- Golden Cap (Stanton St. Gabriel): 6000 m -> 600 m. The map draws it as natural/cliff, 83 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q5579263' AND footprint_radius_m = 6000;
-- Hagerman Fossil Beds Visitor Center (Hagerman): 6000 m -> 600 m. By its name: a visitor centre (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q692370' AND footprint_radius_m = 6000;
-- Iwatayama Monkey Park (京都市西京区): 6000 m -> 600 m. By its name: a hilltop monkey park (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q15229013' AND footprint_radius_m = 6000;
-- Johor Zoo (Johor Bahru): 6000 m -> 600 m. The map draws it as tourism/zoo, 139 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q28219616' AND footprint_radius_m = 6000;
-- Kopparhatten (Söderåsen National Park): 6000 m -> 600 m. By its name: a viewpoint (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q1530442' AND footprint_radius_m = 6000;
-- Miguasha Natural History Museum (Nouvelle): 6000 m -> 600 m. By its name: a museum (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q631128' AND footprint_radius_m = 6000;
-- Mines View Park (Baguio City): 6000 m -> 600 m. The map draws it as leisure/park, 65 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q6864523' AND footprint_radius_m = 6000;
-- Miyagi Zao Fox Village (白石市): 6000 m -> 600 m. A single spot on the map (tourism/attraction) and named as one.
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q11454001' AND footprint_radius_m = 6000;
-- Monastery of Euthymius (Ma'ale Adumim): 6000 m -> 600 m. By its name: a monastery ruin (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q3320207' AND footprint_radius_m = 6000;
-- Moonlit Sanctuary Wildlife Conservation Park (Pearcedale): 6000 m -> 600 m. By its name: a wildlife park (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q6907907' AND footprint_radius_m = 6000;
-- National Gardens (Αθήνα): 6000 m -> 600 m. By its name: a city garden beside Syntagma (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q646284' AND footprint_radius_m = 6000;
-- Natura Artis Magistra Zoo (Amsterdam): 6000 m -> 600 m. By its name: a city zoo (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q713124' AND footprint_radius_m = 6000;
-- Pinnawala Elephant Orphanage (Sabaragamuwa Province): 6000 m -> 600 m. By its name: an elephant orphanage (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q2672104' AND footprint_radius_m = 6000;
-- Roman Ruins of Milreu (Faro): 6000 m -> 600 m. By its name: one ruin (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q429318' AND footprint_radius_m = 6000;
-- Rupea Citadel (Rupea): 6000 m -> 600 m. By its name: a citadel (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q12723870' AND footprint_radius_m = 6000;
-- Sea Lion Caves (Florence): 6000 m -> 600 m. By its name: a sea cave attraction (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q7439943' AND footprint_radius_m = 6000;
-- Southern Ridges Canopy Walk (Singapore): 6000 m -> 600 m. By its name: a footbridge walk (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wv:botanical-tourism-in-singapore-southern-ridges-canopy-walk' AND footprint_radius_m = 6000;
-- Tane Mahuta (Hamilton): 6000 m -> 600 m. By its name: a single kauri tree (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 600 WHERE id = 'wikidata:Q1789423' AND footprint_radius_m = 6000;
-- Auckland Zoo (Auckland): 6000 m -> 750 m. The map draws it as tourism/zoo, 354 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q2665285' AND footprint_radius_m = 6000;
-- Bird Paradise (Singapore): 6000 m -> 750 m. The map draws it as tourism/zoo, 364 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q113800717' AND footprint_radius_m = 6000;
-- Blackpool Zoo (Blackpool): 6000 m -> 750 m. The map draws it as tourism/zoo, 379 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q734260' AND footprint_radius_m = 6000;
-- Castillo de San Marcos National Monument (St Augustine): 6000 m -> 750 m. The map draws it as boundary/national_park, 259 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q387656' AND footprint_radius_m = 6000;
-- Lahore Zoo (تحصیل لاہور شہر): 6000 m -> 750 m. The map draws it as tourism/zoo, 300 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q3695337' AND footprint_radius_m = 6000;
-- Sangeh Monkey Forest (Badung): 6000 m -> 750 m. The map draws it as natural/wood, 326 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wv:tabanan-sangeh-monkey-forest' AND footprint_radius_m = 6000;
-- Springs Preserve (Las Vegas): 6000 m -> 750 m. By its name: a 73-hectare garden and museum (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q3218251' AND footprint_radius_m = 6000;
-- Taman Ujung (Karangasem): 6000 m -> 750 m. The map draws it as leisure/garden, 263 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q17489855' AND footprint_radius_m = 6000;
-- Tel Hazor (ראש פינה): 6000 m -> 750 m. The map draws it as historic/archaeological_site, 298 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q740138' AND footprint_radius_m = 6000;
-- Washington Square Park (New York): 6000 m -> 750 m. The map draws it as leisure/park, 214 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q909592' AND footprint_radius_m = 6000;
-- Willowbank Wildlife Reserve (Christchurch): 6000 m -> 750 m. The map draws it as tourism/zoo, 230 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 750 WHERE id = 'wikidata:Q8022394' AND footprint_radius_m = 6000;
-- Avdat (Mitzpe Ramon): 6000 m -> 1000 m. The map draws it as historic/archaeological_site, 450 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q791665' AND footprint_radius_m = 6000;
-- Chamizal National Memorial (El Paso): 6000 m -> 1000 m. The map draws it as leisure/park, 404 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q142686' AND footprint_radius_m = 6000;
-- Currumbin Wildlife Sanctuary (Gold Coast): 6000 m -> 1000 m. The map draws it as tourism/zoo, 523 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q5195193' AND footprint_radius_m = 6000;
-- Fort Lytton National Park (Brisbane): 6000 m -> 1000 m. The map draws it as leisure/nature_reserve, 565 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q48642' AND footprint_radius_m = 6000;
-- Galway's Land National Park (Nuwara Eliya): 6000 m -> 1000 m. The map draws it as boundary/national_park, 522 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q5519450' AND footprint_radius_m = 6000;
-- Hamilton Zoo (Hamilton): 6000 m -> 1000 m. The map draws it as tourism/zoo, 492 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q3115846' AND footprint_radius_m = 6000;
-- Lone Pine Koala Sanctuary (Brisbane): 6000 m -> 1000 m. The map draws it as tourism/zoo, 454 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q641873' AND footprint_radius_m = 6000;
-- Mt Fuji Subaru 5th Station (Fujikawaguchiko): 20000 m -> 1000 m. A bus station on the mountain that carried Mount Fuji's own 20 km: it was offered at Chureito Pagoda, 13 km away. Mount Fuji keeps its 20 km.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'icon:mt-fuji-subaru-5th-station' AND footprint_radius_m = 20000;
-- Park Avenue (Grand County): 6000 m -> 1000 m. The map draws it as natural/bare_rock, 517 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q109711' AND footprint_radius_m = 6000;
-- Rainbow Bridge National Monument (Page): 6000 m -> 1000 m. The map draws it as boundary/national_park, 569 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q1894724' AND footprint_radius_m = 6000;
-- San Francisco Maritime National Historical Park (San Francisco): 6000 m -> 1000 m. The map draws it as boundary/protected_area, 601 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q1535460' AND footprint_radius_m = 6000;
-- Tanjung Piai National Park (Serkat): 6000 m -> 1000 m. The map draws it as leisure/nature_reserve, 454 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q123271' AND footprint_radius_m = 6000;
-- Tel Megiddo & National Park (מגידו): 6000 m -> 1000 m. The map draws it as boundary/protected_area, 395 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1000 WHERE id = 'wikidata:Q208379' AND footprint_radius_m = 6000;
-- Bijilo Forest Park (Kombo North/Saint Mary): 6000 m -> 1250 m. The map draws it as leisure/nature_reserve, 756 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q859906' AND footprint_radius_m = 6000;
-- George Washington Carver National Monument (Diamond): 6000 m -> 1250 m. The map draws it as boundary/national_park, 748 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q967224' AND footprint_radius_m = 6000;
-- Grand-Pré National Historic Site (Kings): 6000 m -> 1250 m. The map draws it as leisure/park, 643 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q2750074' AND footprint_radius_m = 6000;
-- Jerusalem Biblical Zoo (ירושלים): 6000 m -> 1250 m. The map draws it as tourism/zoo, 799 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q2915736' AND footprint_radius_m = 6000;
-- Mount Sutro Open Space Reserve (San Francisco): 6000 m -> 1250 m. The map draws it as leisure/nature_reserve, 680 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q3322124' AND footprint_radius_m = 6000;
-- Parc Natural del Penyal d'Ifac (Calpe): 6000 m -> 1250 m. The map draws it as leisure/nature_reserve, 790 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q657937' AND footprint_radius_m = 6000;
-- Ratchaphruek Park (เชียงใหม่): 6000 m -> 1250 m. The map draws it as leisure/park, 640 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wv:samoeng-loop-ratchaphruek-park' AND footprint_radius_m = 6000;
-- Shivta (National Park) (מועצה אזורית רמת נגב): 6000 m -> 1250 m. The map draws it as boundary/protected_area, 736 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wikidata:Q2037692' AND footprint_radius_m = 6000;
-- Waimangu Volcanic Valley (Rotorua): 6000 m -> 1250 m. The map draws it as boundary/protected_area, 744 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1250 WHERE id = 'wv:rotorua-waimangu-volcanic-valley' AND footprint_radius_m = 6000;
-- Mary Cairncross Scenic Reserve (Maleny): 6000 m -> 1500 m. The map draws it as leisure/nature_reserve, 843 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1500 WHERE id = 'wikidata:Q69290437' AND footprint_radius_m = 6000;
-- Yehliu (新北市): 6000 m -> 1500 m. The map draws it as leisure/park, 941 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1500 WHERE id = 'wikidata:Q716932' AND footprint_radius_m = 6000;
-- Fortuna Waterfall (La Fortuna): 6000 m -> 1800 m. By its name: a waterfall (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q37446' AND footprint_radius_m = 6000;
-- Golitha Falls (Liskeard): 6000 m -> 1800 m. By its name: a waterfall (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q1212567' AND footprint_radius_m = 6000;
-- Gunlom Falls (Kakadu): 6000 m -> 1800 m. A single spot on the map (tourism/camp_site) and named as one.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q3324477' AND footprint_radius_m = 6000;
-- Hinulugang Taktak National Park (Antipolo): 6000 m -> 1800 m. By its name: a small park round one waterfall in Antipolo (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q1364942' AND footprint_radius_m = 6000;
-- Kurşunlu Waterfall (Aksu): 6000 m -> 1800 m. By its name: a waterfall (the map lookup gave no size).
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q981506' AND footprint_radius_m = 6000;
-- Mapleton Falls National Park (Mapleton): 6000 m -> 1800 m. The map draws it as leisure/nature_reserve, 419 m from centre to corner.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q1772511' AND footprint_radius_m = 6000;
-- Multnomah Falls (Bridal Veil): 6000 m -> 1800 m. A single spot on the map (waterway/waterfall) and named as one.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q37319' AND footprint_radius_m = 6000;
-- Serpentine Falls (Serpentine): 6000 m -> 1800 m. A single spot on the map (tourism/viewpoint) and named as one.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q957573' AND footprint_radius_m = 6000;
-- Shaki Waterfall (Սյունիքի մարզ): 6000 m -> 1800 m. A single spot on the map (waterway/waterfall) and named as one.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q38413' AND footprint_radius_m = 6000;
-- Suruli Falls (Uthamapalayam): 6000 m -> 1800 m. A single spot on the map (waterway/waterfall) and named as one.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wikidata:Q38191' AND footprint_radius_m = 6000;
-- Ton Nga Chang Waterfall (หาดใหญ่): 6000 m -> 1800 m. A single spot on the map (waterway/waterfall) and named as one.
UPDATE attractions SET footprint_radius_m = 1800 WHERE id = 'wv:hat-yai-ton-nga-chang-waterfall' AND footprint_radius_m = 6000;
