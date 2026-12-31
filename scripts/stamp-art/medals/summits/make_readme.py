"""Write README.md from the finished files (counts are computed, the prose is fixed)."""
import json, collections, os

out = json.load(open("summits.json"))
dropped = json.load(open("dropped.json"))
st1 = json.load(open("dropped_stage1.json"))
unm = json.load(open("curated_unmatched.json")) if os.path.exists("curated_unmatched.json") else []
pvrest = json.load(open("pageviews.json")) if os.path.exists("pageviews.json") else {}
N = len(out)
C = collections.Counter

def table(counter, head, top=None):
    rows = counter.most_common(top)
    s = "| %s | count |\n|---|---|\n" % head
    for k, v in rows:
        s += "| %s | %d |\n" % (k if k is not None else "(none)", v)
    return s

reach = C(o["reach"] for o in out)
status = C(o["status"] for o in out)
cont = C(o["continent"] for o in out)
country = C((o["country"] or "(none)").split(" / ")[0] for o in out)
conf = C(o["reach_confidence"] for o in out)
lvl = C(o["evidence_level"] for o in out)
csrc = C(o["coordinate_source"] for o in out)
pvb = C((o["pageviews_basis"] or "no English Wikipedia article").split(" (")[0] for o in out)
basis = C()
for o in out:
    b = o["reach_basis"] or ""
    if b.startswith("curator"): basis["hand judgement (curator)"] += 1
    elif b.startswith("OpenStreetMap"): basis["OpenStreetMap ways / lifts at the top"] += 1
    elif b.startswith("article infobox"): basis["English Wikipedia infobox 'easiest route'"] += 1
    elif b.startswith("article key words"): basis["English Wikipedia key words"] += 1
    elif b.startswith("German Wikipedia infobox"): basis["German Wikipedia infobox 'Normalweg'"] += 1
    elif b.startswith("German Wikipedia key"): basis["German Wikipedia key words"] += 1
    elif "British and Irish Hills" in b: basis["entry in the hill-walkers' database (DoBIH), route not checked"] += 1
    elif "assumed" in b: basis["assumed from a hiking list, not checked"] += 1
    else: basis["other"] += 1
flag = [o for o in out if o["flagged_no_medal"]]
osm_checked = sum(1 for o in out if o["osm_checked"])
with_dem = [o for o in out if o.get("dem_check")]
dem_low = [o for o in out if (o.get("point_check") or "").startswith("doubtful") and "under the stated height" in o["point_check"]]
dem_nb = [o for o in out if (o.get("point_check") or "").startswith("doubtful") and "higher within 250 m" in o["point_check"]]
exact = sum(1 for o in out if (o["pageviews_basis"] or "").startswith("exact"))
cross = [o for o in out if o["reach_basis"] and o["osm_checked"]]
lists = C()
for o in out:
    for l in o["lists"]:
        lists[l.split(":")[0]] += 1
reasons = C(d["reason"].split("(")[0].strip() for d in dropped)

L = []
A = L.append
A("# Popular summits that ordinary people reach - data set\n")
A("Built on 30 December 2026 from open data, with scripts kept in this folder. **%d summits.**\n" % N)
A("Files: `summits.json` (array, all fields), `summits.csv` (the main columns), `dropped.json` (every candidate left out, with the reason), "
  "`dropped_stage1.json` (left out earlier: not one summit), `records_all.json` (every candidate with all working fields). Scripts are listed at the end.\n")
A("## How to read one entry\n")
A("""| field | meaning |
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
""")
A("## Method, in the order it ran\n")
A("""1. **Candidate pool - Wikidata Query Service.** Every item typed mountain, hill, summit, volcano (and their sub-classes) with coordinates: all of them in the Philippines, Japan, South Korea, Taiwan, Hong Kong, Malaysia, Indonesia, Thailand, Vietnam; all with an English Wikipedia article in the United States, Canada, United Kingdom, Ireland, Australia, New Zealand, South Africa; three or more sitelinks elsewhere. About 114,000 items.
2. **Named lists.** From Wikidata's own 'part of' statements (Japan's 100 / 200 / 300 Famous Mountains and the regional hundreds, the Korea Forest Service 100, Adirondack 46, Seven Summits ...), from 'highest point' statements (countries, US states, Canadian provinces, Australian states, UK countries), and from the links of 37 Wikipedia list pages (Munros, Wainwrights, Colorado and California fourteeners, New England 4000-footers, Taiwan's Baiyue and Xiao Baiyue, Hong Kong, Philippines, Malaysia, Thailand, Indonesia ...), each filtered by place and height. Page links are noisy: a list label built this way can include a few neighbours that the page merely mentions.
3. **Popularity.** (a) Twelve monthly English-Wikipedia clickstream dumps (December 2025 - November 2026) summed per article: a lower bound of human page views, 93-100 %% of the exact figure on the articles checked. (b) The exact 12-month figure from the Wikimedia page-view service for as many list entries as the request budget allowed (%d of %d). (c) Wikidata sitelinks.
4. **Shortlist** (about 5,400): 4,000+ views anywhere; lower bars (views or sitelinks) for the Alps, the Nordic countries, Spain, Greece, Turkey, Morocco, Africa, Latin America, Australia, New Zealand, Canada, Ireland; nearly everything with any evidence in the nine priority Asian countries; every member of a core list.
5. **Hand lists.** Hiking staples of the Philippines, Vietnam, Thailand, Malaysia and Indonesia (HANDN names in all), written from the curator's own knowledge and matched by name to OpenStreetMap peak nodes and Wikidata items. These are inferences about popularity, not measurements. About 900 hand overrides (`curated_world.py`) set reach and status for well-known summits world-wide - also from the curator's knowledge and the two research notes.
6. **OpenStreetMap at the summit (Overpass).** For each shortlisted point: peak nodes within 1.2 km (to move the point onto the mapped peak node), every way tagged `highway` within 250 m with its `sac_scale`, hiking route relations using those ways, lift and railway stations within 350 m, summit furniture within 150 m, glacier. Done for %d of the %d final entries - the public server refused connections for long stretches (see 'Limits met').
7. **Article text.** English Wikipedia wikitext for about 5,100 candidates: the infobox 'easiest route', height, key-word counts and sentences about bans, permits and seasons. German Wikipedia infobox 'Normalweg' and key words for about 2,600.
8. **How the top is reached** - first rule that applies: hand override; OpenStreetMap lift/railway station within 300 m or public road within 120 m of a matched peak node = `ride`; infobox says glacier / rock climb = `technical`; OpenStreetMap path within 80 m = `walk-up` (sac_scale T1-T3 or untagged) or `scramble` (T4-T6, via ferrata); infobox 'easiest route'; article key words; membership of a hill-walkers' database or hiking list (assumed `walk-up`, low confidence). `trek` comes only from hand judgement or an infobox that says so.
9. **Status.** Hand flags from the two research notes (mountains.md, volcanoes.md, with their links) and from the curator's knowledge; everything else is `open` *by assumption*, with any ban / permit sentence from the article copied into `status_hint_unreviewed`.
10. **Selection.** Dropped: non-summits (ranges, regions, islands, town quarters, ruins - by Wikidata class unless an OpenStreetMap peak node carries the item's id, plus a hand list); candidates with popularity below the regional bar; candidates with no evidence of a path, road or lift to the top; technical peaks that are not famous (under 30,000 views and not on a famous list); low town hills with a road over the top.
11. **Elevation-model check and point repair.** api.opentopodata.org ('mapzen' grid, about 30 m): model height at the point and at 8 points 250 m around it. Points the model called doubtful (ground 40+ m higher within 250 m, or model 150+ m under the stated height) were searched again on a 7x7 grid (350 m) and a 5x5 grid (100 m). A better place was accepted only when its model height fits the stated height (-150 .. +60 m) and it is clearly higher than the old point (100 m for a mapped node, 40 m for a Wikidata point). If a mapped peak node lies within 200 m of it, that node is used; otherwise the point is labelled `elevation model (derived)`. This fixed volcano nodes mapped in the crater (Mount Fuji now sits on the Kengamine node) and Wikidata points on the massif. `point_repair` keeps the earlier point so the step can be undone. The same model settles the height when sources disagree by more than 50 m, and stands in when no source has a height.
""" % (exact, N, osm_checked, N))
L[-1] = L[-1].replace("HANDN", str(len(json.load(open("curated_points.json"))) + len(unm)))
A("## Counts\n")
A("**By how the top is reached**\n\n" + table(reach, "reach"))
A("**By status**\n\n" + table(status, "status"))
A("**By continent**\n\n" + table(cont, "continent"))
A("**By country (first country of border peaks)**\n\n" + table(country, "country"))
A("**What the reach class rests on**\n\n" + table(basis, "basis"))
A("**Reach confidence**\n\n" + table(conf, "confidence"))
A("**Evidence level**\n\n" + table(lvl, "level"))
A("**Summit point**\n\n" + table(csrc, "coordinate source"))
A("**Page-view figure**\n\n" + table(pvb, "basis"))
A("**Named lists (entries in the final list)**\n\n" + table(lists, "list", 60))
A("## Banned, sacred, closed or asked-against (%d) - keep out of medals\n" % len(flag))
A("| summit | country | status | note | date | source |\n|---|---|---|---|---|---|")
for o in sorted(flag, key=lambda o: (o["status"], -(o["pageviews_12mo"] or 0))):
    A("| %s | %s | %s | %s | %s | %s |" % (o["name"], o["country"], o["status"], (o["status_note"] or "").replace("|", "/"), o["status_date"] or "", o["status_source"] or "curator's knowledge, no link"))
A("")
A("## How far each field can be trusted\n")
A("""- **Summit point.** Read `point_check` first: `ok` (PC_OK), `repaired` (PC_REP), `doubtful` (PC_DOUBT - do not use for a 150 m test without a look), `unchecked` (PC_UN). Best when `coordinate_source` is `OpenStreetMap peak node` and `osm_match` is `wikidata tag` or `same name` (%d entries have an OpenStreetMap node). Wikidata-only points (%d) can be hundreds of metres off, or on the massif instead of the top. `elevation model (derived)` points (PC_DER) are the model's highest cell near the listed place - good to about 100-150 m, not surveyed. Still doubtful after the repair: %d entries with a model height more than 150 m under the stated height and %d with ground more than 40 m higher within 250 m. Many 'natural=volcano' nodes are mapped in the crater, not on the highest rim point.
- **Height.** Wikipedia infobox, else Wikidata, else the OpenStreetMap `ele` tag. `elevation_spread_m` shows disagreement; for a +/-50 m test, check any entry whose spread is over 30 m. A few entries have no height at all.
- **Reach.** `high` = hand judgement on a well-known mountain, or map and text agree. `medium` = one machine source. `low` = key words or list membership only. Machine rules cannot see `trek`, and a mapped path says nothing about how hard the way below the top is. Hand judgements come from memory, not from a guidebook opened in this session.
- **Status.** Only the flags with a `status_source` link were read in a source (most come from the research notes of December 2026). Flags marked 'curator' are from memory. `open` means only that nothing was found against it; volcano alert levels change overnight.
- **Page views.** `exact` figures are from the page-view service. `lower bound` figures are the clickstream sum (median 98 %% of exact on 58 well-read articles; lower on little-read ones; an article renamed during the year is under-counted). They measure readers of English Wikipedia, not hikers: famous unclimbed peaks rank high, well-loved local hills rank low, and a news spike can lift an obscure top (Nub Peak, rank 30, has all its views in August-November 2026).
- **Lists.** Wikidata 'part of' lists are exact as far as Wikidata is. Lists taken from page links can contain a few extra neighbours (Wainwrights and US fourteeners most of all).
- **hikers_per_year.** Present for %d entries only, each with its source; several count visitors rather than people on the top (the note says which).
""" % (csrc.get("OpenStreetMap peak node", 0), csrc.get("Wikidata", 0), len(dem_low), len(dem_nb), sum(1 for o in out if o.get("hikers_per_year"))))
pc = C((o.get("point_check") or "unchecked").split(":")[0] for o in out)
L[-1] = L[-1].replace("PC_OK", str(pc.get("ok", 0))).replace("PC_REP", str(pc.get("repaired", 0))).replace("PC_DOUBT", str(pc.get("doubtful", 0))).replace("PC_UN", str(pc.get("unchecked", 0))).replace("PC_DER", str(csrc.get("elevation model (derived)", 0)))
A("## Known gaps\n")
A("""- **OpenStreetMap check incomplete.** Only %d of %d entries were checked at the top. The others rest on text or lists, and their point is not snapped to a mapped node unless the bulk peak download had it.
- **Left out for want of evidence, not for want of merit:** %d candidates passed the popularity bar but showed no path, road or lift in the sources reached. NEVERCHK of them were never looked up on the map at all (`osm_checked: false` in `dropped.json`) - the first place to look for missing Alpine, Andean, African and Scandinavian tops. The others were looked up and had no mapped way within 80 m of the point (which can also mean the Wikidata point is off the top).
- **Hand-list names not found in open data:** %s.
- **Exact 12-month page views** exist for %d entries; the rest carry the clickstream lower bound, and summits without an English article have none.
- **Local-language popularity** (Japanese, Korean, Chinese, Thai, Vietnamese Wikipedias) was not measured; those countries are carried by their named lists.
- **Border peaks** take the first country Wikidata lists. **Region** is Wikidata's administrative unit and can be a municipality.
- **Not covered at all:** popular hill-tops that Wikidata does not type as mountain / hill / summit / volcano (cliffs, rock formations, viewpoints), and hikers' favourites with no Wikipedia article outside the five hand-listed countries.
- **Trek / scramble** are under-called outside the hand overrides.
""" % (osm_checked, N, reasons.get("no evidence found of a path, road or lift to the top", 0), ", ".join(unm) or "none", exact))
L[-1] = L[-1].replace("NEVERCHK", str(sum(1 for d in dropped if d["reason"].startswith("no evidence") and not d["osm_checked"])))
A("## Limits met (stated plainly)\n")
A("""- **Wikimedia APIs** answered this client name with HTTP 429 above roughly 500 requests an hour (all services together). The scripts were slowed to one request every 7.6 s. That is why exact page views were fetched one by one for only part of the list and the monthly clickstream dumps (bulk files meant for this) were used for the rest.
- **Overpass.** `overpass-api.de` returned 406 for this client name and was not used. Two other public servers timed out (504). `overpass.openstreetmap.fr` worked in windows of a few minutes and then refused connections for 5-10 minutes, again and again, at every pace tried (12 s, 30 s and 45 s between requests); batches of 50 points were rejected (HTTP 413). Because of this (a) the world-wide download of peak nodes carrying a Wikidata id stopped after 59 of 116 tiles - everything south of 30 N and the far west of North America - so many European and North American entries were matched to a node only through the per-summit look-up; (b) a world-wide look-up of nodes by Wikidata id was tried once, answered 405 and was dropped as too heavy for a shared server; (c) the per-summit look-up covers only part of the list.
- **Elevation service** (api.opentopodata.org): about 600 requests in all, under its limit of 1,000 a day and one a second.
- **Nominatim** was not used in the first pass. In the second pass (gap check) it was used for name searches only: about 350 requests, one a second, one job at a time.
- Web search was not used.
- **Second pass:** Overpass answered for about eight minutes and then refused connections again, so the last 240 of 391 never-checked candidates are still unchecked.
""")
A("## Why candidates were dropped\n\n" + table(reasons, "reason") + "\nPlus %d dropped earlier as 'not one summit' (`dropped_stage1.json`).\n" % len(st1))
A("## Scripts (run order)\n")
A("`polite.py` (cached, paced fetching) - `harvest_wd.py`, `wd_extra.py`, `details.py` (pool) - `harvest_lists.py` (list pages) - `harvest_osm.py` (peak nodes) - `clickstream.py` - "
  "`assemble.py`, `shortlist.py` - `curated_ph.py`, `curated_sea.py`, `curated_resolve.py`, `curated_world.py` (hand lists and overrides) - `wikitext.py`, `dewiki.py`, `extids.py` - "
  "`osm_access.py` - `pv_fetch.py` - `details2.py` - `build.py`, `classify.py`, `nonsummit.py`, `geo.py` - `dem_check.py` - `select_final.py` - `make_readme.py`. "
  "Every network answer is cached under `cache/`; every script skips what it already has. The twelve monthly clickstream totals (1.1 GB) were deleted after use; "
  "`clickstream.py` rebuilds them in about 12 minutes, and `clickstream_cands.json` keeps the monthly numbers of every candidate.\n")
open("README.md", "w").write("\n".join(L))
print("README written", len("\n".join(L)), "chars;", N, "summits;", len(flag), "flagged")

# ---------------------------------------------------------------- second pass (gap check) section, appended to the README
gp = [o for o in out if o.get("gap_check")]
named = [o for o in gp if o["gap_check"].startswith("named")]
resc = [o for o in gp if o["gap_check"].startswith("rescued")]
nf = json.load(open("gap_notfound.json")) if os.path.exists("gap_notfound.json") else []
pf = json.load(open("point_fix.json")) if os.path.exists("point_fix.json") else {}
S = []
S.append("\n## Second pass: gap check of 30 December 2026\n")
S.append("The coordinator named well-known tops that the first pass had missed (China's tourist mountains above all: Wikidata types them as ranges or scenic areas, so they never entered the pool) and five errors. "
         "This pass added **%d entries** (%d named by the coordinator, %d rescued by the curator from the first pass's dropped list), all marked `included_because: \"gap check 2026-12-30\"` and `gap_check`.\n" % (len(gp), len(named), len(resc)))
S.append("""How they were built:
- **Point.** Each name was searched in OpenStreetMap by name (Nominatim, one request a second) inside a small box around a rough position, in the local script first; Philippine names were matched in the Philippine peak download. The entry is ONE point - the top visitors stand on. Where that is not the mountain's true high point the note says so, `related_article` / the page-view basis says the article is about the whole mountain, and the height is the point's own (OpenStreetMap `ele` tag, else the curator's figure) - never the article's. Three points are not peak nodes: two lift stations and one viewpoint (`coordinate_source` says so).
- **Reach and status** are the curator's judgement from memory. `reach_basis` says whether the map agrees ("and the map agrees"), merely shows a path, or shows nothing. Two status links come from the research notes (Stromboli's ordinance, the Huangshan rotation).
- **Page views.** Exact figures were fetched for the %d new articles; entries without an English article of their own have none.
- **Checks.** The elevation-model check ran on every new and moved point; the point-repair step is switched off for these entries so that a deliberately chosen visitors' point is not moved to the true top.
""" % len([o for o in gp if (o["pageviews_basis"] or "").startswith("exact")]))
S.append("| added | country | reach | status | point | height m | note |\n|---|---|---|---|---|---|---|")
for o in sorted(named, key=lambda o: (o["country"] or "", o["name"])) + sorted(resc, key=lambda o: (o["country"] or "", o["name"])):
    S.append("| %s%s | %s | %s | %s | %s | %s | %s |" % (o["name"], "" if o["gap_check"].startswith("named") else " (rescued)", o["country"], o["reach"], o["status"], o["coordinate_source"], o["elevation_m"] if o["elevation_m"] is not None else "", (o["status_note"] or "").replace("|", "/")))
S.append("")
S.append("**Named but not added**\n")
S.append("- Not found in OpenStreetMap or Wikidata under any spelling tried: %s." % (", ".join(nf) or "none"))
S.append("- Already in the first list under another name: Gerlachovský štít; Sandakphu; Pat Sin Leng's high point (as Wong Leng); Vulcano; Mount Jumbo (it is Mount Yangbew, La Trinidad).")
S.append("")
S.append("""**Errors fixed**
1. The four Taiwan entries without a name now carry romanised names (Songbaikeng Shan, Juxing Shan, Tianshang Shan, Dabaliujiu Shan).
2. Mount Paektu: the Wikidata point was about 156 km off. The point is now the mapped node of Changgun (Janggun) Peak, 41.9934 N 128.0783 E.
3. Byeonsan: the 10 m height was the elevation model read at a Wikidata point on the coast. The point is now Gwaneumbong, the walkers' top (see its note). Snakehead Hill: 20 m is right (a low headland hill in Penghu that is on the Xiao Baiyue list); the note says so.
4. Baba Budangiri and Burkhan Khaldun now sit on mapped peak nodes found by name.
5. %d more doubtful Wikidata points were moved onto mapped peak nodes found by name (same Wikidata id on the node, or same name and a fitting height); `osm_match` begins with 'second pass'. 'Pichincha Volcano' is now stated to be Guagua Pichincha, with Rucu Pichincha as its own entry.
""" % max(0, len(pf) - 4))
S.append("""**Also changed in this pass (curator's initiative)**
- 150 more never-checked candidates were looked up on the map while the server answered; 44 of them now show a path, road or lift and entered under the first pass's ordinary rules (their `included_because` is the usual one, not the gap check).
- Two machine sanity rules were added: a peak on the list of Alpine 4,000 m peaks, or any top over 5,500 m, is `technical` unless a hand judgement or a mapped T1-T3 path says otherwise. This removed a few glacier peaks that a mapped climbers' line had let in as walks.
- Hand status added: Stok Kangri closed (curator's memory); Cerro Toco, Ritacuba Blanco, Mount Speke, Haba Snow Mountain and Harmukh given hand classes.
- Still open: ten gap entries keep a doubtful point check (Stromboli, Hoher Dachstein, Hatu peak, Sierra Negra, San Vicente, Idanre Hills, Mount Polis, Pedra Bonita, Mount Sapari, Mount Baco); Baba Budangiri sits on its mapped node but the model still shows higher ground beside it; which Huangshan peak is in its closed turn, the closed top of Mount Lao and several permit notes are from memory.
""")
open("README.md", "a").write("\n".join(S) + "\n")
print("README second-pass section written:", len(gp), "gap entries")
