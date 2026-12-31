"""Classes that mean 'this article is not one summit' (ranges, regions, islands, town quarters, ruins ...)."""
HARD = {
 "Q46831": "mountain range", "Q23442": "island", "Q1161185": "volcanic island", "Q839954": "archaeological site", "Q123705": "neighborhood",
 "Q1969642": "neighborhood in San Francisco", "Q20968646": "neighborhood of Moscow", "Q486972": "human settlement", "Q3957": "town", "Q532": "village",
 "Q5084": "hamlet", "Q75520": "plateau", "Q35666": "glacier", "Q755017": "tell", "Q34763": "peninsula", "Q185113": "cape", "Q23397": "lake",
 "Q133056": "mountain pass", "Q57831": "fortress", "Q878223": "highland", "Q55075651": "upland", "Q1092661": "moorland", "Q160091": "plain",
 "Q55818": "impact crater", "Q1174791": "escarpment", "Q873398": "cuesta", "Q519105": "volcanic field", "Q2895674": "volcanic group",
 "Q2624046": "mountain chain", "Q674541": "low mountain range", "Q3777462": "alpine group", "Q514999": "alpine subgroup", "Q878077": "ice cap",
 "Q22009162": "ice dome", "Q12018178": "geomorphological district", "Q56061": "administrative territorial entity", "Q149621": "district",
 "Q188509": "suburb", "Q133442": "city-state", "Q7138926": "parliament building", "Q12404340": "biblical place", "Q200141": "necropolis",
 "Q39614": "cemetery", "Q32815": "mosque", "Q44613": "monastery", "Q88291": "citadel", "Q1497364": "building complex", "Q12292478": "estate",
 "Q424857": "oaza", "Q11058522": "sango", "Q503269": "seamount", "Q674775": "submarine volcano", "Q34198935": "submerged rock",
 "Q96088545": "former geographical object", "Q41966": "metonymy", "Q132987": "anthropomorphism", "Q34442": "road", "Q5004679": "path",
 "Q3352369": "footpath", "Q1322323": "itinerary", "Q150784": "canyon", "Q188040": "quarry", "Q820477": "mine", "Q1784525": "tailings", "Q83471": "geyser",
 "Q1437459": "non-geologically related mountain range", "Q1402592": "island group", "Q33837": "archipelago", "Q46169": "national park",
 "Q740445": "mountain ridge", "Q159954": "caldera", "Q332614": "supervolcano", "Q130003": "ski resort", "Q1785071": "fort", "Q22698": "park",
 "Q22746": "urban park", "Q575759": "war memorial", "Q2772772": "military museum", "Q17431399": "national museum", "Q1076486": "sports venue",
 "Q1109069": "ski jumping hill", "Q9096832": "paleontological site", "Q736917": "geological formation", "Q5464261": "fold and thrust belt",
 "Q190147": "anticline", "Q749565": "structural basin", "Q2292632": "layered intrusion", "Q1065592": "uninhabited island", "Q202199": "inland island",
 "Q1226252": "tied island", "Q191992": "headland", "Q6502866": "cliffed coast", "Q3502482": "cultural region", "Q7940032": "volcanic desert",
 "Q1584134": "mound", "Q10460934": "artificial hill", "Q92062": "motte-and-bailey castle", "Q57821": "fortification", "Q15661340": "ancient city",
 "Q22674925": "former settlement", "Q12232785": "depopulated village", "Q204324": "volcanic crater lake", "Q2143039": "fissure vent",
 "Q3240715": "crater", "Q29430681": "triad", "Q1975546": "royal forest", "Q4421": "forest", "Q174945": "National Landscape", "Q1134686": "frazione",
 "Q875157": "resort", "Q15243209": "historic district", "Q75135432": "administrative quarter", "Q183366": "territory",
}

def hard_reason(classes):
    for c in classes:
        if c in HARD:
            return HARD[c]
    return None
