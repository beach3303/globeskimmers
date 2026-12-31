# Reach: where people really stand (2026-12-30)

The founder's rule: a place is stampable where travelers really are. This folder turns the study
(`docs/research/reports/How close travelers really get.md`) into numbers for our own stamp list.

Run from this folder, in order. `rows.json` is the stamp list, pulled read-only with
`python3 ../pin-audit/pull_rows.py ../count/rows.json` (the scripts read `../count/rows.json`; it is not kept in the repo).

1. `parse_views.py` — the measured pairs in the views notes (landmark, viewing spot, distance) → `pairs.json`
2. `coords.py`, `coords_osm.py`, `bounds.py` — both ends of every pair fetched again from OpenStreetMap and Wikipedia,
   and the size of each viewing spot → `coords.json` (236 of 245 distances agreed with the notes within 10%)
3. `match.py`, `analyse.py` — each landmark against our own row; each spot measured from OUR point
4. `stand.py` — the lawful standing points of mountains and volcanoes, looked up one a second → `stand.json`
5. `make_sql.py <scripts/stamp-art>` — writes `d1-view-reach-2026-12-30.sql`, `d1-stamp-spots-views-2026-12-30.sql`
   and `plan-2026-12-30.json` (every line with the spot it holds, and the four spots left out by judgment)

Rules used: a natural wonder's reach is its farthest classic viewpoint within about 20 km, plus 5% and 250 m, to the next
half kilometre; a viewpoint beyond that, and every classic viewpoint of a built landmark, is a named circle of its own.
Outside requests carry a generic client name only.

## Outlines (the same day)

`extent.py <wide.json> <out.jsonl> --drawn` fetched, one a second, the outline of each of the 2,092 drawn wide places and of
anything else carrying its name (the lake AND the town). The fetched shapes (4 MB) are not kept in the repo; Big Bear Lake's,
fetched separately because its row was made that day, is `big-bear-lake-shape.jsonl`.
`build_outlines.py <shapes.jsonl[,more.jsonl]> <out.sql> <record.json>` writes `d1-stamp-spots-outlines-2026-12-30.sql` and
`outlines-2026-12-30.json` (every shape taken, with how far our own point is from it). A shape is taken only when it carries
the place's own name AND our point sits in it or at its edge; a "town" wider than 30 km is a county and is left out.

## Places that reach too far (the same day, her "yes")

263 rows from the Wikivoyage seeding carry a blanket 6 km because their category says national park or nature reserve.
`size.py <rows.json> <out.jsonl>` looked each up on OpenStreetMap (the same-named feature nearest our point, its kind, how far
it runs; kept as `too-wide-sizes-2026-12-30.jsonl`), `decide.py` applies the rule, and `make_too_wide.py <out.sql> <record.json>`
writes `d1-reach-too-wide-2026-12-30.sql` after reading each row's live value. A place comes back only on evidence: the map
draws the thing itself at our point and it is small, or the map and its name both say it is a single spot; 27 are set by hand
from their name. This file only tightens, so it is separate and hers to run or not.

## A mountain's own top (the same evening)

The summit list built for the medals (`../medals/summits-2026-12-30.json`, 3,062 tops with checked points) showed that many
mountains we stamp cannot be stamped from their own top: the hand-made rows are pinned in the gateway town (Ben Nevis in
Fort William, Mount Elbert in Leadville), and a park named after a mountain is pinned at its office.
`summit_spots.mjs <rows.json> <summits.json> <out.sql> <record.json>` pairs each stampable row with its summit (the same
Wikidata item; the same name, when the row says it is a mountain; the park named after it), asks the worker's own rule
whether someone standing on the top would be given the stamp — of the list as it is, and as it stands once the other reach
files have run — and writes `d1-stamp-spots-summits-2026-12-30.sql`: one spot, "the summit", 500 m round each refused top
(157 tops of 157 places). The record, `summits-2026-12-30.json`, holds every pair with its decision. Left out: tops marked
sacred or banned (the founder's call: Mount Athos, Jabal Thawr and Kata Tjuta among them) and tops whose point is still
doubtful. A top that is closed now is kept, at her word. It only ever adds ground, and its row numbers (201 and up; 100 for
a place the viewpoints file also holds) are ones neither other spots file clears, so the three can be run in any order.
Every pairing was read by eye; two false ones (a fort named Hakodate; a national monument 19 km from the peak of its
name) became rules in the script.

