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
