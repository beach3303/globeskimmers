# Stamp audit — Philippines + China — 2026-12-16

Founder: "we so far have Philippines. can we protect the list of places we have. we also built china. can we protect that
list. please audit if we have the correct art with the correct place matching."

## What was checked

1. **Structure** (`scripts/stamp-art/manifest.py verify`): every list entry ↔ art index ↔ live attractions row (D1 export
   of the day) ↔ art file ↔ pin inside the country ↔ name ↔ no two files on one row ↔ no two slugs with identical bytes.
2. **Art ↔ place, by eye**: 89 labelled contact sheets (443 Philippine files, 570 China series files, 31 China places drawn
   in the world set), every cell read against its label: ribbon text, kind of landmark, logos/characters/faces,
   spelling, defects. Four reviewers in parallel, the 53 new Philippine files and the 31 world-set ones read by Claude.

## Result

**No stamp carries another place's art.** 1,044 drawn files, 0 wrong-place ribbons, 0 wrong-kind pictures, 0 duplicates.

### Fixed today (code / data, committed)
- **Summer Palace mix-up (China):** two Beijing rows were both named "Summer Palace"; the China index had merged them so
  the real Summer Palace (icon:Q4132, Yiheyuan) resolved to the *Old* Summer Palace art. Renamed icon:Q907894 to
  "Old Summer Palace (Yuanmingyuan)" (SQL below), rebuilt `stampArtChina.js` from today's snapshot, and the world list now
  names icon:Q4132 as the Summer Palace.
- **Fort Santiago** is its own stamp (PH 002), no longer listed as part of Intramuros in the world list.
- **China list** (`list-2026-11-14.json`): nine stale row ids corrected (Mount Wuyi pointed at Mount Yi in Shandong;
  Fenghuang Ancient Town at a Hangzhou temple; Pingyao, Yuanyang, Detian, Zhangye, Terracotta Army, Mount Kailash had
  none; Changbai Mountain pointed at Mount Paektu, North Korea).
- **Globe mock:** every drawn stamp is now its own dot (3,159 places; Fort Santiago, the Old Summer Palace, each Great
  Wall section, the Bund, the Suzhou gardens were folded or dropped before).

### For the founder to run — `scripts/stamp-art/d1-audit-fixes-2026-12-16.sql`
1. **Balangiga Bells (PH 358)** pinned at F.E. Warren AFB, Wyoming (where the bells were until 2018) → the church in
   Balangiga, Eastern Samar.
2. icon:Q907894 renamed "Old Summer Palace (Yuanmingyuan)".
3. **Terracotta Army exists twice** as a world-scope row (curated + wikidata:Q47672, 500 m apart); the Wikidata twin steps
   down to local. Delete that line to keep both.
4. **Changbai Mountain (CN 586)**: a Chinese-side row (Tianchi from Antu, Jilin); the list had only Mount Paektu, North Korea.

Plus `scripts/stamp-art/philippines/d1-ph-new-3.sql` (396, 397, 439) and the earlier `china/d1-vintage-new-8.sql`.

### Her call (nothing changed)
- Held IP items, confirmed by the reviewers and nothing else found: CN 017 Universal globe, CN 060 Disneyland castle,
  CN 429 Orange Isle (the Mao head), CN 602 Discoveryland, world Cloud Gate, Potala/Jokhang swap.
- Philippine logo softs (medium): 010 SM Mall of Asia wordmark, 020 "Smart Araneta Coliseum" lettering, 031 Star City sign,
  085 Clark arch device. 015 Cultural Center: a sliver of ornament outside the left border.
- Diacritics dropped in ribbons (correct otherwise): 120 Malacañang, 157 Engaño, 187 Peñafrancia, 222 Cabañas, 274 and 353
  Santo Niño, 288 Osmeña; apostrophes missing: 254 Ariel's Point, 410 People's Park, 412 Jack's Ridge.
- Cosmetic: CN 598 Zhang Zuolin Mansion town line clipped at the left; CN 456 Tenglong Cave twin-lobe frame; PH 364 Divine
  Mercy Shrine drawn as a pavilion, not the statue.
- **Secret Beach Siargao (PH 397):** the list and the ribbon say San Isidro; Google's "Secret Beach" is in Dapa (pinned
  there, VERIFY); Google also has a "Secret beach" in Burgos.

## The protected lists
`scripts/stamp-art/philippines/manifest.json` and `scripts/stamp-art/china/manifest.json` — number, slug, name, where,
row, art checksum, revision, drawn — frozen 2026-12-16. Numbers and slugs never change; a redraw keeps the slug and adds
a dated REDRAWN entry. `python3 scripts/stamp-art/manifest.py verify <series> [--live 12]` fails on any drift; rebuild
with `build` after every reviewed upload. Snapshots of the live rows: `db-ph-2026-12-16.json`, `db-cn-2026-12-16.json`.
