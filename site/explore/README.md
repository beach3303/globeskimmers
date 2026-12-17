# /explore — the globe

The interactive globe (founder, 2026-12-13: "the most impressive interactive map"), served as a static page of the website
and framed inside the app's admin-only Explore page (src/pages/Explore.jsx) since 2026-12-16.

- `index.html` — the whole page (d3 + topojson from CDNs; everything else inline). `?app=1` = in-app mode.
- `data/places.json` — every place on the globe, built by `python3 scripts/explore/build-places.py` from the stamp lists and
  manifests. **Rebuild it after every reviewed art upload**; `python3 scripts/stamp-art/manifest.py verify <series>` fails
  when a drawn stamp is missing from it.
- `data/feat.json` — the hand-written and drafted place cards (lure, why, story, do, time, from, stays, prices…).
- `data/world.json`, `world110.json`, `admin1.json`, `labels.json`, `cc.json`, `airports.json`, `capitals.json`,
  `cities.json` — Natural Earth / world-atlas derived, built once (2026-12-13/14); static.
- Stamp pictures: the 360 px WebP thumbs on R2 (`stamp-art/thumb/<slug>.webp`, made by `scripts/stamp-art/thumbs.mjs`);
  place photos: Wikimedia Commons by the Wikidata image name in the data.

Ships with the site Action on every push to main touching site/**.
