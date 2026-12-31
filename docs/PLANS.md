# Plans — the founder's agreed list

The one place that lists what Maiza and Claude have agreed to build, in order, plus the
decisions still open. **Read this first every session.** Update it the same day a plan
changes; keep dates absolute. Item-level to-dos live in the pinned Launch Ledger
(https://claude.ai/code/artifact/c1a784c9-8694-46df-b0e0-f4bffeb00843); IDs like G11 or N7
point there.

Last updated: 2026-12-28 (daily check: Apple secret finding + bios folder; earlier 12-27: the daily open list added; seven countries + 80 US redraws shipped, OTA 1.0.2612280052; YouTube channel plan recorded + the Grok brief written; earlier: 2026-12-18 partnership money plan delivered; 34 country lists; earlier: 2026-12-16 PH 136–186 vintage + 3 new LIVE on R2; stamp audit + protected lists; the Founding stamp built; 12-13 course change played back; YC W27 declined 12-11; earlier: 2026-10-30 night (stores: 1.0.6 (17) + 1.0.10 (13) in review; luggage retired; onboarding country+keyboard fixes; follow pills undo; City Boards shelf upload-first; Virtual Passport tab → page)

## Open now — the daily list (founder 2026-12-27: "remind me of what's still open on a daily basis and ask if completed")

**The rule.** Once a day, Claude shows this list and asks the founder which of her items are completed: at the first reply of
each day, and by a scheduled nudge in the working session (a session cron, re-armed weekly; it only fires while that session is
open). Before asking, Claude checks whatever the repo, the database or Downloads can confirm, so she is never asked about something
that can be seen. A completed item is struck here the same day with its date; a new open item is added the day it opens. Keep it
short: the long tail lives further down this file and in the Launch Ledger. The held stamps stay in the "Still held" line.

**Daily check log.** 2026-12-28 09:30 — nothing new in Downloads or on the Desktop since 12-26 (no redraw zip, no country
zips); nothing closed overnight; three notes-only commits wait for a "push" (no app change in them); the events log shows
one new account in December (first seen 12-10), four between 11-15 and 11-30. Same day: duplicates listed and asked (11c),
India + Japan pins fixed (item 0), Istanbul's Grand Bazaar drawing restored, the memory index trimmed so standing orders load.
2026-12-29 08:30 — no new zips (the newest is the 12-26 US redraw set, already uploaded); she said "Push." at 7:56: main
`967b426f`, the worker and the website deployed and checked (item 11g); the OTA for it is hers to call; the home-city choice
(11h) was drawn as a mock-up at her request; she started a six-month HeyCatch trial (item 4b). Later the same morning:
"Run the ota" (1.0.2612291618 live) and "i choose A." for the home city.
**The count, 2026-12-29** (she asked to "brag about how many art stamps … travelers can collect", for HeyCatch): the app's own
matcher run over every stampable row in D1 (36,117 read, 35,277 offered nearby) against the drawings on file (8,197):
**8,148 drawn stamps can be collected today, in 156 countries and 12 territories.** United States 2,761 · China 606 · France
571 · Mexico 514 · India 497 · Japan 460 · Philippines 442 · Thailand 434 · South Korea 373 · Vietnam 369 · Italy 316 · UAE
126. Copy says "more than 8,100 … in more than 150 countries" so it stays true as holds and uploads move it. 49 drawings
sit on no offered row: three Philippine ones retired as duplicates by mistake (`scripts/stamp-art/d1-cebu-three-2026-12-29.sql`,
hers to run; then the Philippines' 444 is fully true), ten first-thousand (London Eye and Singapore Flyer `banned:ride`,
Darjeeling Himalayan Railway `banned:work`, Fatehpur Sikri, Coober Pedy and Umm Qais `wrong-match:city`, Montevideo Rambla and
Maldives Overwater Villas with no row, Wulingyuan and Mount Pinatubo replaced by her own series), five China, thirty-one in
the country series — Claude's to go through.
Same day, for the same HeyCatch list ("brag about … New York City, the Eiffel Tower, Statue of Liberty … Golden Gate Bridge,
Hong Kong, Japan"): every place named in the two feature lines given to her was checked collectible with a drawing (New York
City 60 drawn stamps, Paris 88, Japan 460, South Korea 373, Thailand 434, Vietnam 369). **Gap worth her call:** the places
Filipino travelers go most are the thinnest — Hong Kong has 2 drawn stamps (Big Buddha; Victoria Harbour & Star Ferry),
Singapore 4, Taiwan 6 — while their lists sit ready and undrawn: Hong Kong 156 places, Singapore 137, Taiwan 350, Malaysia
343, Macau 67. Claude's suggestion: draw Hong Kong and Singapore next. No theme park is named in any copy.

2026-12-30 09:30 — no new zips; five local commits wait for a push (notes and the Cebu file, nothing for phones); the Cebu
file is not run (0 of 5 in D1); the events log shows no stamp by anyone since the 12-29 deploy, so the new city stamp has
not been tried on a real phone yet. Closed 12-29: the push, the OTA, the home-city choice (A). HeyCatch: the product and
audience screens are answered.

2026-12-30 afternoon — the worker deploy that GitHub held for three hours landed (run 52833762207) and the live checks
pass: Lake Como from Lenno, the Amazon from Manaus, Big Bear Lake from its dam, Mount Fuji from Chureito Pagoda, Mayon from
Cagsawa; downtown Los Angeles is offered nothing from afar. One gap found live and fixed in today's commits: Big Bear Lake
was not offered from its own village (2.2 km). The study is delivered (Desktop folder, file 8). Built and committed, NOT
pushed: stampable spots (outline, town, viewpoints), the floor for all places, a viewed landmark first, baby stamps on
Things to Do and the place search, `npm run reach-check`. Two database files are ready for her word (0e).

**LOCKED 2026-12-30 (her word: "locked, nobody's able to change it even myself"):** the app reads the location and date of
every kind of photo and clip (JPEG, HEIC, PNG, WebP, TIFF/DNG, MP4/MOV). `npm run photo-check` proves it on real files and
runs before every build, so nothing that breaks it can be built or sent to phones. The rule is written into CLAUDE.md;
only her words "unlock the photo location rule" change it.

**Hers — to do**
0a. **Run the Cebu file (given 2026-12-29) — REMIND HER ON 2027-01-02, MORNING AND AFTERNOON** (her word 12-30: "remind me …
   cebu … on January 2 am and pm since i work until january 1"; she works through Jan 1, so do not press it before then).
   Session reminders set for Jan 2 at 9:07 am (73b30634) and 5:07 pm (a805d98a); they fire only while that session is
   open, so a new session on Jan 2 leads with this. She may say "run the Cebu file" for Claude to run and check it.
   The file: `npx wrangler d1 execute globeskimmers-attractions --remote --yes
   --file=scripts/stamp-art/d1-cebu-three-2026-12-29.sql` — five rows; brings back Cebu Ocean Park, Cebu Taoist Temple and
   the Heritage of Cebu Monument. No push or OTA needed after it.
0b. **Try "Stamp where I am" on her phone** (open, close fully, open again to get OTA 1.0.2612291618) and send a screenshot
   of the first stamp: the first real stamp carrying its new ink.
0c. **HeyCatch:** carry on with its setup; send each next screen.
0d. **Big Bear Lake and iPhone photos (found and fixed 2026-12-30, waiting for her):** (1) "push" then "run the OTA" — the
   app now reads the location and date of iPhone HEIC photos, and a big place's reach counts around the phone and around a
   photo — **pushed 12-30 12:28 (main 5911a9aa); the worker deploy landed that afternoon after three hours in GitHub's queue, live checks pass**; **OTA 1.0.2612302110 on production 12-30 13:10**;
   (2) ~~run the Big Bear Lake file~~ — **RUN 12-30 by Claude at her word (she was away from the Mac), verified 2 of 2**;
   (3) @carolina picks her Big Bear photo again after the OTA.
   If her photo still reads "no location", plan B is a grant: the events log has her phone at the lake on 2026-12-26 11:15.
0e. **Today's leniency work (2026-12-30), seven things in her words, any order. TWO DONE the same evening:**
   (1) ~~"run the view reach file"~~ — **RUN 2026-12-30 19:03 at her word**, `verify_sql.py` 34 of 34 applied: 33 places
   reach as far as people really stand (Taal 14 → 18 km, Mayon 16 → 20.5 km, Uluru, Table Mountain, Kanlaon, Bulusan,
   Sakurajima, Aconcagua, Vesuvius, Giza…) and 3 pins are put right (Kīlauea, Pikes Peak, the Colosseum). Checked live:
   People's Park in the Sky and Picnic Grove offer Taal Volcano, Legazpi Boulevard Mayon, the V&A Waterfront Table
   Mountain, the Kīlauea Visitor Center Kīlauea, the top of Pikes Peak Pikes Peak, Giza's panorama point the Pyramids.
   (2) **"push"** — sends today's commits to main: the server learns the stampable spots, the 400 m floor for every place,
   the new order of a photo's choices, **and the crowded-city fix (`b1e7b55f`, see 11t: the most useful of them)**;
   (3) **"run the OTA"** — phones get the baby stamps, the prompt that says "At the Trocadéro", the photo check lock's
   clip reader.
   (4) **"run the viewpoints file"** — Claude runs `…--file=scripts/stamp-art/d1-stamp-spots-views-2026-12-30.sql` and
   checks it with `pin-audit/verify_spots.py`: creates the spots table and adds 71 classic viewpoints for 46 landmarks.
   It takes effect once (2) is live; harmless before.
   (5) **"run the outlines file"** — Claude runs `…--file=scripts/stamp-art/d1-stamp-spots-outlines-2026-12-30.sql` and
   checks it with `pin-audit/verify_spots.py`: 781 places get their real outline with the band (Big Bear Lake all the way
   round, Lake Como, Lake Tahoe, Yosemite…) and 43 the town of their name (the city of Big Bear Lake). Also needs (2).
   (6) ~~"run the too-wide file"~~ — **RUN 2026-12-30 19:01 at her word**, `verify_sql.py` 79 of 79 applied: 79 small
   places come back from a park's reach to their own size. Checked live: Mines View Park, Lahore Zoo, Fort McHenry and
   Auckland Zoo are offered at their own gates; Burnham Park, Jersey City and Chureito Pagoda no longer get them.
   **Four of the 79 are NOT offered at their own spot until the push** (Washington Square Park, the National Gardens in
   Athens, Artis Zoo in Amsterdam, Mount Sutro in San Francisco): see 11t. They can still be stamped by search or photo.
   (7) **"run the summits file"** (new, 2026-12-30 evening) — Claude runs `…--file=scripts/stamp-art/d1-stamp-spots-summits-2026-12-30.sql`
   and checks it with `pin-audit/verify_spots.py`: 157 mountains we already stamp become stampable from their own top (Ben
   Nevis, Mount Elbert, Mount Mitchell, Mount Isarog, Mount Iraya, Titlis; see 11s). Only adds ground. Also needs (2).
   The list of every line, in plain words: Desktop folder, file 10 (now "the five new files").
0. ~~The pins file, the push, the OTA~~ — **ALL DONE 2026-12-28:** she ran `scripts/stamp-art/d1-pins-2026-12-28.sql` (verified
   105 of 105), said "push" (main `3bfaf841`, website Action only, live globe identical to the pushed file) and "run the OTA"
   (**1.0.2612282053 on production, iOS + Android**). Phones now have the corrected pins' drawings, the 28 re-tied drawings and
   the Grand Bazaar fix. Nothing pending for this item.
1. Redraw the 98 international stamps (Vietnam 26, France 21, South Korea 21, Mexico 14, UAE 6, Thailand 5, Italy 5); prompts in
   `Claude outputs/intl-redraws/intl-redraw-prompts-2026-12-26.md`. Download the zip, tell Claude, Claude uploads.
2. Download the zips for Norway, Sweden, Finland, Denmark, Cuba, Tanzania, Costa Rica, Kenya and Italy 319–422 (drawn, not on
   this Mac). Tell Claude, Claude uploads.
3. Grok, episode 1 (Philippines): paste the brief into the Grok chat (option A there) and get the script back. Everything is in
   the Desktop folder **Globeskimmers for Grok** (file 1 is the paste; 2 and 3 are optional attachments). From 2026-12-27 the
   brief lists the famous stamped places for all ten episodes and tells Grok to choose lineups and write on its own — she no
   longer relays lineup checks.
4. Create the YouTube channel and the TikTok account with one handle (@globeskimmers, else @GlobeSkimmersHQ); give the names to
   Grok and Claude.
4b. **HeyCatch AI — six-month trial started 2026-12-29** ("let's give it a try while we do our own thing lets let them run
   their thing"). By one directory listing it is an "AI marketing co-founder" for solo founders, organic growth only, no paid
   ads (not confirmed on its own site). Product link given to it: **globeskimmers.io**. Any link it posts for people to tap:
   **globeskimmers.io/get?src=heycatch**, so its installs show under "heycatch" in App Store Connect campaigns and Play
   Console. No passwords to it, ever; accounts connect only through each platform's own sign-in screen. Brand rules it must
   keep: "Collect your world.", Globeskimmers, notifications not alerts, the words in docs/BRAND_CORE.md.
4c. ~~"run the OTA" for the 12-28 build~~ — **DONE 2026-12-29:** she said "Run the ota"; **1.0.2612291618 on production, iOS +
   Android.** Phones now have the city card in "Stamp where I am", each stamp's own ink and the signature on every stamp.
5. Sign in with Apple: regenerate the client secret (was due ~2026-12-09, six-month limit) — status unknown, ask.
   **Checked 2026-12-28:** the generator (`scripts/generate-apple-client-secret.mjs`) dates from 2026-06-12 and signs for
   180 days, so the secret lapsed about 2026-12-09 unless she made a new one. Apple sign-in runs through the web flow on
   every platform, iPhone included (`src/lib/nativeAuth.js`), so a lapsed secret fails EVERY "Continue with Apple", and a
   failure is shown on screen only (nothing is logged). Not visible from here; the read-only query that tells (Supabase SQL
   editor): `select count(*) as apple_accounts, max(last_sign_in_at) as latest_apple_sign_in from auth.identities where
   provider = 'apple';` — a date after Dec 10 means it works. Asked 12-28.
5b. Re-paste the bios and upload the new banners (the sign-off changed 12-27): everything is in the Desktop folder
   **Globeskimmers new bios and banners** (file 1 = five bios with where each goes: X, Instagram, Facebook Page, LinkedIn
   Page, App Store promotional text; files 2–4 = X header, LinkedIn page banner, LinkedIn personal cover). Added 12-28.
6. Optional: redraw Intramuros in the vintage style (episode 1's only odd stamp after the swap); the three US touch-ups
   (`Claude outputs/us-redraws/us-touchups-2026-12-26.md`).

**Hers — to decide**
7. ~~Half Dome~~ — **DECIDED 2026-12-27: A** ("let's do A"): only first-thousand No. 174 stays, on the Yosemite National Park
   row; the US drawing is held and out of the index; the US row and the older Half Dome row are retired by
   `scripts/stamp-art/united-states/d1-half-dome-2026-12-27.sql` — **run by her and verified in D1 2026-12-27; pushed 9aafa372;
   OTA 1.0.2612280122 live. DONE.**
8. ~~The video closing line~~ — **DECIDED 2026-12-27: "let's use Collect your world."** Every video and Short ends
   "There's a stamp for that. Make memories. Collect your world."; descriptions and pinned comments end "Collect your world."
   Then, same evening: **yes to the website and bios too** — "Collect your world." is the signature everywhere (site, the
   Philippines page, the worker's seat page, store copy, the brand core, the per-channel sheet; she re-pastes the bios).
9. ~~The spelling in videos~~ — **DECIDED 2026-12-27: Globeskimmers** ("number 9 we use Globeskimmers").
10. ~~"There's a stamp for that" in App Store screenshots~~ — **DECIDED 2026-12-27: yes** ("sure yes"), told that it echoes
    Apple's registered "There's an app for that". Goes into the screenshots with the next store build.

10b. ~~No stamp from INSIDE a volcano's closed danger zone?~~ — **DECIDED 2026-12-30: NO HOLE.** Her words: "no, if theyre
    already there then, let's give it to them." A stamp is given wherever its reach holds the phone, closed zone or not;
    the Mayon Skyline stamp stays as it is. (Claude and the study had recommended refusing it; overruled. Do not raise it
    again.) Nothing to build.
10c. ~~A Taal Lake stamp of its own?~~ — **DECIDED 2026-12-30:** "taal volcano can be taal lake's." No separate drawing: the
    Taal Volcano stamp is the lake's stamp. With the view reach file (0e) it is earned from the whole lake and the
    Tagaytay ridge.
10e. **Places that reach too far (her word 2026-12-30: "yes" to "shall I prepare a file to bring them back to their own
    size?").** 263 rows from the Wikivoyage seeding carry a blanket 6 km (their category says national park or nature
    reserve); the small ones among them (zoos in Amsterdam, Lahore, Auckland, Blackpool; Washington Square Park; Fort
    McHenry) are offered from across the city. **BUILT the same evening** (`scripts/stamp-art/d1-reach-too-wide-2026-12-30.sql`,
    hers to run: item 0e): all 263 were sized on OpenStreetMap; 50 come back on the map's evidence, 27 by their name (a
    zoo, a museum, a single tree) and 186 keep their 6 km (102 really are wide; 84 could not be sized). Two more of the
    same kind are in the file: the Mt Fuji Subaru 5th Station carried Mount Fuji's own 20 km and was offered at Chureito
    Pagoda (now 1 km; Mount Fuji keeps its 20 km), and Farm Tomita carried 8 km. Seen and LEFT for her eye, not changed:
    13 single spots that carry a wide reach on purpose or not (Ha Long Bay Cruise Port, Paul Kruger Gate, Wadi Rum
    Visitor Centre and Xingping Li River Viewpoint at 20 km; Sohoton Natural Bridge at 30 km; Kelingking Beach Viewpoint
    at 10 km) — each stands for a wide place.
10d. **Four viewing spots left out by Claude's judgment** (2026-12-30): Myeong-dong station for N Seoul Tower, Senso-ji for
    Tokyo Skytree, the Rond-Point des Champs-Élysées for the Arc de Triomphe, the top of Sugarloaf for Christ the Redeemer.
    Seen from there, but not places people go for that landmark. Hers to overrule.
11. Four Disney/Universal drawings are LIVE and not on the held list: Disney California Adventure, Universal Studios Florida,
    Disney Springs, Universal Studios Lot (no castle, globe or characters drawn). Hold them like the other seven? (found
    2026-12-27 while building the episode lists; left out of everything given to Grok.)

11k. **THE WORLDWIDE LENIENCY AUDIT (her word 2026-12-30: "audit globally and check if we have given sufficient leniency …
    the entire lake or the entire mountain … at the foot of the mountain … at the temple outside the temple"). IN PROGRESS.**
    Measured 12-30: of 35,277 stampable places 17,987 reached 250 m or less and 10,827 reached 251–600 m; 2,866 are named
    like a wide place (Mount Whitney, Makoshika State Park, Vân Long Nature Reserve) yet reached 600 m or less.
    Done: the floor is 400 m (commit 599b497c, not pushed). Running: the real size of the 2,092 DRAWN wide places from
    OpenStreetMap (scratchpad `count/extent.py` → `extent-drawn.jsonl`, about two hours at one a second), then
    `count/reach_sql.py` writes the reach file (only ever wider; a place with a real outline takes its own size plus a tenth
    and 500 m; a point on the map takes its kind's least: mountain 5 km, lake/park/island/valley 3 km, falls/beach 1.5 km;
    capped by kind). Next: read the widest and a sample by hand, give her the file; then the 4,079 wide places with no
    drawing; then the famous mountains by hand (Fuji, Kilimanjaro, Matterhorn…). Big Bear Lake is to go to 9 km (the whole
    lake, the city along the shore, both ski hills).
11l. **THE OUTLINE RULE (her word 2026-12-30, same evening): a place is "stampable on the outside radius of it that surrounds
    the entire place geographically … if it's a circle then 400 m outside the entire circle … if it's a weird shape it should
    cover on the outside of the entire place".** So the test becomes: the phone is inside the place's real outline, or within
    400 m of its edge, anywhere around it — not a circle from one point. Sketch sent (Desktop folder, file 6: Big Bear Lake's
    own outline with the band). The measuring job now fetches each drawn wide place's outline from OpenStreetMap
    (`count/extent.py` → `outline-drawn.jsonl`, rings as [lat, lng]). To build: an outline table in D1, the worker's
    distance-to-outline test in the stamp handler, the covering list and /photo-place, and the app trusting the server's
    "covers". Until it ships, the circle file (11k) keeps anyone around a place from being refused.
    **2026-12-30, same day — THE ENGINE IS BUILT (commit 0d1dc2e9, not pushed):** a D1 table `stamp_spots` holds, per place,
    its outline (ring + band), the town of its name, and named viewpoints (circles); the stamp handler, the nearby list,
    a photo's choices and the photo proof all read it; the prompt trusts the server's `covers` and says where you stand.
    Tests: `npm run reach-check` (75 checks; an odd-shaped lake where a circle would be wrong). The outlines for all 2,092
    drawn wide places are fetched (scratch `count/outline2-drawn.jsonl`: 725 with a same-named outline, 62 with two — a
    lake and its town). **THE OUTLINES FILE IS BUILT (99e86495; hers to run, item 0e):** 1,468 rings for 816 places —
    781 outlines (358 parks, 139 beaches, 132 lakes, 130 islands…) and 43 towns of the same name; a shape is taken only
    when it carries the place's name AND our point sits in it or at its edge; the band is 600 m (her 400 m plus the
    outline's own coarseness, up to 170 m). 1,276 drawn wide places had no outline of their name on the map, or one not
    at our point (73, worth a pin look), and keep their circle. NEXT: the 4,079 undrawn wide places; outlines for the
    famous compounds (Giza, the Alhambra, Angkor) that the study showed are wider than their circle.
11m. **SUMMIT STAMPS (her idea 2026-12-30): "reward them … top of Mount Everest … when they reach the top of each mountain
    globally … like a trophy or a medal".** A second stamp, a medal, earned only on top: the phone within about 150 m of the
    summit point (wider for a flat top, set per mountain) AND, when the phone gives a height, within about 100 m of the
    summit's height; a summit photo carrying its location and height can prove it later. The mountain's own stamp is still
    earned around it. Needs: each mountain's summit point and height (Wikidata/OpenStreetMap; 729 stampable mountains, 290
    drawn), the height read from the phone and from photos, the medal design (sketch sent, file 7: Everest, Fuji, Pulag).
    Waiting for her go-ahead and her word on the look.
11n. **"TOP OF THE ROCK" MEDALS (her word 2026-12-30): a medal or trophy "for all of the most popular rock climbing places in
    the world … even if they are thousands", signed "I was here!".** A research agent is building the list (famous rocks
    travelers go up, and the well-known climbing areas; Philippines included): `scratchpad/rocks/rocks.json`, each with the
    top's point and height, how the top is reached, and whether climbing is allowed or the site is sacred (those are
    flagged and left out: Uluru, Shiprock…). Same engine as the summit medals (11m). To tell her: "Top of the Rock" is also
    the name of Rockefeller Center's observation deck in New York.
    **THE LIST IS IN (2026-12-30, 49601d5d): `scripts/stamp-art/medals/rocks-2026-12-30.json`, 1,364 rocks and climbing
    places in 89 countries** (crag 515, a rock you walk or scramble up 284, climbing area 280, via ferrata 115, peak with
    a rock route 84, big wall 45, boulder area 41; the Philippines 21, all five she named among them). 121 are marked
    banned or sacred and kept for her call; 675 are hand-picked by the researcher from its own knowledge, 689 automatic
    with unchecked default flags; 557 have the height of the top. Before a medal relies on it, each top's point and
    height must be checked. Told to her the same day.
    **A town with the place's name counts too (same message):** "some of the cities might be called Big Bear Lake also … people
    should stamp if they were inside the city". The outline fetch keeps every outlined result of the same name (the lake AND
    the town); the stampable area is their union, each with the 400 m band. She confirmed the 400 m band and loves the medals.
11o. **THE STUDY (her word 2026-12-30): "Study human behavior how close they can get to mountains and patagonia and ruins and
    popular views globally. Even on volcanos."** Five researchers at once (mountains, Patagonia, ruins, famous views,
    volcanoes; notes in `docs/research/research_notes/How close travelers really get/`), then one report in
    `docs/research/reports/How close travelers really get.md`. It sets the numbers for the leniency rule: how far the foot,
    the base town, the classic viewpoint and the legal volcano viewpoint really are, so a place is stampable where people
    actually stand, and nobody is asked into a danger zone. When the notes are in: start the report writer, send her the
    report, then turn its numbers into the rule (11k, 11l) and the medals (11m, 11n).
    **DELIVERED 2026-12-30** (report sent to her phone; Desktop folder file 8; committed a3840baf). Its headline: people
    stand on the plaza about 290 m out, photograph a building from about 890 m, stop 1 to 7 km from a mountain's top and
    view it from 3 to 20 km; 0.1 to 5 in 100 reach a big summit; a closed volcano is seen lawfully from 10 to 18 km. Its
    four choices for her: the town at the foot (she has said yes), a far skyline view (it says no; none is in the files),
    a hole at closed volcanoes (10b), an airport-only stop for a region (open). Our own check of its famous-views
    distances against the map sources: 236 of 245 within 10%.
11p. **THE VIEW COUNTS (her word 2026-12-30, after the notes on famous views): "i agree i also want to be lenient enough for
    fuji and mayon and all other viewpoints out there … id like to honor leniency on situations like these" and "I want to be
    lenient enough for taal lake. View points are far but you could see the lake at a distance and that itself earns stamp
    because people took a journey to get there".** DECIDED: (1) the 400 m band around a place's outline stays (11l);
    (2) a famous landmark's classic viewpoints become extra stampable spots, by name, each with its own small circle
    (the study: a 400 m circle holds the classic photo spot of only 35% of built landmarks, 1 km 76%, 2 km 96%);
    (3) a natural wonder is stampable from where people really see it: its reach is set from its measured classic viewpoints
    (typically about 9 km away, 91% within 20 km); a viewpoint farther than about 20 km gets its own circle, not a wider ring.
    Measured 12-30 from our own rows: Mount Fuji reaches 20 km already (Chureito Pagoda 17.0 km and Lake Kawaguchi 17.7 km
    are inside). Mayon reaches 16 km (Cagsawa 10.2 km inside; Legazpi Boulevard about 16 km and Kawa-Kawa Hill 19.7 km are
    not): 20 km holds all seventeen official viewing sites. Taal Volcano reaches 14 km (Tagaytay Ridge 11.2 km and Sky Ranch
    11.5 km inside; Picnic Grove 14.0 km on the edge; People's Park in the Sky 16.4 km REFUSED): 18 km holds the whole ridge.
    There is no Taal Lake stamp of its own: the Taal Volcano drawing is the stamp for the lake and its island (to ask her:
    draw a Taal Lake stamp too?). Building: a view-distance file for the measured wonders (hers to run or to name), then the
    viewpoint spots with the outline engine (11l). My suggestion, awaiting her word: no stamp from INSIDE a volcano's closed
    danger zone (Mayon's 6 km, Taal's island): the stamp is earned from the lawful viewpoints, never by going where it is
    forbidden.
    **BUILT 2026-12-30, the same evening** (files committed f3e7a57b, hers to run: item 0e). Measured against our own list:
    61 of 81 classic photo spots of famous buildings and 18 of 46 of natural wonders were out of reach. Also found and
    fixed in code: 2,597 famous places carried a reach of their own under the 400 m floor (the Leaning Tower 200 m, Burj
    Khalifa 150 m) — the floor now holds for all (2482517b); a photo's three choices lead with the landmark whose
    viewpoint it was taken from, then the most famous (5bc29966). Found, NOT yet fixed (Claude to prepare a file for her
    word, since it tightens): about 16 small places carry a park's 6 km reach by a mislabel (zoos in Amsterdam, Lahore,
    Auckland, Blackpool; Washington Square Park), so they are offered from across the city.
11r. **MOUNTAIN TOPS (her word 2026-12-30, after the rock list): "and mountain tops, please, world's popular ones..
    realistically being hiked by people".** The list for the summit medals (11m): a research agent is building 1,500 to
    2,500 popular summits that ordinary hikers reach (scratch `summits/summits.json`: summit point and height, how the top
    is reached — walk-up, trek, scramble, ride, technical — and whether the top is open, capped, closed, banned or sacred),
    the Philippines and East Asia covered first. Popularity must be evidenced (Wikipedia pageviews, Wikidata, OpenStreetMap
    hiking routes, the national lists). The rock list (11n) is still running too.
    **THE LIST IS IN (2026-12-30 evening, 62f026c5 then 55036541): `scripts/stamp-art/medals/summits-2026-12-30.json`, 3,062
    summits in 167 countries** (walk-up 2,167, ride 410, scramble 215, technical 147, trek 123; open 2,746, permit or cap
    177, closed now 54, seasonal 47, sacred or banned 38; the Philippines 136, Japan 273, Taiwan 133, South Korea 111).
    Built in two passes: the first (2,934) was tested against about 490 well-known tops and one in ten was missing (China's
    tourist mountains, lift-served tops), so a second pass filled the named gaps; of 481 well-known tops all but one are
    now on it. How far to trust it is in `scripts/stamp-art/medals/README.md`: more than a third of the "how reached"
    classes are the researcher's judgement, `open` is an assumption, 150 points are still doubtful, 240 candidates were
    never looked up on the map. Five Philippine names were not found in open data (Kupapey, Sawi, Bungkol Baka, Costa,
    Nagchayan). Her readable copy: Desktop folder, file 11. **Her call, not yet asked for an answer:** the 92 tops that are
    closed, sacred or banned (file 11 lists them); Claude's suggestion is no medal for the 38 sacred or banned ones and,
    by her own rule for closed zones, a medal for someone already on a closed top.
11s. **A MOUNTAIN'S OWN TOP EARNS ITS STAMP (found 2026-12-30 with the summit list).** 157 mountains we already stamp could
    not be stamped from their own top: the hand-made rows are pinned in the gateway town (Ben Nevis in Fort William, 5.9 km
    from the top; Mount Elbert in Leadville, 19.8 km; Mount Mitchell, 11 km) and a park named after a mountain at its
    office. BUILT (39f85de5, not run): `scripts/stamp-art/d1-stamp-spots-summits-2026-12-30.sql` adds one spot, "the
    summit", 500 m round each top; only adds ground; any order with the other spots files; tested on the real list with the
    worker's own code (19 checks). Left out for her word: 8 sacred or banned tops (Mount Athos and Jabal Thawr have lawful
    pilgrims) and 14 doubtful points. Closed tops are kept, at her word. Waits for "run the summits file" (0e, 7).
    By-products noted in the medals README, nothing changed: eight of our rows carry a famous namesake's Wikidata id (our
    "Arthur's Seat" is the viewpoint near Mahabaleshwar, rated `world` on Edinburgh's fame), and Seongsan Ilchulbong
    (Jeju's Sunrise Peak) has no row of its own.
11t. **THE PLACE YOU STAND IN IS ALWAYS OFFERED (found 2026-12-30 evening, after the too-wide file ran).** "Stamp where I
    am" asked the server for the 12 most read-about stampable places within 2 km and kept the ones whose circle holds the
    phone; in a crowded city those twelve are a kilometre off, so the member was offered nothing under their feet. The 6 km
    blanket had hidden it for four of the 79 too-wide places; at the Washington Square arch the live app offers nothing.
    **One stampable place in five (7,185 of 35,272) sits in such a crowd**; a box in the middle of Rome holds 308.
    FIXED in the server (`b1e7b55f`, not pushed): for the passport's request every stampable place within 2.1 km is
    measured and the nearest 40 whose own circle holds the phone ride along; the photo look-up no longer stops at 200
    places in no order. Tested (`npm run reach-check`, 91 checks; 9 of the new 16 fail on the old code) and run on the
    real rows round six crowded spots (the arch: nothing → Washington Square Park, the Arch, Blue Note; the Roman Forum:
    3 → 42 places). Server only: live with her "push", no OTA needed. Same family, FIXED the same evening (`b8ca13d1`, not
    pushed): 82 places are wide only by their kind (a national park with no reach of its own: Thingvellir, Krka, Manuel
    Antonio, Cradle Mountain) and were not found from farther than 2 km, because the list of big places read the reach
    column alone; it now uses the rule a stamp is given by (97 checks in `npm run reach-check`).
11q. **BABY STAMPS WHEREVER A PLACE ALLOWS A STAMP (her word 2026-12-30: "Are we able to do the baby stamps for places that
    allow stamps?").** BUILT (af9b9330, not pushed): Things to Do cards show the place's own stamp small beside its name
    (its drawing, or its lettered stamp when the drawing is held), and the place search in "Stamp a place" shows the
    drawing at the end of a result's row, as a photo's choices do. Real screens sent (Desktop folder, file 9). Next places
    for it if she wants: the "you are here" prompt list and the City Boards.
11j. **A photo with no location in it: stamp anyway?** (her question 2026-12-30: "what if people want to manually stamp and
    you couldn't read the location are we gonna allow them to stamp where they said they took the photo?") Today: the app
    looks for the place in the picture; if it cannot tell, no stamp. Claude's pick: let it stamp WITHOUT the green check and
    file it for her to look at, exactly as "I'm here, but the app is saying I'm not" already does for GPS; the other choice
    is to keep refusing. Not built; her call.
11i. **Draw Hong Kong and Singapore next?** (Claude's suggestion 2026-12-29.) Filipino travelers' favourite trips are the
    thinnest: Hong Kong 2 drawn stamps, Singapore 4, Taiwan 6; their lists are ready (156, 137, 350 places; Malaysia 343,
    Macau 67).
11c. **First-thousand doubles (asked 2026-12-28).** A newer country drawing doubles a first-thousand stamp at the same
    spot, so a member collects two stamps for one sight: (1) Vietnam "Son Doong Cave" ↔ No. 380 Son Doong / Phong Nha
    Caves; (2) Japan "Aoi Ike Winter Illumination" ↔ No. 725 Blue Pond; (3) US "Art Deco Historic District" ↔ No. 452
    South Beach (Art Deco); (4) US "One World Observatory" ↔ No. 868 One World Trade Center. Close call: (5) Mexico
    "San Miguel Arcángel Parish Church" ↔ No. 465 San Miguel de Allende (the town's stamp draws the same church).
    Claude recommends the Half Dome answer (A: the first thousand stays, the newer drawing is held, the extra row
    retired) for 1–4, and keeping both for 5 under the Fort Santiago rule (a named sight inside a first-thousand town is
    its own stamp).
    Already settled the Half Dome way without anyone deciding (the newer drawing is tied to no live row, so only the first
    thousand shows): France "Little Venice" under Colmar Old Town, Italy "Vatican Museums" under the Sistine Chapel, US
    "Liberty Bell" under Independence Hall, India "Dashashwamedh Ghat Ganga Aarti" under Varanasi Ghats.
11d. **Millennium Park's US drawing shows Cloud Gate (the Bean)**, front and centre — the same sculpture as the held
    first-thousand Cloud Gate. Live and not held. Hold it with Cloud Gate? (found 2026-12-28)

11g. **"Stamp where I am": the city stamp, a new ink every time, "I was here" everywhere — BUILT 2026-12-28, PUSHED 2026-12-29 (worker + website live, checked), ON PHONES 2026-12-29 (OTA 1.0.2612291618). 11h DECIDED: A. Open: a first real stamp to look at.**
    Her brother in Japan got nothing from "Stamp where I am" (the form lists no places; GPS alone only proves a searched spot;
    a city needs a photo). Founder, same day: "I like that we allow people to stamp where they are"; "wherever people stamp,
    let's put I was here as our own signature brand"; "a different color of stamp each time, even typographical cities";
    an airport or a border must come out "a different color from the last time I was in or out".
    **Built (six commits, 37154c3c..d9314eff, local):** (1) the form reads the phone's location on open and leads with
    "You are in <City> — Stamp <City>": one tap, a fresh reading within 25 km of the sensed point, verified by GPS, plain ink,
    one per city per day; (2) every NEW stamp draws one of the eight inks in the worker (ppDrawInk), never the color family of
    the member's last stamp at that place (found however long ago) nor of their most recent stamp; kept in meta.ink; the app
    remembers the last inks (src/lib/stampInks.js) so a prompt shows the color the passport gets; old stamps and drawn art
    unchanged; (3) "I was here!" now also on airport stamps (old ones too), country stamps by land and air, Local favorites
    (a line under the stamp) and a city alone. Two flaws found on the way and fixed: the ring stamp's date ran across its
    box; UNITED ARAB EMIRATES and other long names ran over the country stamp's frame.
    Shown to her: three pictures, Desktop folder "Globeskimmers stamp where I am (28 Dec)".
    Spots stay as now: searched and proven, "I was here @ <spot>". Not copied from Instagram: unproven tags and a list of
    every nearby business (cost, and the September fame rule; those go on cards). The 30-day idea is dropped at her word.
    **11h — DECIDED 2026-12-29: A** ("i choose A."), after the mock-up: the city you live in stamps once a day like any other
    city. That is what is live; nothing to build. The page-one home stamp from sign-up stays as it is. Not chosen: B, home is
    page one, stamped once (the meaning model already says so: "Home-city onboarding stamp is page ONE, not an achievement",
    and every member has that stamp from sign-up); "Stamp where I am" at home would say "<City> is your home. It is on page
    one." Mock-up of one traveler's January both ways sent 12-29 (Desktop folder, file 4): 31 stamps with 24 of them home,
    against 7 stamps that are all trips. Her call. **Known limit:** an airport stamped from the near-you list (no arrival or departure) is one stamp per
    airport for life, so it never draws a second ink; the airport sheet (arrival/departure) is the path that does.
    Next after that: famous places near you listed in the same sheet.

**Claude's**
11b. ~~Town check of India's and Japan's live pins~~ — **DONE 2026-12-28** (commits b021b54a + globe df83fb27; SQL is item 0).
    44 of 956 places were wrong: tied to a same-named place in another city (Delhi's Jama Masjid on Agra's, Kyoto's Gion on
    Fukuoka's, Shirdi's temple on one in Chennai), or pinned far off (Jagannath Temple Puri in Visakhapatnam, Zenko-ji in
    Tokyo, Wajima's market in Hakodate). Method and tools: `scratchpad/injp/` (towncheck → by-hand read → targeted look-ups →
    decisions.json → apply.py). Two Tokyo drawings (Metropolitan Government Building, Zojo-ji) showed on no live row; fixed.
    Noted, not changed: India's list has Vaishno Devi twice (Nos. 72 and 126), two drawings on one row, so one never shows.
11e. ~~First-thousand pin check by name~~ — **first pass DONE 2026-12-28** (994 looked up, 135 flags read; commit 88a915a2,
     in the same SQL file). Fixed: 15 pins on the wrong spot (Douro Valley in Spain, Puerto Princesa Underground River in the
     city, Cliffs of Moher, Twelve Apostles, Erawan Falls, Ise…), 9 twin rows retired, reach for Yellowstone, Galápagos, Taal,
     Mayon and El Nido, and the Coron / Boracay / Kawasan Falls doubles.
     **Reach of the large places — FILE READY 2026-12-28, awaiting her word:** `scripts/stamp-art/d1-reach-2026-12-28.sql`
     (65 statements, twice clean on a copy). 49 straightforward (a row with no reach could only be earned within 250 m of one
     point: Lake Bled 2 km, Santorini the island, Milford Sound moved to the terminal, Titicaca to Puno, Everest to Base Camp…)
     and 16 region-size choices shown to her in a table: Amazon (Manaus, 150 km), Pantanal (230 km), Okavango (110 km), Black
     Forest (Triberg, 35 km), Atacama (San Pedro, 70 km), Serengeti (100 km), Li River (70 km), Baikal (Listvyanka; Olkhon
     outside), Como (Bellagio 14 km; Como town outside, a wider circle takes in Lugano), Lofoten (Leknes, 75 km), Ningaloo,
     Raja Ampat, San Blas, Valdés, Wahiba, and Jeju Island (pin to the island's centre, 45 km, row renamed from "Seongsan
     Ilchulbong (Sunrise Peak)"). Principle: as tight as still lets a visitor earn it, and the next big city left outside.
     **RUN by her 2026-12-28 ("done"): verify_sql.py 65 of 65; PIN_FIX + lists + globe committed 752eeefa; PUSHED on her "push"
     (`3bfaf841..752eeefa`, Deploy website ✓, live globe identical to the pushed file).** She then asked whether any of the 16
     should change: one, the Li River — 70 km around Guilin also takes in the Longji Rice Terraces; fix ready in
     `scripts/stamp-art/d1-li-river-2026-12-28.sql` (point to Xingping, 47 km) — **RUN by her 2026-12-28, verified 1 of 1**;
     the China snapshot row and the globe dot moved (commit below); it rides with her next "push". Left as trade-offs, told
     to her: Lake Baikal (Olkhon outside) and Lake Como (Como town outside); a second stamp place for each is the clean fix
     if she ever wants it.
     Not in the file: about 40 smaller first-thousand rows with no reach (Trakai, Meteor Crater, Stone Forest…), the 84 the
     name search did not find, then the Philippine (443) and China (580) series by name.
11f. **List places tied to retired rows.** The 12-16/18 lists matched rows without seeing `class_ban` (the db snapshots do
     not carry it): 82 list places point at a row already retired as a duplicate. The 28 with drawings are fixed (12-28).
     The rest have no art yet: re-point each to its live twin when that country's SQL is prepared (item 12), and make
     `country-list.py` read `class_ban` so it cannot happen again. Seven have no live twin at all (St. Stephen's Cathedral
     in Vienna, Dolmabahçe Palace, one each in Canada and Hong Kong…): look at each.
12. Town check of the 26 no-art countries' rows that never ran, then ONE single-file command per batch (never a `for` loop).
    **The eight with art drawn are DONE (2026-12-28, commit cb51b37f):** Norway, Sweden, Finland, Denmark, Cuba, Tanzania,
    Costa Rica, Kenya — 1,837 places, 168 flags read, 26 pins corrected in place in each `d1-<country>-stamps.sql` (never run;
    each runs clean on an empty database). They are ready for the day she downloads the zips: one single-file command per
    country then. Still to do before she runs them: re-point their two places on retired rows (Bryggen, Suomenlinna → the
    first-thousand rows) and look at `district` reaches of 3 km. The other 18 no-art countries are still unchecked.
13. On her word: episode 1's passport pages and the MNL arrival stamp rendered from the real app; the YouTube setup pack
    (name, handle, About, banner, icon).
14. Refresh the Grok brief (doc + `Claude outputs/grok-brief/` + the Desktop folder "Globeskimmers for Grok") whenever a country
    goes live.
15. ~~First-thousand duplicates in the newer series~~ — **LISTED and ASKED 2026-12-28** (every live row run through the
    app's resolver, 35,390 rows; every drawn series place within 1 km of a first-thousand place read by eye; both drawings
    of each pair viewed). Sheet: Desktop folder **Globeskimmers duplicates to decide**. Awaiting her one answer (item 11c).
    Fixed the same day without a decision (her rule, "the first thousand are sacred"):
    - **Istanbul's Grand Bazaar (No. 343) showed no drawing at all** since the China index (11-24): China's Ürümqi bazaar
      is also named "Grand Bazaar" and took the name first. Resolver fix, commit 6c2f87a7 (one row changes in 35,390 live
      rows and the 98,301-row corpus). Needs push + OTA.
    - **Tottori Sand Dunes (No. 726) shows Japan's Sand Museum drawing**: the Japan list tied the museum to the dunes'
      row. The museum gets its own row; in the Japan pins file (see 11b).
    - **Doi Suthep (No. 741) is two live rows with one drawing** (a member can collect it twice under two names):
      the extra row is retired in the same file.
    Left alone, told to her: Wulingyuan (No. 365) and Mount Pinatubo (No. 769) no longer show their first-thousand
    drawings because her own China and Philippine series replaced them on their rows (Tianzi Mountain; the crater lake);
    India's Ganga Aarti drawing has no live place (its row was already retired under Varanasi Ghats).
    Still to review: 169 first-thousand drawings sit on two or more live rows (most on purpose: Great Wall sections,
    a park and its landmark). Doubles like "Statue of Liberty National Monument" pinned on Ellis Island need a pass.

**Dates coming up**
- 2027-01-15 — Play Console EU trader status (deadline Feb 2027); the early-2027 accelerator windows (see Dated reminders).
- 2027-01-22 — STA Cohort 9 closes (partnership money plan).
- early Feb 2027 — YC Spring reapply.

## Course change — founder, 2026-12-13 late night (played back for her yes; nothing below is built yet)

Said after the YC W27 no (Dec 11): "I still am on board with building our stamps until we build all of the steps of the
whole world … the most visited, the most popular places." The 600+ places inside China were "mind-blowing"; the point
of the product is that people like her, well travelled, still don't know those places exist.

**Stays**
- Stamps for the whole world, country by country, most-visited first. Her Grok bot ($100/mo) draws; Claude builds the
  lists, rows, SQL and the art index. Done by the bot: the Philippines (the rest of it; some PH art came from ChatGPT)
  and China 600+ — the zips are NOT uploaded yet (drop them in ~/Downloads → intake per [[grok-stamp-pipeline]]).
- **The first thousand are sacred.** The original world icon list (1,364 rows, the "Stamp Atlas") stays as it is, with
  its art, and no country series may insert a duplicate of one of them. The pipeline already matches by qid/name and
  PROMOTES the existing row instead of inserting (US list: 800 stampable · 661 promote · 1,364 insert); add a hard
  refusal in the SQL builders for any insert whose qid already exists.
- Members never pay for stamps. Monetisation starts around 1,000 TRUE users, aimed at tourism boards / destination
  offices (official stamps, counts-only reports), never at members. "Prove the concept, then find our people": the
  first 100,000 may take a while; the audience is true travellers of the world (her brother: Philippine Airlines +
  Boeing ambassador, flies weekly, would love airport stamps).
  **Partnership money plan DELIVERED 2026-12-18** (six researchers, 228 sources):
  `docs/research/reports/Tourism partnership money plan.md`. Verdict: **barter at ~100, pilot at ~1,000, license at
  ~10,000.** Now: a free official series + a monthly counts report (Japanese rally-report format) + sponsor-funded prizes;
  doors = Philippine DOT (campaign partner, not grant), airasia rewards (then Go Rewards, then Mabuhay Miles), Singapore
  Tourism Accelerator Cohort 9 (closes 2027-01-22), Abu Dhabi DCT–Hub71 (April 2027). At 1,000: paid campaigns
  US$2,000–15,000 under direct-award ceilings (PH ₱200K / ₱2M), 3–6-month pilots with a conversion trigger. At 10,000:
  white-label series licences (Bandwango band US$9,500–14,500/yr), aggregated destination reports (US$5,000–25,000),
  airline bonus-mile pools. Disney/Universal/LA28/landmarks = listing-only lanes, never partners (LA28 floor ≈ US$50M).
  Rules: never sell records or location (Apple 5.1.2, Play, FTC); never sell a verified badge; sponsored layer labelled
  and separate; write "want to go" consent now so aggregated demand can be sold in 2028. **Eight contract decisions are
  hers alone**; the one edit every contract needs: carve the stamp art out of the partner's perpetual "Logos/media/IP"
  licence. Relaying partner requests to members: labelled Mailbox News cards, opt-in, 1–2 per partner per month, never
  under-13, never gated on location permission, counts-only back to the partner.

**Starts, in order**
1. Intake China 600+ and the rest of PH from the bot (hers: the zips; mine: intake, index, SQL for her to run).
2. **United States series** next (list ready: 2,825 places incl. 39 LA28 venues; SQL when the art lands).
3. **Tokyo** — the first city series; Claude builds the list the PH/China way, she draws.
4. **Explore — the map** (the new big build; a tab on the bar). A world map that looks like a paper map; scroll /
   pan / pinch; tap a country → it highlights and zooms; inside it tap a state / region / city → a sheet: "California ·
   100 places you can stamp" with the list; tap a stamp → a clean, modern card ("digitally nice, like the future"):
   the stamp art, where it sits on the map, and one short line on why it's worth the trip (we already keep
   `why_visit` per place, guarded), then Collect it. Switzerland example: tap a canton/city → "9 tour spots here".
   Data: D1 attractions (name, city, country, lat/lng, qid, popularity, why_visit). MISSING: a region/state column →
   compute once from lat/lng with admin-1 boundaries, one SQL for her. Philippines level = islands/regions/cities,
   NEVER the P-word ([[never-province]]). Tech: SVG paper map (Natural Earth boundaries bundled, no tiles, no third
   party, works offline) + pins; MapLibre later only if streets are needed. Phases: (a) world + per-country counts;
   (b) country zoom + regions + lists; (c) the stamp card + pins; (d) paper texture and polish.
5. Then the queue as before: Stamp-with-a-friend referral polish, achievements, typographic cards.

**Pauses**
- No new accelerator applications until the numbers change (YC Spring 2027 ~Feb noted; Slauson/Wonder/Edge remain).

**Explore mock, 12-13 (six versions in one afternoon; link in memory):** 3D globe in space, paper/night, dots for every
stamp, counts under country names, dashed regions for 39 countries, capitals/cities/airports, traveller card in decision
order (Reachable from YOUR city, time in parts, prices in THEIR money ≈ US$ ≈ yours, stays in-app, where-you-are-from on
Want to go). **Founder, 12-13, tabled:** monetisation is NOT affiliate. Collect interest now ("Want to go" + where the
traveller is from); later sell the demand ("people from these countries want to come") to tourism boards and airlines in
exchange for discounts for our travellers, and be paid for the information. Build the collection first; sell nothing yet.

**Open for the founder (morning)**
1. The bar: five tabs (Passport · Stamp · Explore · Friends · Profile) or Explore in place of Friends?
2. Philippines map level: islands → regions → cities? (never province)
3. Tokyo scope: the 23 wards only, or Tokyo + day trips (Kamakura, Hakone, Nikko)? About how many places (150)?
4. The stamp card's "why it's a tour spot" line: AI-drafted with the forbidden-word guard and her approval per series
   (recommended; the report button exists), or Wikidata descriptions?
5. Explore phase (a)+(b) first, as a tappable version within the week, before (c)+(d)? Or the full thing at once?

## Passport first — founder brainstorm 2026-11-20 (ALL SEVEN DECIDED 2026-11-20; achievements + typographic cards are the open builds)

Brainstorm page (numbers read live 2026-11-20): https://claude.ai/artifact/YXduqDopipMrFL4Ua1LEvx
Mockup canvas (today vs A/B/C per decision; founder answers by letters): https://claude.ai/artifact/WZrFDQkKxwXz8CHF8TZbiN

What the live data said: 96 members; 30 active in the last 30 days; 25 of those opened the Passport; the paid finders drew 2–7 members each (Things to do 10); the app opens on Nearby (`mainPage: "Home"`). Stampable catalog = 26,009 rows (world/national/regional or secret), 25,332 with a Wikidata id; 108,068 rows in all. The five-year photo scan is live (Stamp button → Upload photos; stamps back to 2021-01-01; no five-photo cap; album holds 30). Hotel stays live only on City Cards (Stay category, no art). No remote feature switch exists today (SHOW_GEAR / SHOW_LUGGAGE are constants).

Decisions, numbered as the canvas rows (founder answered 1–3, then 4B, 6B and the cards, on 2026-11-20 evening; 5 still waiting):
1. **DECIDED 1B** — the app opens on the Passport (mainPage Home → Passport). A new member sees the empty book with the five-year photo card above it and a "Stamp all N places / One by one" choice in the sorter.
2. **DECIDED 2B, amended** — Nearby → "Stamps near you" (owned catalog, nearest first, Stamp button lit inside the footprint), finders one tap down under "Traveler tools". Founder: NO "Walk" buttons; tapping ANY stampable place opens its information page (the same place page as 3, before the visit: story + facts + distance + "stamp lights up inside the footprint"). Revisit option A (finders hidden in Profile) after 60 quiet days.
3. **DECIDED 3B, amended** — tap a stamp → the place page: Wikipedia lead + Wikidata facts (built, architect, height, visitors/yr, heritage status, only when present) with the CC BY-SA credit line, cached in KV; then "You were here" (date, photos, note); then one More menu of FIVE rows (who can see it, who sees its photos, where the stamp sits on the photo, move to another page, delete). Founder: the "How this stamp appears" (illustration / text only) choice is REMOVED, and (8:03 PM) the "Open the <city> board" door is REMOVED too — "I wanna simplify".
3b. PROPOSED 2026-11-20 (founder asked "can you preview the postcard… some photos are vertical"): from the place page, "Send as a postcard" opens a LIVE preview — the real photo on the front with the place's stamp in the corner, flip to see the back (message in the house italic, stamp box, postmark, address lines, country line). A wide photo makes a 3:2 card; a tall photo makes a 4:5 card, nothing cropped (today every photo postcard is forced to 3:2; video postcards already keep their shape). Canvas row "3 · Send as a postcard" (three frames). **YES 2026-11-21; BUILT 00:40, PUSHED 00:55 (main 272344b; OTA pending):** 4:5 front for a tall photo, editor on 4:5, meta.shape through the worker, PostcardCard draws both shapes. No flip (the card is one piece) and no corner stamp on the front.
4. **DECIDED 4B** — one audience question at welcome ("Who sees your passport? Friends · Everyone · Only me"), Friends the default; stamps and albums inherit it; per-stamp controls move under More; a QR on every profile ("Scan a friend" = friends on the spot).
5. **DECIDED 2026-11-20 (8:10 PM), amended** — founder: "I love 5C but I don't wanna quite hide the cards." City Cards STAY ON for everyone (no test switch); the Passport and the Stamp button DEFAULT to the stamps (the book); Cards are a secondary door inside the Passport, never the landing. Stay: still recommended hidden (not confirmed). NEW ASK: ACHIEVEMENTS for card stamping — tiers like a video game ("coffee connoisseur" at 30 coffee shops, ~50 achievement types across the card categories, thresholds a real person reaches: 5 / 15 / 30 / 60 / 100). PROPOSAL ON THE CANVAS (row 5, right: Cards page with achievements, the earned sheet, the ladder of fifty): 6 categories × 5 tiers at 5 / 15 / 30 / 60 / 100 (Coffee: First Pour · Regular · Coffee Connoisseur · Roaster's Friend · Caffeine Laureate; Restaurants: Table for One … Gourmand; Shopping, Convenience, Markets, Things to do likewise) + 20 for the way you stamp (First Card, Full Card, Home Turf, Away Game, Two/Five/Ten Cities, Three Flags, The Regular 10×, Loyal 25×, Neighborhood, Explorer, Coffee and Cake, Market to Table, Full Day, Early Bird, Night Owl, Century, Five Hundred, Anniversary). Distinct places count; shown once when earned; on the Cards page and (opt-in) the profile; never a streak, countdown or notification. **APPROVED 2026-11-20 8:39 PM (founder: "i love this")** — build as drawn; names stand until she renames any. **BUILT 2026-11-21 00:10, PUSHED 00:55 (main 272344b, worker deployed; OTA pending):** worker ladder + /city-cards/achievements + earned_now; shelf on the Cards tab; once-only sheet. Two seals renamed for data we hold (Weekender, All Year Round, Ten in One Town). Profile row of seals: later.
5b. Business cards, founder 8:10 PM: places WITHOUT drawn art must not look like placeholders — "if there are no art it should be a typographical design" (the app's TypographicStamp look: borderless layouts, region ink, worn texture). Redo the US / PH / JP / NYC fronts accordingly, then re-render the print files.
6. **DECIDED 6B** — four tabs: Passport · Stamp (raised, centre) · Friends · Profile. Boards and Mailbox move under Friends; "Stamps near you" becomes a card inside the Passport (with the Traveler tools door under it, per decision 2).
7. **DECIDED, expanded** — the founder loves 7A/7B and wants to ORDER. Six variations, each with its OWN QR so downloads can be compared per card (App Store Connect campaign `ct`, Play `utm_source`): `card-kit` (utilities + memories: stamping AND nearby services), `card-stamps` (stamp everywhere: airports, locally, globally; sample stamps, passport cover, open page, stamp on the passport, border crossings by land, air and sea), `card-us` (American travelers), `card-ph` (Filipino travelers), `card-jp` (people who love Japan), `card-nyc` (NYC local travelers). 3.5 × 2 in, QR ≥ 0.8 in, matte/uncoated back, scan test before printing. site/get/index.html: any `card-*` src now counts as medium "print" (edited 2026-11-20, NOT pushed). Then find an affordable online bulk colour printer (research in the canvas session; see Claude outputs/business-cards/).

**BUILT + PUSHED 2026-11-20 ~22:00 — slice 1 on main (1e79516; worker + site deployed; `npm run ota` pending):** open on the Passport; worker /flags + /attractions/facts; remoteFlags (place_page, stay_category); PlacePage + the five-row More menu; Stamp all in the photo sorter. See the 21:15 entry in docs/BUILD_TEST_CHECKLIST.md for gates and Activate lines. **Slice 2 (pushed 23:30):** four-tab bar, StampsNearYou + Traveler tools in the Passport, Mailbox doors (22:40 entry). **Slices 2+3 PUSHED 23:30 (main 9f390b1; OTA pending).** Slice 3: welcome audience question, your-code QR on the Profile (23:20 entry). Follow-ups filed: in-app scanner, QR auto-accept.

If agreed, the build is three small steps (each reversible, behind a `/flags` KV route): wk1 open-on-Passport + hide Stay + stamp sheet → place/memory/More + "Stamp all" in the sorter + flags route; wk2 Stamps near you + Traveler tools door + the place page; wk3 welcome audience question + profile QR + card files. Then the 1,000-member test (activation = a stamp with a photo within a day; week-two return; door taps).

## THE PIVOT — 2026-09-29, founder decision, effective immediately

**The product is the Virtual Passport plus the nearby finders. Nothing else.**
Removed from the app the same day (commit 99a2dd8; git keeps the code, the worker keeps
every route so existing booking data and webhooks stay servable): Get a Ride / cars /
transfers, Transportation (transit routes, times, info), Find a Hotel, My Trips (both
pages), Smart Packages (it is the hotel booking flow), Insights, Events / concerts /
sports / shows (the Ticketmaster rail), Travel Essentials (eSIM, bags, spaces), and the
"Today in {city}" card. KEPT: restaurants, coffee, ATM, money exchange, convenience,
restrooms, shopping malls, things to do, weather, basic crisis phrases, cultural info,
Home, Passport, Settings. (Text scanner and price scanner removed
completely 2026-10-03 — founder.)

Anything in the sections below that builds on hotels, rides, transit, events, packages
or trips is **shelved by this pivot**, not deleted from history: booking emails, hotel
filters and multi-room, saved cards, flights, car rental, Apple Pay on checkout, the
Nuitée lane generally. Do not build on them without a new founder decision.

**The Passport Plan (2026-09-29, evening):** all four research reports are in
docs/research/ and folded into one page — https://claude.ai/artifact/6q3WsLiBQw3qNq5j5pFomC
(the sized build queue, the ten founder decisions, first five partnership deals, LA28
timeline, the first-party data rules). It supersedes the raw list below as the working plan.

## First 1,000 members — customer acquisition, founder 2026-11-20 ("after we update the look of the app, let's start customer acquisition and find a way to find our first 1000 customers who are into the type of stuff we built")

Queued to start the moment the passport-first look is on phones (slices 1–4 pushed + OTA). Inputs already on file:
the growth audiences (Filipino travelers first; docs and the growth artifact v3), the brand core (docs/BRAND_CORE.md),
the six QR business cards with per-card download tracking (Claude outputs/business-cards/), the X account
(@GlobeSkimmersHQ) and the message sheet. Deliverable when it starts: a 1,000-member plan with channels, the weekly
numbers to watch (installs by source, activation = first stamp with a photo within a day, week-two return), and the
first two weeks of concrete actions. **PLAN WRITTEN 2026-11-26:** `docs/plans/first-1000.md` (page: https://claude.ai/artifact/GnvpoCR1UzTbB6WeABd5wD). Baseline 96 accounts, ≈16 new in 30 days (4/week), 29 active/30d, 5/7d; target 1,000 by 2027-03-31 (≈55/week; 200 by Dec 31, 500 by Feb 14). Four engines: Filipino travelers now (balikbayan + Simbang Gabi, PH series as the hook, 20/wk) · LA in person (cards, a Saturday table, partner QRs, 10/wk) · China series on RedNote/Instagram (10/wk) · product loops (Stamp with a friend, profile QR, Product Hunt, Apple featuring, keywords; 15/wk; Wrapped SKIPPED 11-26). Claude's first-two-weeks: weekly growth report (DONE 11-26: the Monday numbers panel), stamp events carry user_id (DONE 11-26), referral collectible BUILT 11-26 (push + OTA to activate; design-7 art to draw), keywords Dec 2, PH SQL + launch kit when art lands, official-stamp flag + partner report on the first yes. Founder's: 200 cards by Nov 28, the fastest fifty one-on-one, 10 creator DMs/week, three partner emails, five posts/week, Simbang Gabi, her hours/week.

## United States stamp list — founder 2026-11-22 ("top most visited places in United States, tourist, and novelty and local") — BUILT

Beside the Philippines (439, 11-13) and China (611, 11-14) lists: `scripts/stamp-art/united-states/` → 2,825 places, every
state + D.C., in three kinds: **Tourist** 871 (the most visited; a published count where one exists: NPS 2024, TEA/AECOM
2023, operators' estimates), **Novelty** 558 (roadside America, including every Buc-ee's — 52 stores in 14 states, its own
section, founder 11-22), **Local** 1,396, plus **Olympic venues · Los Angeles 2028** (39 venues, founder 11-22 evening:
"include all the olympic venues in USA … label it Olympic venue for what sports … city and state, and country"; category
`Olympic venue · <sports>`, a Country column on every row; art rule: the venue itself, never the rings/emblem/torch/mascot).
Checked against the LIVE attractions D1 on 11-22: 800 stampable today · 661 in the database, not yet stampable · 1,364
need a row; 101 already have art (+14 share).
Deliverables: `Claude outputs/Globeskimmers-United-States-2825-places.pdf` + `…-stamp-list.xlsx` (Summary · Tourist ·
Novelty · Local · All by region · To draw ✓), plus the Tourist (871) and Novelty (558) lists as their own PDFs
(founder 11-22 evening, `report.mjs <Kind>`), all copied to the Desktop. Open: the founder's cut line (which kinds/regions to
draw first); when art lands, one SQL file (promotions + inserts) as the world tracker did. Honest note: the PH and CN tiers
were curated by fame, not measured visits; the US Tourist tier is the first with published counts attached.


## THE LONG PLAN — standing order, founder 2026-11-26: "Save this plan until we make it to hundreds of billions of dollars"

`docs/STRATEGY_AUDIT_2026-11-26.md` is the long plan (artifact: https://claude.ai/artifact/MuCmbvpvLg122vXpJja3Pj). The Amex of the passport generation: proof → points → payments → planes. Members never pay for stamps; places, destinations, airports, airlines, sponsors and later the issuing bank pay. Retention is the number every rung is priced off. Every quarterly plan in this file answers to its ladder (1,000 by Mar 2027 · 50k in 2027 · 1M in the LA28 year · 10–25M by 2031 · 100M ~2032–33). Replace only on the founder's word.

## The honest audit — founder 2026-11-26 ("audit the possibility of Globeskimmers becoming something big… hundreds of billions")

`docs/STRATEGY_AUDIT_2026-11-26.md`. Answer: yes, and not through an airline. Proof of presence → loyalty currency (stamps that
pay; Bilt $10.75B is the pattern) → card via a bank partner → wallet and acceptance on partner rails → "the American Express of the
passport generation" (Amex ~$230–250B contains every dream but the planes). Six paths judged (presence data · loyalty · wallet ·
trusted marketplace with verified-only reviews, which conflicts with the 10-03 no-booking rule and is to be re-decided at 1M
members · brand and products, starting with the printed passport book · airline = a trophy to buy at $50B+, not a path). Ladder:
1,000 members by Mar 2027 → 50k + stamp rewards 2027 → 1M + the card in the LA28 year → 10–25M + the wallet 2029–31 → 100M+.
This quarter: No Excuses + web app, 1,000 members + retention curve, three paid official stamps, the printed passport book on sale
by spring, Slauson/Wonder/zero-cost stack now, YC Feb + speedrun spring with those facts. Decisions open for the founder: adopt the
Amex sentence; schedule the verified-reviews re-decision; green-light the printed passport book as the first product.

## The No Excuses Fund (.TECH domains) — founder 2026-11-26 — DECLINED by the founder the same day (the "free" .tech showed $49.99; "I don't wanna do .tech anymore", focus on the next 1,000 members). KEPT: the web app at https://globeskimmers-app.maizasimeon.workers.dev (demo link for investors), the 12-slide deck (reusable), the eight answers.

$1M equity-free, grants of $10K / $50K / $100K, "working builds only", founders 18+, day zero to pre-Series A; she registered
2026-11-17 (@beach3303). Eight questions; paste-ready answers in `Claude outputs/noexcuses-application-2026-11-26.md`
(30-day unique users 29, members 96, revenue $0, no co-founders, bootstrapped). **Two prerequisites:** (1) the product live
on its own .tech domain, not a redirect → `wrangler-app.toml` + `.github/workflows/deploy-app.yml` (commit 11f6eb2, not pushed):
the web build of the app as the `globeskimmers-app` Worker; her steps: `npx wrangler deploy --config wrangler-app.toml` (the
gate refuses it to Claude), register globeskimmers.tech via the form's free link, add the zone to Cloudflare, attach the custom
domain in the dashboard, add the two VITE_SUPABASE_* repository variables so CI can rebuild it on push; (2) a deck or video →
deck built 11-26 (Slides artifact https://claude.ai/artifact/R9DhYkDPxUiKjhB4UQW6Gt, 10 slides, download as PDF ≤ 10 MB);
a 60–90 s phone screen recording is optional and recommended. Open: her answer to "registered company?"; ask for $100K.

**Speedrun said no 11-26 → the global investor/incubator research** (six background researchers, report to
`docs/research/reports/GlobeSkimmers global investors and incubators.md`): travel programs, tourism boards + stages, media-pull
investors, founder-fit funds, the payments/travel-network path, lead-investor candidates. **DELIVERED 11-26:** `docs/research/reports/GlobeSkimmers global investors and incubators.md` — best-fit lead Slauson & Co. (LA), parallel Wonder Ventures; the blocker every door names is the full-time job, not ~100 users; zero-cost stack this week (Cloudflare Tier 3, Amber Grant by Nov 30, Verizon by Dec 7, Grid110, Apple Featuring); open forms (Graham & Walker, Hyphen, Cleo, January, Precursor, Z Fellows, Founder University, The Pitch, Expert Dojo); YC Spring 2027 after Dec 11, speedrun SR009 with a delta. Airline ambition judged not fundable from an app; payments on partner rails.

## China stamp series — founder 2026-11-22/23 — DRAWN, review done, ART LIVE 11-24 (558 files), ROWS LIVE 11-26 — push + OTA next

The founder drew the China list in Grok: 562 of 611 arrived 11-23 as zips in ~/Downloads (`subtle_fixes_01…46`, `china_stamps_batch47…58`),
squared to `Claude outputs/stamp-ready/` (transparent background kept). Her rule (11-22): review everything at the end, one list.
**The concerns list (11-23):** 017 Universal Beijing Resort (Universal globe), 060 Shanghai Disneyland (castle), 602 Discoveryland
Dalian (Disney-shaped castle, soft), 429 Orange Isle (Young Mao sculpture — a political portrait, her call). Everything else clear.
**Not drawn:** 31 that already have world-set art; **batch 53 (552–561, Tibet) — no zip in Downloads**; 8 Grok skipped (066, 090, 099,
104, 119, 124, 134, 343). **Art LIVE 11-24:** Claude ran the fixed `upload.sh` while she was away — 558 of 558 on the server (the 4 concerns +
Potala/Jokhang held in hold.json). **Rows LIVE 11-26:** she ran `d1-china-stamps.sql` on this Mac (116 promotions + 279 inserts, verified: China rows 2621 → 2899,
445 stampable; 24 pins are Claude's from the map, marked "verify" in review-rows.txt). **Next: push + OTA** so phones carry stampArtChina.js. **Decisions open:** swap the
live Potala Palace / Jokhang Temple for the new series look (backups kept); the four redraws; batch 53. App side committed 11-23
(`src/lib/stampArtChina.js`, consulted before the old index) — needs a push + OTA for rows whose database name differs from the file.
Ledger: `scripts/stamp-art/china/review-batches.md`.

## A friend's four reports — 2026-11-21 (LIVE on phones via OTA 1.0.2611210829; verification signals still to land in D1)

**Mail white screen — 2026-11-22 (FIXED, committed 454c1b2 + f431f9e + a1d0547, NOT pushed; OTA pending).** A postcard from a
sender with a Seal blanked the Mail page for nine days (an un-imported `<SealedHandle>` in four files; no gate saw a JSX
name). Fixed, the two lint rules are permanent, and every page now sits in an error boundary that shows Try again and
logs `page_error` to D1. Activate: push → `npm run ota`. Watch D1 for `page_error`.

Photos arriving without a location (iOS web picker strips the tag) → the phone's own picker on every Passport door;
a stamped photo refused by City Boards → "Share one with the city board" from the place page, the stamp as proof;
delayed alerts → quiet hours by the phone's clock; one notifications place → the News tab in the Friends tab (Mailbox).
Open: verify on a phone after the OTA; if the native picker still loses GPS on some iOS versions, the fallback is to
read PHAsset.location in the VideoShrink plugin's probe for photos too.

## Play Console housekeeping — tabled 2026-11-10 (founder: "let's tab these for another day")

- **EU trader status** — declare by **February 2027** or Play removes the app globally. Globeskimmers is a
  business → "trader"; a trader's name, address, email and phone show to EU users, and the profile still
  carries the founder's home address. Order: get a business address (ties to the accelerator / entity
  decision) → put it on the Play developer profile → declare trader. Remind the founder by **2027-01-15**.
- **Account website** still reads the dead base44 URL → `https://globeskimmers.io`, which needs Google Search
  Console ownership first. Founder chose the HTML-file method over DNS: she adds the URL-prefix property in
  Search Console, downloads the `google….html` file, Claude commits it into `site/`, she pushes, taps Verify,
  then Play Console → Account details → Website → Send verification request.

## The shelf of books — tabled 2026-11-13 (founder: "let's table that..")

Brainstormed and parked, nothing decided, nothing built. Canvas with both sketches: https://claude.ai/artifact/DksqnJCch5ZC8dTjy9k5aw
(boards FoundingStamp and LifeBook; private to the founder).

- **Founding stamp** — OFF THE SHELF: founder 2026-12-16 ("I love it. Can we do this… make it feel exclusive where you
  always say the first thousand innovators only"), BUILT the same morning (see the 2026-12-16 section at the end). The
  Silver Seal (12-01) stayed too: the Seal is the invitation ink on the handle, the Founding stamp is the number on page one.
  Original note: a numbered "Founding Skimmer No. N" collectible on the passport's page one (by the member number), earned
  at 5 distinct places with ≥1 verified, capped at 1,000; show "No. 37", never "37 of 1,000". Not a Seal: Seals mean verified.
- **Second book for life moments** (quinceañera, wedding, graduation, kids' school photos, sports, first job, engagement,
  first child, milestones), a swipe to the right of the passport. Name offered: **Keepsake** ("Keep it"); alt Life Book,
  Chapters, Milestones. Same booklet, cream pages, moment stamps in their own ink; every page starts Only me; kids never
  wider than Friends; dated not timed (backdating, no GPS / 48 h); a moment can go out as a postcard. The acquisition bet:
  moments have built-in family audiences on Viber/Messenger.
- **About-me book** — passion, hobbies, talent, skills, work. Name offered: **Portrait** (or the passport's own identity
  pages, like a real passport's first spread). Work as "where my work has taken me" (postings as stamps — OFWs, nurses,
  seafarers), never a résumé; show-don't-claim (a clip/photo per passion, no endorsements or counts); no work page under
  18; default Friends & followers; a **Calling Card** share (QR → /p/ link) as the growth loop.
- **Third book replacing City Cards**: **Atlas** (alt Logbook, Field Notes) — polish, not growth; last or never.
- Order suggested if revived: founding stamp → Keepsake v1 → identity pages + Calling Card → Atlas.


## Cards are regional, twenty stamps, with stays — founder decision 2026-11-06 (amends the City Cards section below)

**Decided (founder, 2026-11-06, "yes to all except Passport wrap"; docs/plans/cards-and-passport.md):** a card
covers a METRO AREA, not a city — "Greater Phoenix", not Mesa and Scottsdale apart (US: the Census combined
area, else the metro area, by county; abroad: 73 curated metro circles, else the city) — holds TWENTY stamps,
is numbered (No. 1, No. 2 …) and never expires: no card per year. Stay (where you slept) and Do (activities,
tours, local museums — the brag-worthy places stay in the passport) join Eat · Coffee · Shop · Market ·
Convenience. A stay is PRIVATE by default: everyone else reads "Accommodation · city · date"; the owner can
show the hotel's name stamp by stamp (and set a default in Settings) and keep a private note; stays never
reach a feed, a board or a share. Passport Wrapped WAITS (her call). Built 2026-11-06 (stamping-v2 7ce51ee +
2dc428a): after the push, the founder runs the one-time remap (`POST /admin/city-cards/remap`, admin
session) that folds the old city cards into the area cards, then the OTA. Open: the Stay and Do stamp art
(word stamps until drawn), stay sensing (not built; founder 2026-11-08: at ANY hour — "remove the 9pm to 7am
curfew" — the dwell test replaces the clock: held at the lodging, not passing through, once per place per day).

## Border grace and Border Watch — founder decisions 2026-11-03 → 06

A crossing is a 48-hour WINDOW, not a line (docs/plans/border-grace.md): the sheet on any page, the Entry
waiting card, eight random inks, bigger flags, the countries' own lines, airport windows, the sensed flight
(adults; Departure only / Arrival only / Stamp both / I didn't fly), one privacy line ("Your location stays on
your phone. We only ask so you never miss a stamp."), one switch — LIVE 2026-11-06 (main 6644758 + efbf783,
OTA 1.0.2611061907), with the ports of entry (264 named posts) and the line ahead. **Border Watch** (built
2026-11-06 PM, "include border watch with this build"): per trip, off by default, off by itself after 24 hours;
the phone checks its state or country with the app closed (iOS significant-change + Always; Android a visible
foreground service with Stop) and notifies once per line; the window does the rest. Ships with the next store
builds on both platforms (Play needs the foreground-service declaration). Open: ports v2 (US highways).

## What stamps the Virtual Passport — founder decision 2026-10-28 (City Cards)

**Decided (founder, 2026-10-28):** the Virtual Passport takes ONLY these stamps: Things to Do
attractions ("I was here", typographic or official art), airports (arrivals), cities, countries at a
border crossing, collectible stamps (the City Boards stamp and any future one), and the virtual art
stamps (the commissioned art). **No nearby-service stamp ever lands in the passport again.**
Restaurants, cafés, shops and convenience stores go on City Cards (below); **ATMs, restrooms and
Money Exchange stamp nothing at all** (founder, 2026-10-28 late: "no stamp for ATM, no stamp for
restroom, no stamp for money exchange").

Where "I was here, get the stamp" stands today (checked in the code 2026-10-28): on Places to Eat,
Coffee and Things to Do cards on phones; Shopping got it in e6e2d75 (2026-10-26, on main, not on
phones until the next OTA); Convenience Store never had it. Under this decision the button on Eat,
Coffee and Shopping becomes the City Card stamp, Convenience Store gets it too, Things to Do keeps
stamping the passport, and the nearby-service passport stamps already minted (kind 'city', entity
places:<gid>, typographic) convert into City Card stamps — never deleted.

**City Cards — to build (realistic mockup https://claude.ai/artifact/BXGjgjt1bmzy15mGWoQdM8; the
founder's ChatGPT "Local Finds Card" boards are the brief):**
- **One card per city per year, numbered:** "Los Angeles 2026 · No. 1". The year prints on the card
  so each year gets its own design (founder: "put also 2026 so we can design different for 2027").
  Ten stamps complete a card and the next find in that city starts No. 2 (founder: "YES!").
- **Only four finders stamp a card:** Places to Eat, Coffee, Shopping, Convenience Store (founder:
  "All i need is coffee, place to eat, shopping, and convenience store to be stampable in city
  cards"). The card's button replaces "I was here" on those cards, with today's GPS proof.
- **No punches** (founder: "i dont like punches"). Each slot is a STAMP: the founder's round
  CATEGORY STAMP artwork — the PNGs she sent 2026-10-28: Restaurant ×2, Coffee Shop ×2,
  Convenience Store ×2, Market ×2 (she calls them stamps; Claude's word "seal" confused her — don't
  use it) — with the BUSINESS NAME and the DATE of the visit printed in type under it, in the
  category's ink. A Shopping category stamp PNG is still needed (the mockup cuts two from her
  ChatGPT card), and which finder the Market artwork belongs to is open (markets/grocers inside
  Shopping or Convenience?). This is the placeholder until a business partners with Globeskimmers
  financially and contractually; then its own stamp art replaces the category stamp on every card
  it has stamped. The artwork ships in the app (R2 or the bundle); the words come from the row.
  **The partner plan is internal (founder, 2026-10-28 late: "we can hide our plans from the
  public"): nothing in the app says a business can get its own stamp, no "their own stamp" slot, no
  "coming soon" — a partner's art simply appears when it lands. Not on the mockup either (founder,
  2026-10-29: "i don't like to display the blank future partner's own art until the future when we
  have it") — the canvas shows a business's stamp as A and B only.**
- Cards are shareable (a story card, like a stamp) and carry the four privacy words, capped by the
  passport; friends see them on the profile folder and in Home news.
- **Ten stamps completes the card and that is all: the Virtual Passport is NOT stamped** (founder:
  "once we reach 10 we dont stamp virtual passport") — the card gets its COMPLETE mark and stays in
  City Cards; no collectible either.
- **Placement (built 2026-10-28):** (1) Home's CITY CARDS tab — it took My Profile's tab; the
  Profile keeps its bottom-bar button — is the home; (2) the four finders' cards are where you
  stamp; (3) a visited Traveler page lists their cards at your level. **No card on a City Board
  page** (founder, 2026-10-28: "remove city board row with city card inside city board") — the
  board stays the public wall.
- **The button's words (founder, 2026-10-28 late):** "I was here, get the stamp!" on the four
  finders too — the line under it says which book ("Your Los Angeles card, not your passport · Only
  at the place, by GPS"). Not "Stamp my Los Angeles card".
- **Repeat visits (founder: "a plan for stamping twice or 10 or 20 times"; built 2026-10-28):** the
  button stays. A business holds ONE slot per card; another day's tap adds a visit to that stamp
  (×2, ×3… with the latest date), never a second slot, so a card stays ten different spots; twice
  in a day reads "Already stamped today"; a business from a completed card can take a slot on the
  next card. The place card remembers without a tap: "On your Los Angeles 2026 card · stamped
  Oct 24 · 3 visits" under the button (one read of the member's cards per finder page).
- Vocabulary everywhere: stamp / stamped / category stamp. Never punch, never seal.
- **Tap a stamp (founder, 2026-10-29: "i like A but … i also like to keep the 10 local stamps";
  built 2026-10-29):** the card keeps its ten category stamps; a tap on any of them opens the
  business's TYPE-ONLY stamp big (the passport's TypographicStamp — name, city, state, country,
  first day), the visits ("3 VISITS · OCT 24 – OCT 28, 2026"), the category stamp small with
  the facts, and Share this stamp (owner only). "Tap a stamp to see it big" under the card.
  The other placement — the place card's stamped panel showing the type-only stamp — was mocked up
  (option 2) and not chosen (founder, 2026-10-29: "i like option 1"); its board is off the canvas.
- **Open:** the card's name ("City Card" here; ChatGPT wrote "Local Finds Card"); what a partner
  pays for its own stamp; the Market artwork's finder; a Shopping category stamp from the founder.

**Founder call, 2026-09-29 (late):** NO dish stamps inside the passport — the passport is
places only ("a passport isn't a place to collect food"). Food sharing is wanted, big, but
in its own object. Brainstorm delivered: postcards (a dish/moment photo + dish name +
where + experience caption + a city POSTMARK, sent to friends — the feed is a mailbox),
suitcase stickers (playful collectibles and creature/character art live on the profile's
suitcase, never on stamps — this is also the cleaner Disney/aquarium art surface), trip
pages later. Passport = proof · Postcards = moments · Stickers = personality. Mockups delivered
2026-09-29 (all private artifacts): suitcase stickers CrXq13WePxzqxjopKUtszS; postcards,
mailbox feed, photo packet + public postcard rack, the full profile (suitcase banner,
stats row with followers, Follow + ✉️ Postcard verbs, PASSPORT/POSTCARDS/SUITCASE/TAGGED
tabs), and the event-night trio (factual ticket-stub stamp + tour-poster sticker +
postcard) with the money (official sticker drops ~$2.5–20k anchors, demand reports,
ticket affiliate later): Cd2qNnmp4BnuShfS1Rc9eV. Founder liked the suitcase and set the bar
2026-09-29: "not too cartoon … respectable." Suitcase redesigned same day (v2 of the
mockup): stickers become 1920s hotel LUGGAGE LABELS (aged paper, engraved line art, serif,
muted inks, the stamps' worn-ink filter; naturalist animals, never mascots; no emoji on
the trunk). Founder rejected the first three flat-vector trunks ("not buying") and set the realism
bar at the passport cover's photo-real render, plus asked how a lifetime of stickers fits.
Round three (mockup v3, same artifact): studio-light realistic Steamer hero; SPACE solved
by (1) the five-face spin, ~10 labels/face, (2) the growing luggage SET — fill a piece,
the porter brings the next; the profile banner becomes the stacked set, (3) period-correct
label overlap with tap-to-front, (4) a keepsake tray inside the lid for peeled labels,
(5) pinch-zoom. Production trunk = a photo-real render from the same pipeline as the
passport cover (locked prompt written into the mockup; labels composited on top so they
stay draggable). Materials wardrobe: navy Steamer default · Cognac · Midnight · Expedition.
Awaiting the founder's reaction to round three and to postcards.

**Founder directives, 2026-09-29 (late night):**
- KEEP the existing share-to-social of passport pages ("I was here") — nothing replaces it
  until the network is large; the trunk share is additive. (Nothing was removed.)
- Usernames: yes — every user creates a handle and can change it (worker-side uniqueness,
  reserved list, 5 changes/30 days (founder 2026-10-18; was 2), old handle released; per the social architecture).
- Teen/child protection must match what Meta, Instagram, TikTok and Snapchat actually do —
  DONE, docs/research/teen-safety-platforms-2026-09.md. Verdict: our spec already meets or
  beats platform parity on substance (forced private for minors, no DMs, tag consent, 24h
  delayed visibility, never-live location, fail-closed photo moderation, reverse-chron feed,
  no like counts, no under-18 ad personalization). NINE ADDS bound into Social P1/P2:
  (1) consume the OS Declared Age Range + parental-consent signals before social opt-in;
  (2) birth year locks after first entry — age-up edits need the OS signal or support;
  (3) AUSTRALIA: no social opt-in under 16 for AU users (their under-16 law is live);
  (4) UK Online Safety Act children's-access + risk assessments written BEFORE P2 ships;
  (5) standing invariant: if push notifications ever ship, none to minors 21:00–07:00;
  (6) minor-safety reports get a 24-hour triage SLA; (7) NSFWJS client pre-check as a
  courtesy before upload; (8) log the age-assurance method and date per account;
  (9) state the location doctrine (never live, 24h delay for minors) in store + privacy copy.
  Reasoned skips: parental dashboards, AI age estimation, screen-time tools, PG-13 tiers
  (we are not an infinite feed; audits show dashboards are the least effective tool).
- Ship to BOTH stores as soon as the social build is complete (the P1 native build carries
  the store questionnaire changes; both platforms always).
- NEXT PROJECT: the globeskimmers.io landing page — match the pivot; value prop around
  "collect memories, collect memory photos"; the travel quotes STAY.
- Suitcase v1 BUILT same day (672e47c): trunk on the Passport page, 7 derived label rules,
  story sheets, earn toasts, branded share; photo-real skin auto-upgrades from R2 when the
  founder uploads their render (docs/TRUNK_RENDER_PROMPT.md). Ships with next OTA.

**Rename shortlist (founder ask, 2026-09-30): 7 names verified AVAILABLE** — .com free
(registry RDAP), .app free, no same-name App Store app on 2026-09-30: HereStamp ·
Stampfari · WentMark · Stampolo · StampMile · HereWent · WhereWent. Claude's top three:
HereStamp (says the product), Stampfari (the fun one), WentMark (the dignified one).
Dead on arrival: BeenStamp and TrekStamp (apps with those exact names exist). Reminders:
domains are snap-uppable — register favorites BEFORE deliberating long; trademark
clearance (USPTO/EUIPO) is a lawyer step before committing; the app's bundle id
com.globeskimmers.app is LOCKED but the display name, store listing and domain can all
change. No verdict yet. Founder's leanings so far: StampNomad, HereStamp, Stampsy (taken). Fun round
2026-09-30 added five more verified-available: **Stampsies · Stampzee · Stampaloo · StampAhoy ·
StampYay** (plus earlier: StampAtlast, Atlastamp, StampVoyage, StampChase, StampRoam,
StampNomad, StampTrove, StampOrbit, HereStamp, Stampfari, WentMark, Stampolo, StampMile,
HereWent, WhereWent — 20 available in all). Catchiest taken ones (buy/lawyer path):
Stamply, StampChamp, StampCamp, Stamperoo, Stampito. Deliberately avoided: "Stampy"
(a famous Minecraft YouTuber owns that word culturally). Meaning round 2026-09-30: every
plain dictionary travel-word .com is squatted (safara, rihla, tabi-, vandra, andiamo,
zinda, atrevo, audaz, memora, wanderlore, farbound… all registered). Fusions win: six
more verified available — **DareFar · WentBrave · DreamWent · WentLore · FarWent ·
StampBound** (26 available in all).

**Home cut, 2026-09-30 (founder): "remove dream and plan, dreamer's corner, deal radar."**
Done same day: the DREAM & PLAN kicker, DreamersCorner and DealRadarRow are off Home (phone
and tablet; DealRadarRow deleted, DreamersCorner's file stays for its shared rows cache that
HomeRows uses). KEPT by name: the daily travel quote (WanderlustLine) and the dream shelf.
Home is now: masthead → passport hero → search → NEARBY NOW (chips, stamps row) → dream
shelf → quote. Site door copy no longer names the removed rows.

**Smart Search, worldwide (founder, 2026-10-07: "I want us to be able to deliver answering
these questions globally").** Search stays on Home. A worldwide test suite
(scripts/search-eval, ~170 real traveler questions) runs the app's own planning code against
production; three independent reviewers grade the top 8 results of 119 of them. Done
2026-10-07: fixes 1–4, Round 1 (rating weighed by review count, distance, public restrooms,
markets/clubs routed), Round 1.5 + 2 (street-food rule, megachains, cheap eats, big cities
centered on their famous landmarks, cities looked up with their country), fix 5 (8,243
famous food places harvested from Wikipedia lead matching searches, each confirmed open on
Google, NO badge — founder: travelers trust Google more; Things to Do ranks sights by
popularity). Suite 124/124; graded "good" (3 reviewers per case, only changed lists
re-graded) went 25% → 31% → 36% → 39% (quality-2026-10-07*.json). **Agreed order next:** fix 8
requirements as real filters (open late/early, outdoor seating, groups, reservations, tap
to pay, drive-thru, wifi, 24/7) → fix 6 who it's for (kids by age, seniors, free) → fix 7
answer cards for place and destination questions (hours from Google, never invented
prices). Later: route search (Vegas → LA) and @handle search.

**Dream shelf = the region (founder, 2026-10-08; built, ba189aa…/dream/shelf).** Visitors come to "Los
Angeles", not Arcadia or Santa Clarita — every suburb gets the same three rows: Icons of <region>
(world/national stamps within 90 km of the region's center), Local favorites (regional), Worth a day
trip (90–250 km). Global (Naperville/Evanston → Chicago, Versailles → Paris). Event venues are not
shelf places. Greater LA data fixes: scripts/attractions-fixes/2026-10-08-la-dream-shelf.sql
(founder runs). **Stamp pages, agreed order:** merge duplicate stamps → match every world/national
stamp to Google → "Why visit" + "Before you go" (dress code, who may enter — from official sites) →
pages for unlisted places → traveler place photos (opt-in at stamping, place not people, verified
visit). **Videos (founder, 2026-10-08), after the stamp pages, before events:** (1) short video
memories on your own stamps — up to 30 s, private or friends-only by default; (2) video in postcards
and the Blotter; (3) last, public place videos on attraction pages ("what it looks like inside"),
opt-in, place not people, verified visit only. Same fail-closed moderation as photos on sampled frames
plus the audio (speech-to-text), report + block on every video (Apple UGC rules); teens: no public
videos, friends only with the 24-hour delay. Storage/playback via a video service that converts
iPhone formats and streams (Cloudflare Stream is the likely pick — confirm pricing first). **App Store 1.0.3 → 1.0.4 (2026-10-10):**
build 13 was rejected for the Sign in with Apple logo (Guideline 4) and for outdated 6.5-inch iPhone and
13-inch iPad screenshots (2.3.3). Both issues are bug-fix eligible, so the founder replies asking Apple to
approve 1.0.3 as it is. Google, Apple and Facebook sign-in were verified on build 13 through TestFlight.
When it's approved, an OTA ships the official Apple button (3a73df2). 1.0.4 must carry real screenshots
of the current app, signed in, at 1284×2778 and 2064×2752. Claude makes them from the simulators, so no
iPad is needed. They show the passport, the Dream shelf and a finder with results; no marketing frames,
splash or login screens. Before submitting 1.0.4, run `scripts/ios-launch-check.sh` and a TestFlight
sign-in check (internal group "Lobster"). **GPS stamping redesign (founder decisions 2026-10-10):**
the founder's real-world test found that the Walk of Fame refused a stamp under the Dolby Theatre. Its
only pin sits at the La Brea end with a 250 m circle; the Dolby is 421 m away and the app's limit is
350 m. 62% of the 25,250 stamp places use that default circle, and ~400 famous stadiums are filed
as landmarks. ChatGPT and Grok were consulted. Decisions:
(1) **Same stamp for everyone.** Whether someone was inside or only on-site is recorded privately for
the founder's analytics, never shown on the stamp.
(2) **Venues (stadiums, theme parks, malls) stamp anywhere on the property**: gates, entrance plaza,
outside walls, its own parking. A nearby freeway or hotel doesn't count.
(3) **A refused stamp shows "I'm here, but the app is saying I'm not"** (founder's wording). Tapping it ALWAYS grants the stamp,
from anywhere (founder's choice after the cheating risk was raised). That stamp is marked "reported"
internally, below GPS/photo, and looks identical. Proof-gated features (City Board etc.) still need
GPS or photo. The tap also files an admin report titled "I'm here, but the app is saying I'm not" with: place
name and id, city, date and time, the user's spot rounded to ~1 city block with a map link, distance
from our pin, GPS accuracy, phone platform, an anonymous user code, and a status. Admin can export the
list to Excel (CSV) and fix the map later. EVERY tap is logged; no report is ever dropped or merged
away. Refusals where the user didn't tap are also counted per place, with no position kept, so a
place that fails silently still shows up.
(4) **A stamp keeps only a rough zone**: inside / on-site / nearby, plus a distance band. Never the
exact spot.
Claude's technical calls:
- famous long places get real shapes, the Walk of Fame first (Hollywood Blvd from La Brea to Gower,
  plus Vine from Sunset to Yucca);
- the server, not the phone, decides;
- GPS takes 2–3 readings and keeps the best;
- quick data fixes: stadium and theme-park sizes, duplicates, the broken "Verify I'm here", and the
  impossible-travel check that reads updated_at.
Privacy policy and store forms are updated the day it ships. The client half ships by OTA after Apple
approves 1.0.3.
**Suggest a Place to Stamp (founder decisions 2026-10-10)**, crowd-sourced Local favorites. Mockup:
https://claude.ai/artifact/7Q5HTErHgpe6eV1dgsArQu (6 screens).
- **Where it sits:** a section at the bottom of Home, just above the quotes. Headline: "Know a spot
  worth a visit?"
- **Who can suggest:** locals (their home city) and people with a GPS-verified stamp nearby.
- **The form:** place name, use my location or pin it on the map, an optional photo, and a "Why do you
  recommend it?" dropdown with 5 reasons plus Other (free text). The reasons:
  - breathtaking views or a great photo spot;
  - a fun walk, hike or place to explore;
  - local history or culture;
  - great for families and kids;
  - a hidden gem locals love.
  A duplicate suggestion (same name, close by) adds to the existing place's count.
- **Everyone sees every suggestion,** with its count ("3 of 5"). Users tell people "we review a place
  once 5 people suggest it". The count keeps going past 5.
- **Likes have no limit.** People can keep liking the place and each reason ("I agree"), and the
  totals are for bragging ("418 people love this").
- **Admin sees only places with 5 or more suggestions,** each with Approve / Decline and an Excel
  export, plus the split of locals vs visitors, the top reasons and the Other texts. Nothing goes live
  without the founder's approval.
- **An approved place becomes a "Local favorite" stamp,** a distinct style that always discloses
  "recommended by N people who've been there". It never uses the official icon art, so the fame bar
  for icons stands.
- **Still to decide:** suggestion rate limits, a "Local Scout" badge for suggesters, and moderating the
  free text (it goes through gbModerate).
**Built 2026-10-11 on the branch, ships in the post-approval wave:** (1) the **Before-you-go engine**
(POST /attractions/before-you-go — quote-backed facts or unknown, allowed sources only, batched support
check, byg:v1 90d/30d, caps, report flag); the app cards, the Why-visit batch writer and the 30-place
hand-check still follow. (2) The **under-13 freeze**: freeze:<uid> marker at the age gate, no stamps or
photos while frozen (403 under_age), daily cron purge after FREEZE_PURGE_DAYS = 7 (placeholder pending
counsel) via gbPurgeUserContent (now shared with account deletion and extended with postcards + follow
edges), POST /admin/age-appeal restores access with a corrected birthday. Still missing from the purge:
dish posts and their photos (Phase 1 item 6). (3) The **Why-visit engine** (POST /attractions/why-visit —
on open, never prefilled: encyclopedia summary by Wikidata id or a name match within 1 km, Google's
editorial one-liner only when already cached, our row; Sonnet writes the Why-visit line + a two-paragraph
story + up to 5 "what you can do" lines; code guards drop any number or proper name not in the inputs, an
8-word copy, prices/hours/rules words, marketing words, "wiki"; KV wv:v1 with NO expiry, why_visit also
written to D1; caps 300/day, 30/user, admin exempt; report flag) **and the attraction-page cards**: Why
visit on top above the stamp button (line, can-do bullets, "Read the story"), Before you go after Parking
(one row per rule with "What the official site says", source + checked date, Confirm link, "Something's
wrong?"). Mocked-data captures checked on 2026-10-11; real-traffic results wait for the deploy and the
30-place hand-check. (4) The **app side of the age tiers**: AuthContext reads the tier once per sign-in
(social/age) and after a birthday is entered; tier 'blocked' renders FrozenScreen in place of every route
(frozen notice, two-tap delete-now, access-only appeal to support@globeskimmers.io, sign out); tier 'teen'
shows TeenHoldNote instead of Mailbox, the Profile visibility switch and @username claim, the guestbook
sign/doodle/owner-message doors, and hides the Home friends invite. (5) **The stamping client half**
(GPS redesign decisions above): the phone no longer refuses by distance — the worker decides with its
shapes and footprints; GPS is the best of 2–3 fresh native readings (`getStampFix`); every refused
attraction stamp (attraction page, the Passport's nearby prompt, Verify I'm here) shows "I’m here, but the
app is saying I’m not", which resends the same request with `report:true` — always granted as 'reported',
always filed — and a report's park within a resort comes from the card's own pin, never the bad reading;
Verify I'm here is fixed (it never sent a reading, so it always failed on attractions since 10-03); admin
page "📍 I’m here, but…" desk with status, per-place refusals and an Excel (CSV) download. Worker fixes
found by the multi-agent review: EPCOT's one-word slug, variant stamps keep their parent (meta.parent_id),
a report never moves an existing stamp's date, the place check runs on the claim (far = not_here with
distance), Verify moves an "I was here" stamp onto its official id instead of duplicating it, refusal
counts no longer double-count reports. Second review round: a report from the general Grand Canyon card keeps
the Grand Canyon stamp (no rim from its pin); Verify refuses when the reading is at a different park or rim of
the same place ("Your GPS puts you at Grand Canyon North Rim — this stamp is …"); older variant stamps find
their parent by name near their pin; an untrusted reading on a stamp you already hold shows the report
button; after a report the button reads "In your Virtual Passport" with no ✓; iPhone GPS keeps retrying
while it warms up; Stamp a place keeps a city-block anchor. Also: toasts were off-centre and clipped on every
phone (fixed). (6) **Crossing and airport prompts: live GPS only** (founder bug, 2026-10-11 — in Azusa,
switching from a picked NYC back to "Explore where I am" asked to stamp a crossing into California). Both
prompts — and the "You're here — stamp it" chips — now act only on a LIVE fix (`isLiveFix`: read in this
app run, ≤ 30 min; ≤ 60 for the chips) — never a picked place, a manual switch or a restored last location.
A state/country crossing needs the previous live fix to be in another state or country, within 8 h, at
ground speed (≤ 300 km/h over less than an hour of readings, else ≤ 130 for a state, ≤ 250 for a country);
not a flight (the fix is outside every airport fence, and no live reading was inside one since); and
confirmed — both ends looked up again at street-block resolution (the everyday lookup shares one answer per
~11 km tile) with a fresh best-of-readings fix. Unconfirmable = no prompt. UK England/Scotland/Wales/NI
crossings now work (the lookup returns the nation). Border and airport stamps use the local date and a
city-block spot. Trade-off: a crossing with no app use for 8 h on either side gets no prompt. Toasts: one
container for the whole app (Settings' 9 messages and the frozen screen's now show), unique ids, stacked. (7) **Profile — one tap enlarges a virtual item or
a travel buddy** (founder, 2026-10-11): the big picture with × (or a tap outside) to collapse; inside it,
"Customize color & stickers" (items) or Sitting / Standing + "Rename or say goodbye" (buddies) open the
editors that a tap used to open. Swiping a buddy still changes its pose, on the shelf and in the big view.
(8) **Suggest a Place to Stamp — built 2026-10-12** (founder: "let's do this", "i love the mockup"), as the
decisions above and the 6-screen mockup say. Server: D1 tables ps_places / ps_votes / ps_likes in the events
database, made on first use (no SQL to run); suggest, check, everyone's list (near / most liked / newest /
mine), one place, likes, the admin desk (Ready / Approved / Declined, Approve / Decline, Excel), photos at
/ps-photo/. Locals = home pin within 50 km (or the same home city when no pin); visitors = a GPS- or
photo-proven stamp within 25 km. The same name within 1 km is the same place. Suggesting needs an adult
birthday (teens held, may like). Name, "Other" text and photos are moderated (photos fail closed). Choices
made in the build: a place you DECLINED refuses new suggestions with "We've already reviewed this place, and
it won't become a stamp" (nothing kept); Home tells a suggester once when their place becomes a stamp ("We'll
let you know" on the thanks screen is real); photo links carry no account id; account deletion removes votes,
photos and likes. The Local favorite stamp: id lf:<n>, the approved pin with a 150 m GPS circle, its own teal
stamp (never icon art) and "recommended by N people who've been there" on the stamp's card. Also on iPad
Home. Fix riding along, its own commit: the booklet crashed for every kind 'country' stamp (on main since
2026-10-05). The privacy policy and delete-account page now cover suggestions; they deploy with the merge.
A 71-agent review then changed four things: (a) a suggestion is user content shown from its first vote, so
every one has a **Report** button (an App Store rule for user content); 3 reports hide a place until you
decide, and the desk's new **Reported** tab offers Remove / Keep at any count (your bell rings on a first
report); (b) the server works out the town from the pin and never stores what a phone sends; (c) a Local
favorite stamp takes the approved place's own name, town and pin, starts private when the place is
sensitive (a chapel, a clinic), and no other stamp can wear the look; (d) deleting an account removes a
place only that person suggested. Also: an atomic daily limit, Android back closes the map and photo views,
screen readers now hear every toast in the app. A second review (52 agents) then tightened the takedown and
privacy: a hidden or removed place's photos are no longer served and Remove deletes them; Approve / Decline only
act on a place that is still open (a card loaded before reports hid it says "This place changed"); until a place
is approved, others see its pin only to about 100 m (a "Use my location" pin may be someone's home), and the
form says the pin is where you're standing; the locals/visitors split is admin-only; cathedrals, shrines,
mosques, gurdwaras, temples and the like now start private as visits and Local favorites (official icon stamps
are unchanged); a report on a removed Local favorite is still filed; the
desk shows each place's photos (even a hidden one, through one-hour signed links); each message is spoken once
to screen readers. "Add your home city" now picks it on the Suggest page (the draft stays) and says it is saved to
the profile. The shared-story disclosure under a Local favorite stays one line at about 24 px of a 1080-px story
(30 px would need two lines). A final verification (24 agents) caught that the landmark exceptions had made
"Canyon Ridge Hospital"-style names start public: the exception is now an exact phrase ("Cathedral Rock",
"Shrine Auditorium") and places of worship are also recognized in Spanish, French, German, Italian, Portuguese,
Thai, Chinese and Japanese; the near list now cuts off and orders by the same ~100 m pin it shows; keyboard users
can pin the map's centre; the newest home-city pick wins.
**Decided (founder, 2026-10-12):** the Dream shelf's row of official regional stamps (LACMA, Christ
Cathedral, the Getty Villa) is now **"Customer favorites"** — "Local favorite" belongs to the crowd-sourced
stamp. The worker names the rows, so it changes with the worker deploy (no OTA needed).
**Decided (founder, 2026-10-12):** the daily limit stays at 10 suggestions per person; no "Local Scout"
badge. Cost per suggestion: a Google map lookup (about half a cent, cached per ~110 m spot) and a Claude Haiku
safety check of the words (a small fraction of a cent), plus one for a photo — about a cent at most, so ten a day
caps one person at roughly 10 cents a day; likes, reports and browsing cost nothing extra.
**Still to decide (founder):** whether the admin desk may reverse a decision (asked 2026-10-12); the stamp's bottom line "RECOMMENDED BY
LOCALS" (from the mockup) is printed even when every recommender was a visitor — keep it, or require at
least one local before Approve.
**Ship order:** the worker must deploy BEFORE the OTA that carries this client — the deployed worker has
no report path, so on the old worker the report button would only show an error. Check that /passport/stamp
answers `report:true` with 200 `verified:'reported'`, and that /places/suggestions answers 200 with
`places`, then run the OTA.
**TEEN HOLD (founder, 2026-10-11): all social OFF for 13–17, effective with the next worker deploy.**
Teens keep every travel tool and a PRIVATE passport; every social/publishing door returns
"Social features open at age 18 — your passport stays yours, private" (code teen_hold, 403). Doors held:
public share, dish/coffee/store photos, owner notes, profile writes (name/bio/website/favorites/dreams),
postcards (send; teen recipients drop silently like blocks), signing friends' pages/blotter, follow +
accept (decline/unfollow/list/block stay, for safety), the feed (empty with held:'teen'), usernames,
tag-by-handle, both guestbook doors. One switch restores the built rails: TEEN_SOCIAL_ENABLED in the
worker. Privacy policy ¶minors rewritten to say this (dated Oct 11); the counsel brief now states the
posture and asks the lawyer to bless the re-enable plan. App-side "opens at age 18" empty states ride a
later OTA; until then teens see the server message.
**Teens §9 decided (founder, 2026-10-11):** under-13 = freeze + prompt delete + access-only appeal;
teen gallery photos = anonymous + 24h delay; birthday kept as FULL date after 18 (founder's call, against
the rec — policy wording + counsel question 3 cover it); lawyer = yes, one focused consult. The brief
(9 questions, attachments list, out-of-scope) is docs/legal/lawyer-brief-2026-10.md, published for
sharing at https://claude.ai/artifact/BbJ8D95J16cARThHMptV8e. Remaining §9 items default to (a).
**Teens plan Phase 0, first slab built 2026-10-11 (branch stamping-v2, deploys after 1.0.3 clears):**
dish/coffee/store photos refuse accounts with no birthday (unknown age may not post); a teen receives
postcards only from mutual friends whoever the sender is, an under-13 account receives none (send side
AND feed read side); handle lookups are exact (ilike's `_` wildcard could match the wrong account, even
in the admin Seal writes). The demo account got an adult birthday so reviewers can post dish photos.
Still needing the founder's answers: the 8 decisions in docs/plans/teens-and-minors.md §9 (under-13
freeze handling first — it gates the required-birthday step).
**"Dream shelf" is renamed "Stamp shelf" (founder, 2026-10-10** — "people might not be dreaming to
go there"). Visible strings and the App Store caption label only; internal names (DreamShelf.jsx, the
/dream/shelf route, DREAM_VENUE, analytics event names) deliberately keep their dream names.
**Tag a person PARKED (founder, 2026-10-10): "remove tag a person function until we have thousands
of users."** The UI entries are hidden behind `TAGGING_ENABLED = false` in src/lib/flags.js (the stamp
sheet row now reads "Details & visit date"); the worker's to_handle lane, unblock, the Mailbox card,
and old /t/<token> claim links all stay built and working, so flipping the flag brings it back whole.
Screenshot 2 of the 1.0.4 set (was TAG A FRIEND) is now the border/state-line stamp page
("BORDER CROSSINGS — Crossed a border? / stamp it on the way"; founder picked it 2026-10-10). Suggest a Place to Stamp is NOT affected: it stays queued (it needs no friend
graph).
**Tag a friend + the lost postcard (founder's real-world test, 2026-10-10; fixed on stamping-v2):**
diagnosis confirmed in code. (1) Tag a friend never carried a recipient — the app only minted share
links, so the built "tagged you" Mailbox card never fired for an in-app tag. Fixed: the worker's
passport/tag accepts to_handle (postcard rails: teens mutual-only, blocked tier refused, muted
response never reveals a block), and the Passport tag flow now opens a friend picker with @username
chips; the share link stays as the fallback and its toasts are honest about delivery. (2) A block in
EITHER direction silently eats postcards and tags while telling the sender "sent" (by design), but
blocks were write-only: invisible and irreversible. Fixed: social/follow op:list returns blocked[],
op:unblock removes the caller's own block row. The founder's lost postcard is most likely a stray
block row — check in Supabase SQL editor: `select * from api.user_blocks;` and
`select created_at, sender_id, to_user_id, place_name from api.postcards order by created_at desc
limit 20;` — delete the block row (both directions) and have the friend resend. Still open (optional):
a "your tag was accepted" notice for the sender, and an Unblock button in Settings/Profile (the
worker op exists; the UI rides a later OTA). **Safety and privacy fixes — FIRST after Apple approval (privacy audit 2026-10-08; the policy now
states today's behavior honestly and gets stronger as each ships):** (1) account deletion removes
everything — social profile + avatar, follows, blocks, postcards + photos, Blotter rows + doodles, dish
posts + photos, owner notes, luggage/gear, handle requests, D1 events (Apple 5.1.1(v)); (2) Block and
Report on profiles, followers, postcards and comments, block removes both follow edges and filters the
feed (Apple 1.2); (3) teens: an adult can't postcard a teen without a mutual follow, and teens' feeds
skip non-mutual broadcast cards; (4) postcard messages and profile name/bio go through gbModerate;
(5) a birthday under the minimum age freezes the account and stops collection (COPPA), then deletion.
**Birthday required for everyone (founder decision 2026-10-08; build after Apple approval):** full
date of birth becomes a required onboarding step (new users) and a one-time required sheet on next open
(existing users without one), using the existing locked age gate and DeclaredAgeRange. Why: an age check
for every account (minor safety, legal) and, in aggregate only, user demographics for investors and
future monetization. Present it in the app as an age check, never as "for ads/monetization" (Apple
5.1.1(ii) allows required data that is relevant or legally needed). The day it ships: Google Play Data
safety → date of birth (Other info) = Required; privacy policy → "we ask for your date of birth when you
sign up".
**Also after approval (found 2026-10-08):** airport and border stamps take their date from UTC
(AirportArrivalPrompt.jsx / BorderCrossingPrompt.jsx use `new Date().toISOString().slice(0,10)`), so an
evening landing in LA is dated the next day — switch to the local date like NearbyStampPrompt does.
**Events (founder, 2026-10-08; NOT built yet — after the Apple resubmission):** its own page,
never Home — this weekend / week / month, games, concerts, theater, holiday events, fireworks,
festivals, pop-ups; Ticketmaster (dormant code still in the worker) + curated famous yearly events;
tickets link out (no booking). Event stamps: at a stadium or venue, ask "Are you here for <team> vs
<team>?" from that day's listings and personalize the stamp. Revenue later: organizers pay to promote
events and get attendance reports — totals and age bands only, never individuals, small groups
suppressed, minors only inside totals. **The day organizer reports ship:** add the age-band purpose
(Analytics, or Advertising or marketing if sold as promotion) to date of birth in Google Play Data safety
and App Store App Privacy, and a privacy-policy line that anonymous age-band reports go to event partners.

**"Why visit" + "Before you go" — founder decisions 2026-10-11:** PREFILL DECIDED (founder, 2026-10-11, revised the same day):
**no prefill — on-open only, $0 upfront.** Demand leads: the admin stream already shows what people
actually stamp (founderAlert pings each new stamp; analytics counts stamps and page opens by place),
so pages fill exactly where real interest lands. The first opener of any place sees a brief
"gathering the story…" state for a few seconds — the build must make that state pretty. The top-200
prefill script stays written and ready: run it once (~$30) right before any marketing push, so icon
pages are full when strangers arrive. The rest stands: and the
cost envelope (~$50–80/month at 100 daily users, ceiling ~$1,900/month at full catalog) is APPROVED on
one condition: cache and keep everything we can forever. Doctrine: OUR layer (Why-visit lines, history,
what-you-can-do, AI-details permanent cache, traveler photos, guestbook) is kept FOREVER; only the
perishable facts refresh on schedule (Google data 30 days — their terms cap caching; official-site
facts re-checked every 90 days so closures and price changes never linger). On-open works worldwide:
the first traveler to open any uncached place (Lahore, Mumbai, Paris alike) triggers the lookups and
the card fills in seconds, then it's free for everyone after. Claude reads official sites in any
language and writes the lines in English. separate official-site lookup (not
folded into prices); the worship fallback line YES; "Why visit" sits at the TOP of the page, above the
Stamp button. Prefill scale still open — the founder asked for mockups first: 5 researched examples
(Statue of Liberty tickets/steps, Top of the Rock history/photo spots, Color Factory what's-inside,
Blue Mosque rules/respect, Griffith free/parking) are at https://claude.ai/artifact/Jxm11wEpu5756VyUxRDtdK,
every fact wearing a source chip (green = free: Wikipedia/Wikidata/OSM/our words; amber = paid: the
one-time ~13¢ official-site read, Google reviews 3.2¢/page-load). Ownership stance recorded: facts are
free, OUR summary sentences are ours forever, official-site quotes stay short + attributed. The
founder's 2026-10-11 question list (what is it, who built it, what's inside, steps, ticket strategy,
best photo spot, crowd windows — the Color Factory / Pedestal / Rockefeller standard) is the
acceptance bar for this layer. Shared traveler photos additionally get an optional "what's this spot
called?" label (e.g. "From the cable car"); the traveler always owns their photo (we display under
license, delete anytime).
**Traveler photos on place pages (founder, 2026-10-10; after the 1.0.4 screenshots).**
1. **Dish, drink and store photos join the place's gallery.** "Add a photo of what you ordered" or
   "got here" photos go into the place's photo gallery after Google's 1-3 photos, in Places to Eat,
   Coffee and convenience stores. Like Yelp: tap any photo to open a full-screen viewer that swipes
   left and right with a thumbnail strip and a close button. Every photo is labelled by source
   ("Google" vs "From travelers"), and every traveler photo has Report.
2. **Things to Do takes traveler photos too**, to show what's inside a place and its favourite spots.
   The prompt: "Help other travelers see what's inside: add your photo." The same proof as dish photos
   applies (GPS at the place, or the photo's own location tag). The place is the subject, not people.
3. **Sharing memory photos to a place, to save taps:** after adding memory photos to a stamp, the user
   is offered "Share some of these on <place>'s page to help other travelers?" with per-photo
   checkboxes, none ticked by default (private by default). Shared photos show without the user's
   name. The user can delete any shared photo at any time, from the photo or from a "My shared photos"
   list. Deleting the stamp or the account removes them.
All of these run through gbModeratePhoto (fail-closed) and follow the teens & minors plan (in progress).

**Reactions & guestbook (founder ask, 2026-09-30): mockup delivered, build awaits a yes.**
The Blotter — BUILT + DEPLOYED 2026-09-30 (e282fb6; founder said yes to mockup v3
https://claude.ai/artifact/XJgSMBnYPWJYNrUbwj82db). Ships to devices with the next OTA. Reactions are STAMPS pressed on the blotter around a
shared page, never inside the booklet — five core: WOW (our OWN engraved star-eyed face;
never Apple's emoji artwork — characters in text are fine, Apple's images are copyrighted
and render differently on Android) · TAKE ME · BEEN HERE, LOVED IT (footprints + heart) ·
I WANNA GO (renamed from SOMEDAY; still adds the place to the reactor's On the Horizon) ·
MORE PICS, PLEASE (camera — tells the owner what friends want next). Plus one CONTEXTUAL:
YUMMY! appears only when food is the star — signal 1: photo sits under a restaurant/café/
bakery stamp; signal 2: one extra question in the EXISTING vision-moderation call ("is
food the MAIN subject or background?"), unsure = no stamp. Comments = the Guestbook:
handwritten-style signatures, chronological, edit/peel your own; NEW: finger DOODLES post
as margin-size comment cards, tap to enlarge full-width, tap to collapse — same
fail-closed image moderation as postcards; comment-likes = CO-SIGNS (✍ tap to sign under
someone's words, tap again to lift your pen; tapping the count shows WHO signed — public
authorship, no anonymous applause, no ranking, guestbook stays chronological); the OWNER
can sweep any stamp, signature or doodle off their blotter.

Virtual Luggage v2 — BUILT + DEPLOYED 2026-09-30 (9d4f071), from the founder's ChatGPT
reference boards: six trunk styles (Classic default), five swipeable faces with a
pseudo-3D turn, stickers as a separate hand-placed layer (drag/pinch/rotate, per-face,
server-saved). Earned inventory: storied labels + city stickers + airport roundels.
FOUNDER TO DO: generate clean per-face renders (no stickers baked in) + upload to R2
stamp-art/luggage/<type>/<face>.webp — prompt kit in docs/TRUNK_RENDER_PROMPT.md.
Open decision: milestone unlocks for the five non-Classic trunks (all selectable today).

GLOBAL DESTINATIONS AUDIT (founder directive 2026-09-30, standing): every city's stamp
suggestions must match where tourists actually go. Finding: the atlas icon seed loaded
internationally (Paris has icon: rows) but NEVER carried US city icons — NYC/LA had
zero while their stamp art sits in R2; atlas-founder-manual.json holds only 23 exotic
leftovers. Pipeline: scripts/city-icons/ (seed CSV → idempotent SQL; insert-if-absent
by qid, promote scope if present). NYC + LA shipped first (founder's own must-have
lists; Hollywood Sign anchored at below-the-hill viewpoints). Sensing needs no code:
NearbyStampPrompt reads attractions/nearby (stampsOnly, 2km) so icons AND film spots
are sensed the moment rows exist with proper scope. BUILD ITEM (approved direction):
small-city fallback — when a town has no stampable icons, suggest the nearest big
city's top spots. DONE 2026-09-30, same day: the WORLD SEED is loaded — four parallel
research passes (Europe 339 · Asia-Pacific 294 · Americas 290 · Africa+MidEast 133,
zero validation rejects) merged into a 1,130-icon seed; loaded with indexed,
collision-proof idempotent SQL + per-name twin merge; parks split per kingdom at real
gates; rides demoted inside park fences; verified live across six continents
(Chureito Pagoda → Trocadéro → Sydney → Cape Town → Mexico City). KNOWN RESIDUE for a
later polish pass: accent/name-variant twins the exact-name merge can't see
(Musée/Musee d'Orsay, Kirstenbosch ×2) — needs a fuzzy-match pass, low priority. Privacy: public = any signed-in
traveler may press/sign; friends = mutuals; private = invisible (nothing to react to);
teens = accepted followers only. Same slim blotter under packet photos. Profile v2 SHIPPED
same day (4c587c3): trunk banner on TOP, traveler chips gone, About me + My website,
free-form unlimited favorites (founder removes their two via ✕), dreams → ON THE HORIZON.

FOUNDER DECISIONS — 2026-10-03 (evening), supersede anything older:
  - NO BOOKING anywhere in the app: no Viator, hotels, flights, packages, "vacation builder".
    Prices are shown only so travelers can plan a day and a budget. Worker refuses new
    bookings (410); the Nuitée webhook/cancel/booking/return routes stay for the one
    confirmed stay (Kawada Hotel, Dec 10–11).
  - Things to Do's card IS the page for an attraction. Stamp taps anywhere open it
    (/ThingsToDo?focus=<id>); the stamp pages (ActivityDetail) are deleted (old links redirect).
  - Every Things to Do attraction gives a typographic "I was here" stamp — GPS only, checked
    by the worker against Google's location; iconic places give their official stamp.
    (Supersedes "local spots never stamp" — they now stamp typographically, never with art.)
  - Guestbook on every attraction: kind prompts (tip, favorite part…); negative notes are
    held for the Admin Portal → Guestbook review (+ founder email); abuse is blocked.
  - Hotels are out of search.
  - Text scanner and price scanner removed from the app completely (late): pages, Home
    doors, worker routes (now 410) and their analytics; the camera-preview plugin is gone.
    The App Store description must drop "a camera scanner that translates signs and
    converts prices" before the resubmission.

AIRPORT STAMPS — ARRIVING / DEPARTING (founder, 2026-10-05), mockup awaiting a pick:
  https://claude.ai/artifact/8R54tb9J4zbR8QwPwdKFN5 — all six shapes both ways (word, plane
  nose down/up, navy vs red ink, dotted inner rule on departures) + the "Arriving / Departing /
  Not now" prompt. Open: ink by direction replaces ink by country; a round trip needs the
  airport prompt to come back on the way home.

VIRTUAL ITEMS (founder, 2026-10-05) — shipped v1: luggage + laptop + drink container +
  up to 6 travel-buddy pets on the profile. Monetization later: water-bottle/laptop brands
  pay to offer branded versions travelers can pick (never auto-applied). Per-breed pet art:
  generate with the stamp-art pipeline and upload to stamp-art/pets/<species>/<breed>/<pose>
  .webp — the app upgrades automatically; the generic chibi fallback ships meanwhile.

RESTAURANT OWNERS (founder idea, 2026-10-05) — under consideration:
  - Private feedback to the owner (never posted; screened; sender told it's private) — ~1 day.
  - Claim (verify via the owner's Google Business sign-in), burgundy "Owner verified" seal,
    owner tools paid $20–100/mo (favorite-dish report: top 3, "favorite of N"). Claude's
    advice: reading private feedback free once claimed (paying to read complaints reads as
    extortion; FTC 2024 review rule — say plainly that negative feedback isn't posted);
    charge for the tools; lawyer review of claim terms. Printable guestbook PDF optional
    (founder: skip if it's a lot of work).

STAMP ART — 2026-10-04 (founder):
  - All 1,000 places on the Top 1,000 list (docs/PASSPORT_ICON_LIST.md) have art on R2.
    Page: https://claude.ai/artifact/B8J6PntsJPetxLfwQ6SbYw
  - Six are PLAIN TYPOGRAPHIC until the owner gives permission ("so that we don't get in
    trouble"): Hollywood Sign, Walt Disney World, Graceland, Fenway Park, Dotonbori,
    Naoshima. Their art is kept at R2 archive/stamp-art/<slug>.png (not served) and in
    ~/Downloads/"GlobeSkimmers held stamp art (licence pending)"; to restore, copy back to
    stamp-art/<slug>.png.
  - Places of respect, DECIDED 2026-10-04 (list: src/lib/respectPlaces.js — add a site
    there to give it the same treatment):
    · Auschwitz-Birkenau (#586): the traveler gets the illustrated stamp, reads "This is a
      place of remembrance. At least 1.1 million people were murdered here…", and chooses
      Illustrated or Text only (the typographic stamp); changeable in the stamp's options.
    · Masjid al-Haram (#637) and Al-Masjid an-Nabawi (#638): keep their illustrations;
      stamping either pops up "This is not a place for sightseeing. It is a place of
      worship…" once.
  - Art ↔ place matching, 2026-10-04 (founder: "ensure the correct art matches their
    names"): every illustration reviewed against the attractions table — the app picks art
    by row, name and country (scripts/stamp-art/), so same-named places elsewhere never
    borrow it. scripts/stamp-art/d1-art-fixes.sql makes the missing places stampable and
    fixes mis-pinned rows — FOUNDER RUNS IT ONCE (see BUILD_TEST_CHECKLIST).
  - Art redo: founder redrew 33 on 2026-10-05 — all live; 28 right. ONE MORE TRY for 5:
    The Wave, Blyde River Canyon, Ciudad Perdida, Ise Grand Shrine, Somapura (+ Mount
    Koya's "CATALOG NUMBER" label). Briefs + copy button on the Stamp Art Toolbox page.
    Next round: add the slugs to a new dated REDRAWN list in src/lib/stampArt.js.
  - TO DO, after both stores are live (partnerships wait for that), ask permission:
    [ ] Hollywood Sign: Hollywood Chamber of Commerce licensing
        (hollywoodchamber.net/licensing-information)
    [ ] Walt Disney World: Disney (rides with the Disneyland pilot in NORTH_STAR §5b)
    [ ] Graceland: Elvis Presley Enterprises (Graceland's operator)
    [ ] Fenway Park: Boston Red Sox / Fenway Sports Group
    [ ] Dotonbori: Ezaki Glico (the Running Man sign), or redraw the canal without the sign
        (no permission needed)
    [ ] Naoshima: Yayoi Kusama's studio / Benesse Art Site Naoshima (the pumpkin), or redraw
        the island without the sculpture (no permission needed)

THE QUEUE — founder-agreed 2026-10-03 (build order; strike as shipped):
  [x] Finder photos phase 1 (match within 250 m, self-healing proxy, locked widths/names,
      owned-only enrich, restroom photos on load, lazy carousel) — live + verified
  [x] Airport trip notes: "what was this trip for?" on airport stamps — private by default,
      shareable later (founder 2026-10-03). Live 40c0be8: asked right after the arrival
      stamp, editable in the stamp sheet (airport + border), "Show on my shared passport"
      passes text moderation; the public booklet strips unshared notes server-side.
      Ships to phones with the next OTA.
  [x] Top 3 dishes, counted honestly: AI names the dishes, CODE counts mentions in the
      reviews we have ("in 4 of 5 recent reviews"); our own travelers' dish posts add
      "ordered by N travelers" (the founder's "mentioned 50 times" grows from our data)
      Live (prompt v13): "Mentioned in 3 of the 5 Google reviews we read" — a review counts
      only if the AI says it's about that dish AND its text names it (a true lower bound).
      Regex "Customer favorites" chips removed (they showed "Just As Expected"). The
      "ordered by N travelers" half ships with "Add your dish" (next item).
  [~] Option C phase 2: traveler photos on places (proof-gated: GPS or photo location),
      opt-in from stamp/postcard/guestbook photos, "Add your dish" on restaurants; cards
      prefer traveler photo > Wikimedia > Google (compliant bridge, credited)
      DONE 2026-10-03: "Add your dish" on restaurant + café cards (api.place_dishes,
      /places/dishes*, /dish-photo/) — GPS ≤150 m or photo location, photo review with
      food/drink as subject, anonymous, "Ordered by N travelers". NOT YET: opt-in from
      stamp/postcard/guestbook photos; card hero preferring traveler photos (needs a
      batch summary endpoint); IP-country check on dish GPS (stamps have it).
  [x] Stamp pages (founder 2026-10-03): every recommended stamp opens ONE attraction page
      (ActivityDetail — Things to Do has no standalone pages, only an in-list pop-up):
      verified tickets by audience + discounts + parking with prices (/attractions/visit-info,
      code-checked against the fetched official pages, 30-day cache), the Things to Do AI
      panel (stamp id → Google twin, all 21 LA stamps match), GPS-only stamp re-checked by
      the worker. SUPERSEDED the same evening: the stamp pages are gone and every
      attraction opens its Things to Do card (founder, re-confirmed 2026-10-03 late: "the
      things to do page replaces all of the stamps page — so goes for all attractions").
  [ ] City Board: postcards TO a city, proof-gated, Blotter rails, "Postcards from here"
  [ ] P2: stampable door from finder cards, Perfect Day door, NAV_CLEARANCE, CLAUDE.md truths
  [ ] Landing page messaging → North Star positioning ("I was there"; places/moments/memories)
  [ ] Investor metrics: referral links on share cards (share-generated installs), D7/D30
  [ ] Events v1 at LA venues — Dodger Stadium first (generic stamps, no team marks)
  [ ] Living postcards: silent 3–6 s loops, frames moderated (audio can't be moderated)
  [ ] After launch: the traveler marketing push (founder: "massively advertise")
  Fundraising sequence (agreed): Apple approval → launch → 2–4 wks metrics + Events v1 →
  60–90 days → pitch Elysian Park + Courtside; YC in parallel. See NORTH_STAR §6b.

THE LIST — before the Apple resubmission (founder: "build first, then submit"):
  [x] Remove AdMob everywhere (build 10)
  [x] Reviewer account replays onboarding each launch
  [x] Airport stamps: city/country/date full ink
  [x] Luggage: all six trunks photoreal (R2), BOTTOM face added, finger-follow turning
  [x] Profile banner = the ACTIVE trunk's real front + placed stickers (cartoon gone)
  [x] Collection loop: fill a trunk (12 stickers) to unlock the next; in-use trunks grandfathered
  [x] 1.0.3 (11) archived + uploaded by Claude from the CLI (2026-10-02 23:56): store-signed
      entitlements verified (no age-range), Release build cold-launched twice on the sim
      with zero crash reports; build 10 superseded (ITMS-90683 Always-location string +
      outdated purpose strings fixed in 11). TestFlight skipped (not required).
  [ ] FOUNDER: version page → build 11 (not 10)
  [ ] FOUNDER: TestFlight build 10 on the iPhone — launch twice (not required by
      Apple, but the only way to run the exact store-signed binary after a 2.1)
  [ ] FOUNDER: version page → build 10, description last line → "Free to use.",
      App Privacy: drop any v1 advertising/device-ID declarations
  [ ] FOUNDER: reply in thread (crash note) → Resubmit
  After approval: npm run ota keeps working; D-U-N-S wait continues for Play.

SHIPPED 2026-10-02 (evening, both on main; app side reaches phones on the NEXT
ota/native build — the worker side is live now):
  [x] Verified-only stamps + attraction facts page + guestbook doodles (ec962a8)
  [x] Luggage: swipe capture zone fixed (turning works from the lower half) + vertical invert (ee48f5b)
  [x] Usernames: HANDLE_HELD (family names claimable only by their email — maiza seeded;
      WAITING ON FOUNDER: sibling handle+email pairs, one line each in cloudflare-worker-v7.12.js)
  [x] Taken username → up to 3 available suggestions, tap-to-fill chips in Settings
  [x] Birthday ask: warm dismissible card on Passport at 2+ stamps (MM-DD + year if gate unset,
      45-day snooze, gone once saved); Admin Analytics now shows the age mix
  [ ] FOUNDER run-once (D1 attraction facts columns):
      npx wrangler d1 execute globeskimmers-attractions --file=scripts/city-icons/data/add_attraction_facts.sql --remote
  [x] North Star captured (2026-10-02 eve): founder shared the ChatGPT strategy
      conversation → docs/NORTH_STAR.md (distilled register: brand language system,
      KEEP GlobeSkimmers, six monetization layers, luggage/park/event lanes, moat,
      guardrails) + raw transcript at docs/reference/chatgpt-northstar-transcript-2026-10-02.md.
      Read NORTH_STAR.md before any monetization/brand/partnership work.
  Data follow-up (Claude): seed ticket_price/ticket_url/parking_text/website for top attractions.

ADS REMOVED ENTIRELY (founder, 2026-10-02): AdMob is out of the app, the configs,
the copy and the privacy policy. iOS build 10 / Android versionCode 10 carry it.
Store flips change accordingly: ASC App Privacy drops advertising identifiers;
future Play answers: contains ads = NO. Apple timeline: build 8 rejected 2.1
(launch crash — suspect: the new declared-age-range entitlement, unreproducible
in any local config; sim boots clean twice incl. OTA handoff); build 9 stripped
the entitlement; build 10 = 9 + ad removal + reviewer-onboarding replay + full-ink
airport text. Resubmission rides build 10 after a TestFlight double-launch check.

STORES — 2026-10-06, pre-dawn. APPLE: build 8's 2.1 launch crash had TWO causes,
both fixed and verified: the Declared Age Range entitlement (removed; entitlements
now empty) and a strong link to the iOS 26-only DeclaredAgeRange framework on an
iOS 15+ app (now -weak_framework, proven LC_LOAD_WEAK_DYLIB in the binary; fresh-
install cold launch verified on the founder's physical iPhone on iOS 18 AND the
iOS 27 simulator). 1.0.3 (build 12) uploaded, attached to the rejected submission,
both fix notes posted. LAST STEP: the founder clicks RESUBMIT (status must flip
from "Ready for Review" to "Waiting for Review" — unconfirmed at time of writing).
GOOGLE PLAY: the D-U-N-S/org fork is DEAD — a personal account already exists with
the app in Closed testing (Alpha, release 4 = 1.0.2 from Jul 4, 9 installed).
Android developer verification: complete (package registered, identity green).
The July upload key is NOT on this Mac — tonight's rebuild was refused (wrong key),
so an UPLOAD KEY RESET was requested 2026-10-06 (~1-2 business days): new keystore
android/upload-2026.keystore, alias `upload`, password in the founder's manager as
"Globeskimmers Play upload keystore 2026"; the .pem from it is the pending new
upload cert. android/keystore.properties scaffolded — founder still pastes the
password in (then Gradle auto-signs; no wizard). WHEN THE RESET EMAIL LANDS:
rebuild the aab (auto-signed), upload to Closed testing with the pivot release
notes, then check Dashboard's production card (founder believes the 12-tester /
14-day gate was already completed once — verify there; it never re-runs once met).
Also pending: founder runs the two d1 commands importing the 10,873-place global
tourist seed (scripts/city-icons/data/load_global_tourist_seed.sql + the Santa
Monica fix file).

**Store first (founder, 2026-09-30): partnerships are SKIPPED until the whole app is
finished and deployed to BOTH stores.** The Georgia Aquarium pitch and every outreach item
waits. Build focus: close every remaining OTA-able item so the founder's single native
session (docs/NATIVE_BUILD_CHECKLIST.md) ships the finished product with no follow-up.

**"BUILD ALL" (founder, 2026-09-29 late): the queue below is greenlit end-to-end.** Slices
1–4 shipped the same night (onboarding v2 + explainer, Home passport hero, hero-stamp share
renderer + lying-S strips + denser booklet, Social P0 handles/two-question claim/blocks —
migration applied, worker live). Next: Social P1 (native build + store questionnaire), the
consent page + birthday stamp, P2 follow/feed, albums, then postcards & stamp lanes.

**The new build queue (founder, 2026-09-29):**
1. Passport top priority: Stamps Near You with a first-run explainer (the Atlanta story:
   the stamps ARE the top tourist destinations); friend tagging → the tagged friend is
   offered the stamp; per-destination photo albums; public/private passports, following,
   traveler profiles. Architecture first, then slices.
2. Stamp art: every major nature landmark gets real art (Stone Mountain class); licensed
   partner art (Disney, aquariums) needs permission — partnership playbook in research.
3. Monetization research: what to ask attractions for (discounts for stampers, data
   reports, per-stamp fees), how comparable products partner, discreet competitor scan.
4. Stamp sizing: revisit one-stamp-per-page vs smaller stamps + a dedicated share render.
5. Practical info on stamp destinations: entrance price and parking cost (the Georgia
   Aquarium was ~$60/person + $30 parking — the founder wanted to know).
6. Home + Onboarding restructure for the passport-first app (founder, 2026-09-29): audit
   both, passport hero on Home, onboarding that teaches the passport in ≤3 screens.
7. Subtle, legal demographics with an explicit privacy promise (founder, 2026-09-29):
   every question doubles as a delight feature (birthday → birthday stamp, dream
   destinations → wishlist); first-party data now so travel-adjacent ads can be a future
   revenue line; minors never monetized. Near-term bar the founder set: make 10–500
   people extremely happy; the stamps must be beautiful.

## Build queue, in order (PRE-PIVOT — kept for history; hotel items are shelved)

**Hotel lane, agreed 2026-09-22 — runs now, while item 1 waits on the founder's answers.**
In this order: (a) **booking emails** from GlobeSkimmers via Resend (confirmation, cancellation,
the hotel's own confirmation number when it arrives later) — Nuitée sends none; From
bookings@globeskimmers.io, replies to founder@, a copy to founder@; never card digits; refund
timing stated as "typically 5–10 business days, depending on your bank". (b) **Amenity chips**
in Find a hotel: pool, beachfront/private beach, pets allowed, spa, family rooms, wheelchair
accessible, plus 4★+ and 8+ guest rating. (c) **Board chips**: half board, full board,
all-inclusive (all meals plus drinks and snacks). (d) **Cancel a non-refundable stay with the
penalty shown** — founder, 2026-09-22: "honesty is good". Booking.com's practice: allow it, state
the charge first. The app shows "Cancel anyway — no refund; you'll still be charged X" and an
explicit confirm; an unknown deadline still blocks. (e) **Hotel-type chips** (resort, apartment,
hostel) after a one-off pull of Nuitée's type list. (f) **More than one room** per booking
(fixes a latent price bug first: a two-room offer would show one room's price).
(g) **Hotel and room photos** — founder, 2026-09-26: "all we need is for users to be able to view
room and hotel pictures … from the results, enlarge, scroll right and left, collapse". Built the
same day (results-card lightbox, "N hotel photos" in the booking sheet, room thumbnails in the room
picker); ships with the next push + OTA. Photos come only from the hotel's supplier; a room with no
picture shows none.

**Passport lane, founder asks 2026-09-26/27 (after the Georgia Aquarium stamp).** Built the same
day, awaiting push + OTA + a native build: the booklet's Share button (branded image with
Globeskimmers + "My Virtual Passport", preview, share sheet — the old flow silently failed);
opening the Passport senses the attraction footprint or airport you are in and offers the stamp
(several → pick one or close); tapping a stamp opens its options (add memory photos now or later,
view them full screen with swipe and ×, delete a photo, solo page / shared page, delete the
stamp, close). Solo pages need the passport_stamp_layout migration applied.
**Next in this lane — movie filming-location stamps (founder, 2026-09-27).** Spots people visit
*because of a film* (not landmarks already in the top spots — no Eiffel Tower). Stamp copy: "I was
here!" · date · spot · city, country · "The scene from <Film> (<Year>)" · one line on what happened
· "<Actor> as <Role>" ×2, plus a short brag line for the shared image ("Filmed here: <Film>
(<Year>)"). The traveler's own photo leads: one photo open at a time, the stamp pressed at the top
or the bottom so it never covers the iconic view, a second photo as a thumbnail; move and delete
as for every stamp. **Brief (research 2026-09-27, all counts live from Wikidata):**
- Data: Wikidata "filming location" (P915, CC0) is the only worldwide open source with
  coordinates — 23,449 films, 7,830 locations with coordinates, but mostly cities; the spot-level
  set for famous films (≥40 Wikipedia editions) is **816 spots across 437 films**, skewed US/UK
  (223/203; Asia, Africa, Latin America nearly empty). Several of the founder's own examples are
  missing or city-level there (Rocky Steps, Café des 2 Moulins, Maya Bay, the Dubrovnik stairs),
  so the seed is Wikidata **plus** hand-added spots. Fame = Wikipedia editions of the film ×
  Wikipedia pageviews of the spot (free). Cast and roles from Wikidata (roles present on the
  leads of most famous films); gaps filled from the film's Wikipedia credits in a review sheet.
  TMDB would fill roles automatically but needs a written commercial agreement; IMDb data is
  non-commercial only; movie-locations.com / Atlas of Wonders are read-only cross-checks.
- Legal: titles, years, actor and character names are facts (nominative use — plain text, no
  studio logos, never "official"); **stills and posters never** (copyright, and TMDB grants no
  image rights). Photos = the traveler's own; a Wikimedia Commons photo of the place, credited,
  may preview an unearned stamp.
- Build: a `film_spots` table (D1) keyed to owned attractions (kind `scene`, footprint per spot:
  stairs ~60 m, beach ~300 m) so the nearby prompt, Stamps near you and "I was here" work
  unchanged; a movie layout of the typographic stamp; the photo-first page (automatic top/bottom
  placement by which third of the photo is emptier, manual override in the stamp options); the
  curation sheet. ≈ 8 working days after the seed: pipeline + curation 3, worker/D1 1, stamp +
  page 3, QA 1.
- **Decisions for the founder (defaults in bold):** seed size **400** (300–500, ceiling 800);
  famous TV series included (**yes** — Game of Thrones, Breaking Bad); UNESCO-grade places that
  already carry a top-spot stamp (Skellig Michael, Aït Benhaddou) **stay top-spot stamps** with a
  film line added, not duplicated; TMDB commercial agreement **apply in parallel, don't wait**;
  stamp placement **automatic with manual override**. "Go with the defaults" starts the seed.
  **Mockup 2026-09-28:** https://claude.ai/artifact/XBYyx5YZvfGfA8nxsFU7gs — the "scene" stamp
  (film strip top and bottom, ★ FILMED HERE ★, the place in solid ink, FILM · YEAR, city · country
  · date, solid red "I was here!"), the photo-first page (stamp touches only the photo's edge,
  below or above; second photo as a tap-to-swap thumbnail; scene line and the two leads under
  it), Story and carousel with the film line, and the to-do list (founder: the defaults, design
  approval, optional TMDB application, a ~40-spot review, one data-load command + OTA; Claude:
  ~8 working days). **2026-09-28: founder said "go with the defaults" and approved the design
  ("beautiful work"). Built: slices 1–3 (data plumbing, Scene stamp, "Filmed here" surfaces;
  82f645a) and slice 4 (photo-first page with auto/above/below placement, film line on share
  photo slides). Seed in (400 spots). Waiting on: the founder's 40-spot review
  (https://claude.ai/artifact/3imzpvM5UHGArxyLvni2id), Claude's scene/cast pass, then two D1
  commands + `npm run ota`.**
**Share destinations + counts (founder, 2026-09-28):** share images sized for Instagram,
Facebook, TikTok, Snapchat and X, story and post, every component inside each platform's safe
area, text sized to Instagram's current look; also send by Facebook, WhatsApp, Messages and
Instagram message. Counts per month: stamped vs shared per platform, and story vs post vs
message, stored and shown to admins — **built and live 2026-09-28** (Admin Analytics table;
platform names on iPhone need the store build). Platform presets: research on current sizes and
safe zones running, then the preview gets a "where" picker. Film scenes are sensed on Passport
open like any stampable place (they join the owned attractions data).
**Tabled 2026-09-28 — "who you were with" bubbles** (founder: "table the idea, hold the build"):
small circles on a stamp with each friend's face, or first name + last initial; tap to see who
you were there with. Only friends who accepted the tag appear. Data exists today: passport_tags
(from_user_id, to_user_id, status accepted) on the tagger's side, passport_stamps.tagged_by on
the friend's. Tags today copy the place and visit date only — the friend's stamp is self-verified
and starts with no photos; they add their own. Needs profile photos before faces can show.
1. **New phone Home, built to the Home canvas** (G115). Founder, 2026-09-14: "first is the new home."
   Canvas: https://claude.ai/code/artifact/06c2973f-3e2e-47d2-a4c1-b1a7510706ec
   - Three states: I'm here at home, I'm here on a trip, Plan it. The mode picks itself; "on a trip" means away with a stay booked, not a third mode.
   - A collapsed Your-trip card (at most 4 rows by start time, read-only expand, See all opens My Trips), a services directory, one photo row (Stamps near your stay), and Step-free / Accessible chips that read only Google or LiteAPI data.
   - Hold "Be my guide" until a real multi-day planner exists; no coming-soon doors. Log home_mode, home_door_tap, service_chip_tap, guide_start. Keep the flag badge. The tablet Home stays tabled (G108).
   - **Founder direction, 2026-09-20 (supersedes the canvas where they differ):** Home is too
     cluttered. Make it simple like the iPhone, organized, not everything in one place, and
     built for a first-time user who may be random, exploring, in another country, or booking.
     Keep: nearby services, events (thoughtfully organized), Stamps near your stay, Dream and
     plan, Places to dream about. Remove: Worth the drive, Trips and escapes. Move off Home:
     Near you now, Around the city today, In the city recommendations. Your trip lives only in
     the Your Trip page. Home gets a smart search bar that interviews people about what they
     need, a Nearby services button, and probably an Explore button. Claude audits everything
     first, then proposes. Navan comparison requested the same day.
   - **Slice 0 shipped 2026-09-20** (0655a8e + 9a324f0, update 1.0.2609210442): Worth the drive, Trips and escapes, the spot rows, the Your trip zone and the Perfect Day card left Home; the stay setter and saved items moved to My Trip.
   - **Proposal delivered 2026-09-21:** https://claude.ai/code/artifact/cd56623a-c57f-42a2-a291-36541dace4cd — one bar that asks (five questions at most), two doors (Nearby services = the existing sheet retitled and mode-ordered; Explore = a thin new page for the moved rows), four blocks (Build a full trip, Places to dream about, Stamps near your stay, Events compact). Eight slices, none touching the worker; slices 1 to 3 about six working days. **Waiting on the founder's 18 answers** (each has a recommended default; “go with the defaults” starts slices 1 to 3). Built by the home-simplify workflow (wf_beff322a-5e6): 4 research agents, 3 designs, 2 judges, 2 writers, 3 skeptics; the skeptics' corrections are applied on the page.
   - Earlier status, kept for the record: plan drafted against the canvas. Reviewers found blockers, so **revise before writing code**: compute "away" from the stay itself (keyed on locationMode, the mode flips when "Around my hotel" switches to navigate); every slice must ship on its own (no empty Plan it toggle); keep DestinationStrip; keep a way to set and clear the primary stay; don't gate the body on bookings loading; the Your-trip card drops past stays.
2. **My Trips Ledger A** (G116): one record per booking (trip_items), Add a booking (form plus paste), a prompt when the traveler returns from a partner site, per-partner manage links, hotel phone. Spec: https://claude.ai/code/artifact/50256292-130d-4c34-ab35-cf2436dad91e. Then Ledger B (G118): on-trip Home reads the ledger, trip grouping and timeline, forward-your-email. Later: calendar export and the what's-missing nudge (N6).
3. **Mobility profile** (G119 with N2). Label **"Mobility needs"**, awaiting the founder's OK (G110). Helper: "Wheelchair, mobility scooter, walker, limited walking, or help with transfers." Choices: None · Walks short distances, avoids stairs · Uses a cane or walker · Uses a manual wheelchair · Uses a power wheelchair · Uses a mobility scooter. A separate "Needs help with transfers" checkbox and a caregiver toggle, "I'm traveling as a caregiver or companion." Avoid special needs, handicapped, wheelchair-bound, differently abled. "PWD" only in Philippines tips and as a search synonym. Same wave: accessible-hotel rung, child ages, two rooms, Ask-the-hotel email. Then tours that tell the truth (G120, N3), the step-free chip and briefs (N4), the accessible van concierge (N5). Brief: Car-to-Door, https://claude.ai/code/artifact/0b957900-b0e4-44d0-9f01-09d0c1a935c3
4. **Flights inside Smart Packages, test mode first** (N11). Founder spec, 2026-09-14:
   - Round trip timed to land in time to check in and rest; nonstop first.
   - Two checked bags included; seat selection; economy or business.
   - Travelers pay up front; GlobeSkimmers never fronts a fare ("I cannot cover the flights").
   - Proposed, **awaiting founder OK (N9)**: Duffel with card payments, where the airline is merchant of record and no markup is allowed ($3 per order + 1% + $2 per paid bag or seat). Flights sell at cost and the hotel commission covers the fees.
5. **Ground leg in packages** (N12): an airport transfer, or a rental car only where a car makes sense, or a driver with a van for one or several days, sized to the party (two or three vans for families), rated operators only. Today's partners: Welcome Pickups, Discover Cars, Viator private drivers (link-outs).
6. **Real flight booking**: after Duffel approves card payments and the Nuitée commission is set (G11).
7. **Payments** (G17, G18): travelers add their own payment methods with a **default and a backup card**; **Apple Pay** to pay whole trips; **Klarna** (the Stripe test lane is built). Charging whole trips ourselves needs a float, a supplier credit line, or supplier-side installments first, so it stays deferred under the zero-float rule. Needs an Apple Merchant ID and pay.globeskimmers.io (G19).
8. **Best time to go, from real weather records** (N13): rank every month (best, second, third) with the reasons in numbers from 10-year averages; label hot or rainy months with what to expect, never "avoid"; keep weather and price as separate facts. Tested on Manila with 2015–2024 records: best Jan–Feb, hottest Apr–May, rainy Jun–Oct. Needs a weather source licensed for commercial use (N10).
9. **Honest flight prices** (N14): say "Lowest fare seen this week", never "cheapest month". Start recording flight prices daily per route so "usually lowest in …" becomes true after a year.

Suggested by Claude, not yet agreed: a "See all hotels" link from a package into Find a Hotel with the same dates.

## Growth audiences (founder, 2026-10-18) — feed the growth plan once privacy ships

The founder wants to reach: **Filipinos who love to travel and post on social media**; **American missionaries,
military (and their families) and Americans who travel**; travelers who post events — **people who came to the US
for the 2026 World Cup**; those who will **explore the US for the LA 2028 Olympics**; **Europeans who love to
travel**; **tech-savvy digital nomads**; **frequent flyers**. The 2026-10-13 growth plan
(https://claude.ai/artifact/3mFy6c8s3p2Vqbn3p8K6xn) still holds in shape (count honestly → share links that land →
alerts → Stamp Desk → Your 2026 in Stamps); it is to be updated with these audiences AFTER the privacy
hardening (founder: privacy first, 2026-10-18 — share previews must never show a photo its owner thinks private).
Privacy decisions the same day: a private passport takes your photos off City Boards; members whose stamps became
🌍 Everyone in the 2026-10-15 backfill get a one-time, kind privacy check-up (no silent change).

**Growth plan updated 2026-10-18 (same artifact, version 3)** — privacy shipped (main b1071c6; founder's OTA the same
evening). Starting point: **~4 daily / ~7 monthly users** (founder, 2026-10-18; confirm once Admin counts people).
Verdict: the 10-13 plan still holds in order; changes: Android live on Play (88% of Philippine phones are Android),
Upload photos (back to 2021-01-01) is the first-five-minutes promise — "Turn your trip photos into passport stamps".
Suggested, awaiting the founder (section 11, decisions 1–7): **beachhead = Filipino travelers** (with Asia-bound
travelers and frequent flyers alongside); a Facebook Page + Reels beside TikTok/Instagram; app in English, Taglish
captions; **the Founding 100 by hand by 2026-11-30**; print-on-demand quotes for a **printed passport book** in
December; no FIFA/Olympic/LA28/Disney marks; ticket commissions stay off (no-booking rule) until ~5K MAU.
**Baseline measured 2026-10-18 (Supabase, founder ran the query):** 80 accounts · 6 ever stamped · 6 stamped in the
last 30 days (incl. the founder and the @appreview demo). 74 of 80 signed up and never placed a stamp — the
activation gap is the first problem, before any marketing. D1 events the same day: ~20 people opened the app in 30
days, 49 stamps (21 on 10-18, 12 on 10-15 — test days). Target in the growth plan: ≥40% of new accounts stamp within
7 days.
Money path (section 4): keepsakes first (book, cosmetic extras) → sponsors at ~5–25K MAU (Asian tourism boards
courting Filipino travelers, luggage partners, a city's own board, the Burgundy Seal) → event seasons and a
Disneyland Resort pilot at ~25–100K → the park rate card's dream tiers at 100–250K+. New 90 days: 2026-10-19 to
2027-01-17 (section 10).

**Growth check-in, 2026-10-20 (founder: "continue our plans to reach our goal of 100,000 daily users"):** the plan's
Claude-side items for weeks 1–3 are built and live (campaign token, heard-from, funnel, /p/ previews, stamp-earned
share card, first-session passport gate) plus alerts, telegrams, the cleaner Mailbox. Measured blockers:
(1) **alerts reach no phone** — D1 `push_outcome` shows every postcard/telegram/follow alert since the trace went in
had `phones: 0`: nobody runs a native build with the push plugin yet → submit iOS 1.0.5 (15) and Play 1.0.9 (12) now;
(2) the founder's own new-member alerts are dropped — ntfy 429 (rate limit) 47× and 522 9× in 7 days;
(3) the founder's doors are not open yet (Facebook Page, Founding 100 list, wave 1 messages);
(4) Claude's screenshot runs log page views from the @appreview demo through the live /log-event — check Admin
leaves the demo, reviewer and admin accounts out (plan week 1).
Stamp-art coverage for the beachhead (week 2 task): every destination has stampable places (Japan 2,800 rows · 434
marquee; Philippines 1,984 · 93; Korea 1,977; Taiwan 934; Hong Kong 172; Singapore 162); illustrated art is thin where
Filipinos go most — Hong Kong 2, Macau 0, Singapore 5, Taiwan 6. Gaps to draw: Victoria Peak, Star Ferry, Avenue of
Stars (HK); Ruins of St. Paul's, Senado Square (Macau); Jewel Changi, Chinatown, Clarke Quay (SG); National Palace
Museum, Chiang Kai-shek Memorial Hall, Shilin Night Market, Yehliu Geopark (TW); Dotonbori, Nara Park (JP);
Myeongdong, Haeundae Beach (KR); Rizal Park, Magellan's Cross, Burnham Park (PH). No Disney/Universal marks.

**2026-10-20, founder:** the Facebook Page is live ("GlobeSkimmers", first post pinned). **The Founding 100 is on hold**
("i'm passing on Founding 100. but ill give it a shot later") — the plan's week-1–3 personal invites wait; growth runs on
the Stamp Desk Reels (docs/growth/stamp-desk-wave-1.md) and the Page for now, measured by Admin's funnel and the
src codes (fb, ig, tiktok). Revisit when the founder is ready; the invite message is drafted (src=friend).

## Alerts outside the app (push) — founder asks, 2026-10-19

Asked while reviewing the Mailbox: a postcard's recipient gets a lock-screen / banner alert; the alert
may preview the postcard's words (the phone's own preview setting decides); tapping it opens THAT
postcard; ten new postcards collapse into one alert; also alerts for a follow request, a comment on
one of their photos, a guestbook signature on their passport, and — opt-in in Settings — "someone in
my inner circle stamped a place". Plus place-triggered nudges: at a border crossing, inside an
airport / after landing, at one of the ~1,000 icons, at a filming spot ("You're at one of the 1,000
most iconic places — stamp it to collect the memory?").

Claude's answer the same day: the social alerts are the growth plan's build 1.0.6 (Engine 2) and
need no new decision — the rules already agreed: ask for permission in context (after a first
postcard or follow), postcards / reactions / requests / signatures at once, a friend's stamp only from
mutual friends and only as a daily digest or 6+ hours later (never where someone is right now), a
switch per kind in Settings, a weekly cap, quiet hours, nothing to teens 21:00–07:00 and no social
alerts to teens at all. Founder one-time setup: an APNs key (.p8) from the Apple Developer portal and
a Firebase project (google-services.json) for Android, then `npx wrangler secret put` for each.
**Built 2026-10-19 (build 1.0.6 = iOS 1.0.5 (15) / Android 1.0.9 (12)):** the worker sends through APNs
(ES256 from the founder's .p8, Key ID K792MFVWCV, Team 6C6X2RV7CC) and FCM v1 (the Firebase project
`globeskimmers`); one gate (`pushNotify`) with the agreed rules; Settings → Alerts; a tapped alert opens its
screen. **Founder steps left:** (1) store the two secrets — `npx wrangler secret put APNS_KEY_P8 <
~/Desktop/push-keys/AuthKey_K792MFVWCV.p8` and `npx wrangler secret put FCM_SERVICE_ACCOUNT <
~/Desktop/push-keys/globeskimmers-firebase-adminsdk-fbsvc-0c83c38c35.json`; (2) push; (3) Xcode: archive
1.0.5 (15) → TestFlight → Settings → Alerts → Turn on, then Admin's /push/test (or a postcard from another
account) to see the first knock; submit to both stores with the Android bundle (`cd android && ./gradlew
bundleRelease`). The Push Notifications capability on the App ID is ticked in the Developer portal; Xcode's
automatic signing adds it to the profile at the archive.
**2026-10-19 later:** the founder's first real alert (a postcard reply, 8:31 PT) reached the gate but no phone:
the founder's phone had never registered (Apple accepts our key; checked with a dummy token). Built: a trace of
every alert in D1 (`push_outcome` / `push_held`) and Settings → Alerts → **Send a test** for every adult, which
signs the phone up again first. After the push + OTA: tap Send a test on the founder's phone.

**Previews — decided 2026-10-19:** no alert shows anyone's words (postcards, comments, telegrams), on the lock screen
or in a banner. Founder: telegrams stay in-app only while we're new ("telegrams integrity and signature functioning
style stays intact while we are just starting"); "in a few months when we get popularity" an opt-in telegram preview
may be OK. Claude's take, same day: keep postcards and comments wordless too for now (delivery is the growth problem,
not wording; an opt-in barely moves it; on-by-default breaks the "Sealed" promise); revisit later — if postcard
alerts seem to under-open, test an opt-in preview for postcards first, telegrams last if ever. (A count of alert
taps was offered; the founder doesn't need it.) **Reminder ~2027-01-15: re-decide previews.**

Place-triggered nudges are a separate, later decision: they need "Always" location on iPhone and
background location on Android (a Play declaration form + prominent disclosure), geofences for the
20 nearest icons refreshed as the member moves, a privacy-policy line, and never for teens. Airport
and border nudges can come first through significant-change location, which is cheaper on battery.

## Telegrams — founder, 2026-10-19 (BUILT, awaiting push + OTA)

Words-only messages: three words max ("spike curiosity"), as many as you like, to one @username or as a reply
to a telegram or postcard; a full stop becomes STOP; the blank is a realistic telegram (tape strips, RECEIVED
stamp, TOLLS: extra words 4¢, ON THE HOUSE — nobody is ever charged). A postcard's Reply asks: a postcard back
(with a photo) or a telegram back (no photo). Rails: adults only, words checked, five a day to people who don't
follow you, twenty a minute. Details: docs/BUILD_TEST_CHECKLIST.md, 2026-10-19 "Telegrams".
Open ideas, not decided: a "Sent" list so the sender can see what they wired; telegrams on someone's page
("Send a telegram" beside "Send a postcard").

## Home, Mailbox, circle and events — founder, 2026-10-25 (DIRECTION AGREED, decisions open)

Audit + mockups: https://claude.ai/artifact/4kVDaRG9iqapxwWMtJDsH4. **Decision sheet (12 questions, tap to
answer; answers save in its db, collection `answers`, one doc per question id — read them with ArtifactData):
https://claude.ai/artifact/8ZfCYT9GturRuTk2b3J8rM** — it supersedes the D-ids on the audit page.
Why: two audiences. Travelers love stamping; friends at home don't travel much, so they come for
City Boards, to see where people are going, and for postcards and telegrams.

Decided by the founder:
- Home becomes swipeable pages: **tabs are tappable AND pages swipe left/right**. Round 3 (evening):
  **six tabs in two rows — Nearby · Stamps · Virtual Passport / My Circle · City Board · My Profile**
  ("My Circle", "City Board" are the founder's names; a tab just for the Virtual Passport; My Profile =
  today's Profile whole). Home reopens on the page used last.
- The **Virtual Passport tab holds the full-size book** ("I wanted to have presence"): the cover fills the
  tab, tap opens it in place. Closed book: a swipe changes tabs. Open book: a swipe turns pages (as today),
  a right swipe on page 1 closes it; tabs stay tappable throughout.
- City Board page keeps the **billboard** for the current city (founder: "sad that we lost" it) and a
  clear separation from **the rest of the world** (navy band below).
- The location pill with **Change** (current location / navigate elsewhere) is never lost: pinned on every page.
- **Events & festivals** join Nearby services for the location you're looking at (reverses the
  2026-09-29 removal, read-only; nothing sold in the app). Worker still has the Ticketmaster code
  (`/events/search` stubbed); festivals need a per-city calendar. Founder's list (same day): shows,
  games, festivals, choirs, orchestras, plays, kids' shows, free things, seasonal/holiday, farmers
  markets — "as organized and harmonious as page D". Mocked as nine kinds (Festivals · Fairs · Kids & families ·
  Music · Stage · Games · Free · Markets · Holidays), one blue-tab section each; Kids & families mixes dated
  activities with always-open family places (zoo, aquarium, children's museum) from our places DB.
  **Search is part of the events build** (founder asked 2026-10-25): an "events" intent in the rules + AI
  parser (concert, festival, fair, choir, orchestra, play, game, "what's on", "happening"), time words
  (today / tonight / this weekend / a date), names via Ticketmaster keyword + our festival calendar (a bare
  name checks events and places together), free + kids/family handling, "what's happening today in town"
  → Events at Today; the same in the Things to Do / Events boxes; founder's queries added to search-eval.
  Today none of this exists (no events category in searchPlan.js or PARSE_SEARCH_CATEGORIES). Sources: Ticketmaster (thin in
  PH), Google Places for markets, a public-holiday calendar, our own festival calendar per city.
- The Virtual Passport stays its own thing (bottom tab); Home only links to it.
- City Board = photos only. "Where my circle is" + following/followers + Just joined live on My Circle.
- **Just joined:** only the @username and the city they joined from, then Add to circle; nothing else of theirs.
- A friend's passport cover reads "<First name>’s Virtual Passport" (today the cover image itself
  says "My Virtual Passport"; fix = patch the words with a blank piece of the same cover + live text).
- Keep the sealed-telegram tap-to-open feeling. Keep the round-1 Sent folder and group-message designs.

Found 2026-10-25: there is no Sent view anywhere (rows keep sender_id; recipient deletes are soft, so
history exists). Group messages looked one-to-one because the composer defaults to "Separately"
(4 of 5 multi-recipient telegrams).

Open (D-ids in the artifact): D1 six pages yes/no · D11 bottom bar keep or slim · D6 first page for new members · D7 tab style
T1/T2/T3 · D8 Just joined rules · D9 event ticket links · D2 Mailbox tabs Postcards/Telegrams/Sent/News ·
D3 senders see "Opened"? · D4 group by default · D5 Add friends fixes.
Proposed build order: group default → friend's cover → Sent → Mailbox tabs → swipeable Home → events → Just joined.

### ANSWERED 2026-10-25 (founder, decision sheet) — ALL SEVEN BUILT AND PUSHED the same day (main 92096f2 + the events sorting fix); phones get them with the next `npm run ota`

1. **Group messages:** with 2+ names "One group" is picked first (everyone sees the names); private copies one tap
   away. **Reply to sender OR reply to all** on group telegrams AND group postcards (changes the 10-24 "postcard
   replies go to the sender only" rule for group postcards).
2. **Sent folder.** Senders see **"Opened" on telegrams only**; postcards say Delivered.
3. **Mailbox tabs: Postcards · Telegrams · Sent · News**; the Postcard box page retires; sealed telegrams still tap open.
4. **Home: six pages, two rows of folder tabs** — Nearby · Stamps · Virtual Passport / **Arrivals** · City Board ·
   My Profile (the circle tab is named **Arrivals**; Just joined becomes "New arrivals"). New members open on
   **Stamps**. **Bottom bar stays as it is** (Passport/Profile open the same tabs; Settings unchanged). — **Superseded
   2026-10-31** by the navigation redesign (one bar, the stamp in the middle; see that section near the end).
5. **Adding friends:** labeled "+ Add friends", Follow on mail from someone new, people listed when Find people
   opens; the sheet also shows **Invite by text** and **Invite by email** plainly (both already exist since 10-24).
6. **Events & festivals:** nine kinds as mocked (Games = NFL/NBA/MLB/MLS/NHL/college from Ticketmaster); taps:
   official page + "Tickets on Ticketmaster". **Track every Tickets tap** (event, kind, city, state, country) with
   an admin view per day / week / month, per state and per country.
7. **Just joined (New arrivals):** as suggested — 14 days, home city else the joined-from city, on by default with
   a Settings switch, adults only (never minors), never blocked people. **Founder: remove the feed for everybody
   once there are many members.**

## Privacy made simple — founder, 2026-10-26 (ANSWERED + BUILT, commits on stamping-v2, not pushed)

After the 10-24 postcard leak (fixed 6bcbfd9) the founder found privacy confusing: a "private" passport still showed
stamps marked "Everyone"; the stamp sheet promised City Board photos a private passport never sends; three names for
people (inner circle / followers / your circle); five places to change things. Asked for two easy locations — Settings
and the passport/album/stamping pages — and "Friends and Followers".
Plan + mockups + 7 tap-to-answer choices (db collection `answers`, doc ids names, ceiling, levels, migrate, defaults,
places, confirm): https://claude.ai/artifact/UCfN3PpPuWSsx4h5EJBVsn
Proposal: four words everywhere (🔒 Only me · 🤝 Friends = mutual follow · 👥 Followers · 🌍 Everyone); the passport is
the ceiling (stamps and albums the same or more private); Settings → Privacy holds everything; quick switches on the
passport page, each stamp, each album, right after stamping; postcards and telegrams always private (no setting).
"Friends" is a generic word — fine to use; avoid Instagram's exact "Close Friends".
Done already (2026-10-26, 80b3a64): in Home's Virtual Passport tab a swipe inside the book is the book's.
**Founder's answers (2026-10-26):** 1 Friends and Followers · 2 yes, the passport is the ceiling · 3 four levels: Only
me · Friends · Followers · Everyone · 4 today's private passports become 🤝 Friends · 5 new members start at 🤝 Friends ·
6 switches in Settings, on the passport page, each stamp, each album, after stamping · 7 opening asks once, closing
works at once. Clarified: a follower who isn't a friend, on a Friends passport, sees only the card (name, photo,
@username) and can still send postcards and telegrams — no stamps, photos, map or luggage.
**Built:** worker ceiling (passport_shares.visibility = the audience, is_public kept = Everyone; every stamp/photo read
for others capped; albums via passport_stamps.photos_tier 'inner'|'me', off City Boards); app: one AudienceSheet,
chip on the passport page, greyed options + "Change your passport ›" on each stamp, "Its photos" per stamp, a chip
under every album envelope, "Who can see it · Change" after stamping, Settings → Privacy regrouped, "Inner circle" →
"Friends" everywhere visible. Push order: the migration first (20261026090000_privacy_ceiling.sql), then the worker +
app, then `npm run ota`.

## Video — founder decision 2026-10-30: R2, for affordability (research in `Claude outputs/video-uploads-research-2026-10-30.md`)

**Status 2026-10-30 evening:** the server half is live (main 697bac0: clips on City Boards, 20 s / 25 MB, poster + four
frames through the AI check, views and plays, the admin report committed). The phone half is BUILT and compiles on both
platforms, awaiting the founder's store builds: `VideoShrink` (ios/App/App/VideoShrinkPlugin.swift,
android/…/VideoShrinkPlugin.java — probe a clip's length, size, location and date; export the chosen seconds as 720p
H.264 MP4), the native gallery picker (`@capawesome/capacitor-file-picker`, on the Android allow-list), and the in-app
trimmer (`ClipTrimmer`: a clip over 20 s → slide to the 20 seconds you want). The web bundle only offers this road when
the plugin answers, so older installs keep the web picker (a clip must already be ≤ 20 s). Next: video postcards, then
stamp memories, then the profile album. Also 2026-10-30: the phone's share sheet (Photos / Google Photos / a drive →
Globeskimmers) gained a third door, **Upload to a City Board**, beside Get a stamp and Send as a postcard (an OTA, not a
store build — the share target already exists).

- **Where:** City Boards first, then stamp memories (a clip among the memory photos — and a clip from the camera roll
  can earn a stamp exactly as a photo does: same location and date data; the landmark check reads one frame), then the
  profile album (the same rows as memories).
- **Hosting: R2**, the bucket the photos already use — 1.5¢ per GB a month, nothing when people watch (≈ $2 a month in
  storage per 1,000 posting members after a year, plus ≈ $16 of AI checks). Not Cloudflare Stream ($5 per 1,000 minutes
  stored + $1 per 1,000 watched). The price of R2 is that the PHONE must compress and convert each clip before upload
  (iPhones record HEVC, which many Android browsers can't play): a native plugin, so this ships in a store build, not
  an OTA. Clips 3–30 seconds, 5 a day per member; playback is a plain `<video>` tag with a poster frame.
- **The check happens once, at upload** (four frames through the same AI door photos use), then Report and Block as the
  human backstop — never a re-judgement later. Minors: the photo rails apply unchanged.
- **Deletion:** a clip's file and its poster leave R2 when the clip, its stamp, its postcard or the account is deleted,
  exactly as photos do today — each delete handler removes the files, and the account purge sweeps every file under the
  member's own prefix (so `vid/<uid>/…`), rows or no rows. Nothing is kept.
- **Video postcards (founder, 2026-10-30 late):** a private postcard whose front is a clip — to one person or a group,
  the same addressing, privacy, stickers and comments as a photo postcard. The Mailbox row says "Video postcard from
  Léa"; the push says "Léa sent you a video postcard" (no preview, as ever); the card shows the poster frame with a
  play button and plays big in the lightbox. Telegrams stay words. Replies can be video too.
- **Store builds (founder, 2026-10-30: "willing to submit android builds without ota"):** the compression plugin needs a
  store build on BOTH platforms (iOS too — the plugin lives in the native app); the web bundle offers the video button
  only when the plugin is present, so older installs keep working.
- **Clip length:** one cap for every clip. Claude recommends **20 seconds** (a postcard is a greeting; ≈6 MB, uploads in
  seconds on roaming; viewers finish it; the cost table assumed it) — the founder asked "20 or 30?"; 30 stays one number
  away. Trimming in the app for longer footage.
- **Build order proposed:** the clip pipeline once (plugin → compress → poster + 4 frames → upload → the check → player),
  then video postcards, then City Boards, then stamp memories (a clip can earn a stamp), then the profile album.
- **Content rules for video (founder, 2026-10-30) — the same list for photos:** no animal cruelty (an animal hurt or
  killed; food isn't cruelty — lechon, a fish market are fine), no nudity or sexual content (a man with his shirt off at
  a beach, pool or game is fine; swimwear is fine), no drunkenness or glorified heavy drinking (a drink at dinner, a
  beer at a game stays fine), no prostitution or sexual services, no violence (fights, assault, blood, threats, weapons
  brandished), plus what photos already refuse: hate symbols, illegal drugs, private documents and screens, memes,
  ads and spam. Children: the photo rule applies (a recognizable child keeps a clip off public boards).
  **When the AI checks:** once, at upload — the poster frame plus four frames spread across the clip, through the same
  door as photos, before anyone sees it; again, all frames, the moment a clip is reported (it comes down if it fails,
  and the founder sees it in Admin); never a quiet re-judgement otherwise. Sound isn't checked at launch (a transcript
  check can be added later, cheaply); Report and Block cover it.
- **Children in photos and video (founder's question, 2026-10-30 — DECISION OPEN).** Today: a Contribute upload with
  a recognizable child (under ~16, posing or a clear face) is refused for the boards; a child small or far away in a
  crowd is fine. Passport memory photos pass the lighter 'memory' check, which has NO child flag — so a public
  passport's photo with a child CAN hang on a City Billboard today (gap found 2026-10-30). Claude's proposal, one
  rule for photos and clips: family memories with children are welcome in a member's own albums and may be shared
  up to **Friends & followers** (and in private postcards); on anything **public** — Everyone albums, City Boards and
  Billboards, share links — recognizable children stay off. Done per item: the check marks the child, the item is
  capped at Friends & followers automatically (the parent sees "kept for friends & followers — a child is
  recognizable"), and it never reaches a board. Closing the billboard gap = the memory check gains the child flag and
  such photos get `board_hidden` (they stay in the album). Awaiting the founder's call.
- **City Board uploads (founder, 2026-10-30): public.** Photos AND videos go up from the same door on every board page
  (Post to this board → Add photos) and from the Profile's Contribute album. **The file's own GPS decides the board**,
  even when the upload starts on another city's page — already how photos work (`handleBoardContribute`: EXIF →
  `bcPlaceAt` → `pcBoardOf`; the sheet reports the ones that went "elsewhere"); a file with no location is refused, so a
  board only ever shows what was taken there. Videos follow the same rule (the clip's location tag).

## Website (globeskimmers.io)

- Deployed 2026-09-14 (48e1c81, 1d1e3b0, a3cdab8) to the globeskimmers-site Worker. **Live on https://globeskimmers.io since 2026-09-21**: the founder attached globeskimmers.io and www in Cloudflare; pages, redirects, app-ads.txt and security headers verified on the real domain. Test addresses switched off (9d766af). www serves the same site; the platform rejects host redirects in _redirects, so a www→plain 301 would be a Cloudflare Redirect Rule if ever wanted.
- Redirects for old addresses and the security headers failed at first because the GitHub action installed Wrangler 3.90.0. Fixed 2026-09-20 by pinning Wrangler 4.131.2 (9412e93); verified live on the test address.
- Phone layout (founder request, 2026-09-14, live 2026-09-20): on phones the four sections become a menu under the logo (Inside the app, Virtual Passport, Partners & investors, Contact); the headline stacks so each teal phrase gets its own line; the App Store and Android badges are the same size; cards use a short color marker instead of a bent top edge.
- Copy decisions: headline "Find what you need abroad. Plan the whole trip from home." Hotels: "Two great hotels, side by side" (never "pick" or "rules"). Flights: "Flights aren't included yet. You book those separately." Quote: Helen Keller (the Jackie Chan line couldn't be verified). Always "Virtual Passport".
- Follow-ups (N15): real app screenshots after the new Home ships; update the flights lines in site/index.html when flights join packages; show the founder's real passport once shared; upload the updated privacy page to R2 after `npx wrangler login`.

## Waiting on the founder

- **Apple, 2026-10-12: reply to App Review to take the bug-fix approval.** Build 13 (1.0.3) was rejected again
  under Guideline 4 for the Sign in with Apple logo, but Apple marked it eligible for a "Bug Fix Submission": reply
  that the build includes bug fixes (the iPadOS launch crash fix) and ask them to approve it now; the Sign in with
  Apple fix then goes in the next update. Why the reviewer still saw the old logo: build 13's own screens predate
  the 2026-10-10 fix (3a73df2), and the over-the-air update only applies on a cold start that finishes the
  download within 8 seconds (`autoSplashscreenTimeout`), otherwise on the next launch. The next binary (build 14)
  must be built from code that has 3a73df2, so the fix is inside the app itself.

- **New look — APPROVED by the founder 2026-10-13** ("now this design is phenomenal … I say approve on
  this design"; "your circle" confirmed by the founder the same day: "yes on my circle"). Building it into the app
  on branch `new-look` (off stamping-v2); nothing ships until stamping-v2 has merged and the founder says
  go (OTA). **2026-10-14: built and integrated.** All slices S1–S19 are on `new-look`, with stamping-v2
  merged in (d642f95) and checked: the gates pass and iOS 27 launches on iPad and iPhone. Nothing is
  pushed. **Decided 2026-10-14: ship to everyone now**, without waiting for iOS 1.0.4 to leave review
  (founder: "ship to everyone now"). Order: push to main (deploys the worker; the four migrations for
  postcard keeps, profile cloth, city board and the home-city switch apply on their own about 20 seconds
  later, with no approval step), probe the worker, then the founder's `npm run ota`. **Decided 2026-10-14:** Home's circle
  shelf is B, the stamp on a cream plate (founder: "B it is then"). **New 2026-10-14, built on
  new-look:** the postcard box keeps every postcard sent to you (founder: "i want to keep the postcards
  sent to me"), and Keep saves a card sent to everyone into it (founder: "yes thank you"); then, on
  "all of them": **Cloth** (your cloth saved, B1; faces carry cloth and photo, B2), **Visits** (someone's
  whole world, B3, with B4 and B5), and **City Board** (postcards to a city's public board, only with a
  verified stamp in that city; Home's "Postcards from Lisbon" row). **Decided 2026-10-14:** what a
  visitor sees about where someone lives is the home country always, and the home city only once they
  turn on "Show my home city on my page" in Settings → Privacy (founder: "A plus a switch to turn on
  city"); built on new-look the same day. **Shipped to everyone 2026-10-14** (main 29c9be4, OTA
  1.0.2610141816). **Decided 2026-10-14, after it shipped:** a travel buddy needs its uploaded picture, so
  breeds not drawn yet say "Coming soon" and can't be added (founder: "do not allow users to add a travel
  buddy if their breed *.png is not uploaded yet"; 6563d63; `src/lib/petArt.js` lists the 87 drawn breeds,
  refresh it with each pet upload; "Mixed / rescue" isn't drawn for dogs or cats yet). Profile's photo
  packets take more prints, as the Passport's do (founder: "allow users to be able to add more photos to
  each album"; 9578c01). Both ride the next OTA. **Built 2026-10-14, on "Let's build these"** (new-look,
  not pushed yet): **City Boards**, a page of every board with postcards, busiest first, with its newest
  photo and count, and a search (86174d6, f2d1364); doors from Home, Mailbox, search ("Postcards from Paris ·
  24"), a postcard's postmark and a city stamp; a country code and its name are one board (9e1f652);
  after a verified stamp, "Send the first postcard to Lisbon's board" (2307109). **Likes and comments on
  board postcards**, the guestbook on 'pc:' targets (7c10e89, a456611). **Child safety page** for Google
  Play at /child-safety/ (9bb233d); the founder declares it in Play Console. **Age check** (branch
  `age-check`): the iPhone plugin registered and answering, Apple's RESCIND_CONSENT verified and acted on,
  Android's Play Age Signals, the server cap (the younger wins; under 13 freezes) and the app's sync; the
  age columns (816a078) ship with the City Boards push, the age worker after them, the native parts in
  iOS 1.0.5 and the next Android build. Open for the founder or counsel: what counts as a significant
  change (parent re-approval), when to show Google's consent screen, and a Texas user who declines.
  **Decided 2026-10-14, evening:** a past trip's stamp takes its date from the photo (founder: "let's
  improve it based on your suggestion"; 2904736), and a private passport's albums reach its inner circle,
  minors excluded (founder: "with the exception of minors, can we allow circles of friends [who] follow
  each other access to view their albums"; 6596bf4 server, 9dcbb18 visit page). Found while mocking up
  past-trip stamping: the city search leaned toward where you are and a far spot kept today's city
  (ad4bd95), and place names came back in local languages (f1741ef). **Decided the same evening:** Stamp a place starts from a photo
  (founder: "user just clicks stamp a place and then uploads a photo and then the app senses which city
  and state the photo was taken from … give three option"): up to 3 choices from where the photo was
  taken, famous places then the city and the wider city; place names carry their original alphabet
  (founder: "can we put both names in original character and tokyo?"; "Tokyo 東京都"); and **stamps go
  back to January 1, 2026, never later than today** (founder: "we allow users to go back and stamp all the
  way back from Jan 1, 2026"). Built: d8c5404 server, 85f60c2 app. Refined after the founder's phone test:
  one photo does the sensing with a visible ≥1.3 s beat (3ec29af), a slow lookup says so at 4 s and yields
  at 10 s (1f40dc1), and Stamping… narrates photo by photo (9dd4a71). **PUSHED 2026-10-14 night (founder:
  "push"): main 6ae159f → bd391cd, deploy run 38676052642 ✓; live probes: Tokyo 東京都, photo-place 401
  signed out, Sensō-ji and Grand Canyon points both answer. Remaining: the founder's `npm run ota`** —
  phones on 1.0.2610150236 already sense (the server is live); the OTA adds the one-photo flow and the
  patient messages. **Decided 2026-10-15 (founder: "Let's do your recommendations", after the
  follow/privacy consultation): the privacy dials.** Followers are approved by default (every new follow
  waits as a request; accept/decline in the circle, cancel for the asker; the switch is Settings →
  Privacy). Photo albums have their own audience apart from the passport — Inner circle by default (a
  public passport shows pages, not photos), My passport, or Only me. Writing on a passport (comments,
  guestbook, co-signs) is Inner circle by default, openable to everyone-who-sees-it or off; reactions
  stay open to whoever sees the page. Minors unchanged: all social stays off. Built the same day
  (8eebf67 worker + migration, 7e80847 app), tests 28/28; awaiting the founder's push + OTA.
  **In review 2026-10-15 (do not build yet): the stamp-tiers plan** — four audiences per stamp (Only me ⊂
  Inner ⊂ Followers ⊂ Everyone), albums riding their stamp, ask-first share links (what the link may show +
  how long it lives + Links I've shared with Turn off), picture shares cleaned by default, 🔒 unshareable
  in any form (Share on a private stamp opens the permission chips: change it first), chronological /
  shuffle / drag-to-arrange page order. **Decided within it, 2026-10-15: circle visibility** — counts-only
  for everyone by default ("cold, but airtight; full privacy as default"), minors locked to counts-only and
  never listed in anyone's circle; adults may flip their own circle to public lists in Settings behind the
  founder's wording ("Your followers and inner circle will be public. Continue?" / "Keep private"); B and C
  not built. Decided 2026-10-15: a full-privacy member appears in others' public
  lists as part of the count only ("I take your recommendation — the answer is no"), and the founder said
  "Build it" with my defaults (new stamps at Inner circle, chrono oldest-first, bulk set-all). **BUILT the
  same day** (03b0771 worker + migration 20261015120000, 5db0d4c app, f5c2c38 the vintage sticker set
  replacing the chibi faces): four chips per stamp, corner marks, ask-first expiring links with Turn off,
  cleaned picture shares (🔒 never; a private stamp shares only after its permission changes), order row +
  drag-to-arrange (one-write custom order), circle counts-only with the warning-gated public switch.
  Tests 31/31 + ~203 green. Awaiting the founder's push, then `npm run ota`.
  **Postcard privacy + the pin ask (founder decisions, 2026-10-15, PUSHED same day, 3380f43; worker
  deploy 38841625288 green, probes clean):** sealed mail stays sealed — nobody can see what a user
  receives, who wrote, or that it arrived; the app now says so out loud (Mailbox "Sealed — **only you**
  can open and see your mailbox…", Home circle zone "and only you see it"; seal lines 15a3cc9, pushed).
  The bridge: after a direct send from a city the sender verifiably stamped, one ask — "Pin a copy on
  <city>'s board?" (default No; the mail is untouched; the receiver is never named, no reveal switch —
  founder: "Sender should give permission to post to city board"). Nameless board cards sign "a local"
  (sender's home city = the board's city) or "a traveler" — the worker decides (founder: "by a @local,
  or by @traveler can we determine"), offered on every public card (Signed / No name chips). Mail to a
  teen is never offered for pinning; all board gates (verified stamp, 18+, 5/day, photo+word checks)
  apply to pins. Place addressing ("To: Café A Brasileira") and the after-stamp board nudge remain the
  next supply levers from the plan sheet — not yet built. App side reaches phones at the founder's next
  `npm run ota`.
  **City Billboards (founder decisions, 2026-10-16 — IN BUILD):** the board's face becomes a city
  billboard: a painted per-city header (direction C, deco frame) over a dense wall — photos without
  words as tiles three across, postcards woven in as wide cards; tap opens the card/photo. **Photos
  follow their stamp:** a 🌍 public stamp's reviewed photos hang on its city board with NO ask — a
  heads-up instead (the stamp sheet line, one Mailbox note per city, an "on the board" mark and
  Remove on each photo); the albums dial's default moves from inner-circle to "same as the stamp" for
  EVERYONE, with the Mailbox note (founder: "instagram doesn't ask permission… give them a heads up").
  🔒/inner/followers stamps, teens and unreviewed photos never reach a board. Albums page gets quiet
  tier marks on envelopes and photos + an owner-only legend line (founder, same day). **Five years
  back:** stamps from 2021-01-01 (931409d). **Coverage:** art kits for ~950 boards in two waves
  (wave 1: 50 states + DC, top 100 US cities, top 100 world, all 195 countries; wave 2: next 200 US +
  300 world); the US gets city + state + country boards (Texas: hat/BBQ; California: the bear); every
  country a rollup board; any other city a plain airmail-frame board. A photo from Austin hangs on
  Austin, Texas and USA at once. Kit template spec for ChatGPT: docs/design/city-board-kits.md.
  Wording round (4fce642: "city board", @username, @local/@traveler, names off boards) committed,
  awaiting push.
  **Same day, later (founder's review of the built face):** the wall is **billboard + pins** (prints and
  cards pushpinned on cork under the painted header, 5d94a07); the sticker trays and comments leave the
  wall and live in the **enlarged viewer** (tap a photo → large, swipe/arrow to the next photo or the next
  postcard enlarged, X back to the board; stickers with a count each, comments on every board photo that
  the owner hears of and the public reads — board rules, 'bph:' targets, 04442b1); every board without a
  kit wears a **typographic header** (deco rays, plate by name); the full board list (1,044 in two waves)
  is docs/design/city-board-list.md. Founder asked whether Claude can make the kit art without ChatGPT:
  yes, as flat vector (a motif library + per-board pride lists → generated headers and icons); a sample
  batch first. All six commits since 15a3cc9 are local — the founder has not said push.
  **Pushed 10-16 (86e3e95, deploys ✓, migration ✓).** Then, same day: **"Los Angeles, CA" fix** (c8235dd —
  a state inside the city name joins its board) and **a guestbook on every board** (edb878d, founder:
  "one guestbook per city board, per state board, per country board … tips, recommendations, your fave
  part … best spots, best nature, best food … doodles … expand and collapse throughout the app … in the
  header"): the place guestbook under 'board:<kind>.<slug>', 18+ and a verified stamp there to sign,
  @username only, prompts Tip / Best spot / Best food / Best nature / Favorite part, the door in the
  billboard header; every doodle in the app opens in place with 'Enlarge all'. Both await push + OTA.
  **Art:** "Mixed / rescue" for dogs and cats (founder). Review page:
  https://claude.ai/artifact/JeXKJshqiT2BJ9BSPARA2G; status: `docs/design/new-look/BUILD_STATUS.md` on new-look.
  **Home: Option B, boxed zones with folder tabs (founder, 2026-10-13: "i choose Home Option B")**
  — option A (full-width bands) is not built. **Weather: Bluebird. ATMs: Carbon Copy** (founder,
  2026-10-13, picking from two new options each after saying "i don't like the color of weather and atm":
  "i choose the ones inside red circle"). Bluebird is a flat clear-sky blue plate (#0F6D9A) with white type,
  a lemon italic (#FDEA53) and a sunflower sun. Carbon Copy is a cornflower plate (#7487E6) with carbon type
  (#15171C) and the receipt card. They replace "storm + apricot" and "graphite + gold" below. The canvas
  finders row now shows them; the options not chosen sit in their own row.
  **Location chooser: B, the Kraft Folder** (founder, 2026-10-13: "I choose attached - B", after asking
  "can we fix this design as well? can we remove coordinates in the app"). A kraft folder with a WHERE TO
  tab rises from the bottom, with your places on one white sheet (teal icons) and the umber "Explore
  where I am" as the one solid button under the thumb. Option A (Boarding Pass) is not built. It is
  new-look slice S19 and ships with the new look. The manual coordinates entry is already gone on
  stamping-v2 (cc1d5b2) and reaches phones with the next OTA.
  Original ask and mockups, 2026-10-12: Founder asks the same day: more contrast and a different
  background or bordered box for each section without clutter (Home and Profile); followers/following
  shown creatively, the profile feeling like someone's personal world; every finder its own two- or
  three-colour world (coffee energetic, personal and sophisticated); a kinder word than "people" that
  still means friends and followers. Mockups (18 screens, no app code changed) on the design canvas
  https://claude.ai/artifact/AArKJHwntKyYgLj5mfYsmn: Home as **A** (each zone a full-width colour band)
  or **B** (each zone a bordered box with a folder tab); your profile and a friend's (cover in the
  owner's chosen colour, trunk on top, the circle drawn as orbits); a Your circle screen; the Mailbox;
  a colour sheet; all eleven finders (Eat Bordeaux + saffron, Coffee espresso + ember, Things to Do
  lapis + terracotta, Restrooms iris, ATMs graphite + gold, Money banknote green + rose, Weather storm
  + apricot, Phrases mustard, Culture olive + brass, Convenience night + lime, Shopping plum + blush).
  Word proposal: **"your circle"** ("Where your *circle* has been", "Travel is better with your
  *circle*"). All three answered 2026-10-13: B, Weather and ATMs recoloured, yes on "circle".

- globeskimmers.com (M1): never ours. The founder owns globeskimmers.io only (confirmed 2026-09-14). The .com sits in the registry redemption period at Domain Esta Aqui, LLC (Network Solutions / SnapNames group) and likely deletes around 2026-09-20. Decide whether to backorder it at a drop-catch service (DropCatch, SnapNames, GoDaddy) before then, or let it go. Nothing in the app, website or store listing depends on it.
- Approve "Mobility needs" and its choices (G110).
- Flights (N9): **approved in principle 2026-09-24** — founder: "let's allow flight booking." Founder's hard requirements, same day: **GlobeSkimmers must earn on every flight** (so "at cost" is out), the traveler gets a **confirmation email** from bookings@globeskimmers.io, and the booking **lands in My Trips** with cancel — "mimic hotel booking". **Brief delivered the same day (Claude memory: flights-in-app-brief): recommended supplier is Nuitée's flights product** — Nuitée is merchant of record and charges the card through the same Stripe SDK as hotels, the markup is set in the dashboard (Flights → Commission; start 3–5%, not 12%, penalties 0), fees are 1% of ticket value (min €2, max €10) plus €25 per voluntary change, and the email, My Trips row and cancel copy the hotel lane. Duffel is out for now: its card path forbids any markup, needs pre-approval plus a written fraud procedure, puts chargebacks on us and asks for a deposit. Awaiting the founder: confirm Nuitée + the markup %, submit "Request Flights API Access" (sandbox and production, answers drafted), decide the support model (First Line recommended) and the seller-of-travel question. Build ≈ 15 working days, sandbox first. No flight booking code exists yet; the Duffel test token on the worker is unused.
- One real low-value booking with free cancellation, then cancel it in the Nuitée dashboard (G12): **done 2026-09-22** — Kawada Hotel, Dec 10–11, $117.83, booking PDdzItYUt, cancelled in the dashboard. No confirmation email arrived (Nuitée sends none; that is why the email build is first). Still to check: the refund on the card statement, and that the My Trips row reads Cancelled after one open. The commission (G11) was set 2026-09-21: 12% default markup, which is 10.71% of what the guest pays. Nuitée's live check on 92 rates put the selling price at $364.72 against a $374.50 market reference. Payout goes weekly to the attached bank account, after each guest checks out.
- Pick a weather source licensed for commercial use (N10): a paid Open-Meteo plan (the free plan is non-commercial, and the app already uses it for live temperatures) or Copernicus ERA5 records with attribution.
- Email records for founder@globeskimmers.io (N8): **partly done 2026-09-22** — Resend's sending records are live (DKIM at resend._domainkey, the send/rsend CNAMEs, DMARC `p=none`) and the domain is Verified in Resend; Resend's "Enable Receiving" stays off (it would replace Google's mail record). Still open for Google's own mail: no DKIM at Google's selector, and the root SPF lists IONOS but not Google.
- AdMob test mode at launch (G77); the "Book a Hotel" rename; share the Virtual Passport link.
- **Saved cards / Settings → Methods to pay** (founder ask, 2026-09-26: save the card at checkout,
  add / delete / default / optional backup card in Settings, add a card before any purchase).
  Researched the same day (Claude memory: saved-cards-research). What the docs allow:
  **hotels cannot use a card we save.** The hotel card form is Nuitée's own Stripe Elements page on
  Nuitée's Stripe account; it has no "save my card" and accepts no token from us. The traveller's
  saved card there is Apple Pay / Google Pay (already in the form; Apple Pay still needs Nuitée to
  register our domain, ticket drafted 2026-09-21) and Stripe Link if Nuitée has it on. The one
  documented way to put the charge on **our** Stripe (prebook `payment.useOwnSecretKey`) makes
  GlobeSkimmers the merchant of record: refunds, chargebacks, Stripe fees, Stripe Tax and how we
  then pay Nuitée are all ours, and the settlement side is undocumented. **Our own Stripe products**
  (packages) can save cards the standard way (checkbox at pay, add via SetupIntent, list, delete,
  default; "backup" is our own bookkeeping; card data stays in Stripe's iframe). Decision for the
  founder: (1) ask Nuitée three questions (Apple Pay domain, is Link on, what useOwnSecretKey needs
  and how settlement works) — **sent 2026-09-27**, awaiting Nuitée's reply; (2) build Methods to pay for our own Stripe checkout
  when packages go live (≈4 days), not before, so the screen never lists cards that cannot pay for a
  hotel; (3) only if the founder wants to be merchant of record for hotels, plan that as its own
  project after Nuitée answers. Nothing built yet.

## Pink's Hot Dogs — first Founding Partner (founder, 2026-10-26: ON HOLD — not sent)

**On hold (founder, same day):** "hold off attempt partnership with pink's incase i get accepted and my partners want to
solidify a better more credible process". Don't contact Pink's or build the Pink's stamp until the founder says so
(after YC / a16z Speedrun decisions). The letter and files stay ready. **2026-11-26: Speedrun said no; YC W27 is the one
decision still open — the hold is hers to lift.** **2026-12-13: YC W27 DECLINED too (email of Dec 11, no interview, no
feedback, "apply again"). Both decisions the hold waited for are in. The hold stays until she lifts it.**

The founder picked Pink's (original La Brea stand, since 1939) as the first iconic LA restaurant to stamp. Letter + PDF:
https://claude.ai/artifact/SQwDHdXgx6mRLnVqkwvv37 (`Claude outputs/GlobeSkimmers-letter-to-Pinks.pdf`). Offer: official
stamp only at the original stand, burgundy Official Seal, monthly totals report, free through 2027-12-31 then half the
standard price, not exclusive, their approval of the art, a free sticker/poster at the stand. Mock-up art is the
founder's, unofficial. If they say yes: add Pink's (original stand) as a stampable place, hold their @username with the
Burgundy Seal, final art from their approval (Hollywood Sign in the art needs the Chamber's license or comes out),
monthly report by hand until it's built.

## Dated reminders

- **2026-10-26 morning** — ntfy token (founder: "we can do ntfy tomorrow in the morning"). Founder alerts mostly fail
  (10-24: 13 of ~21 refused — 7× 429, 6× 522; 10-25: 8 of ~11) because they go out anonymously from Cloudflare's shared
  addresses: NTFY_TOPIC is set, **NTFY_TOKEN is on no worker** (checked 10-25). Steps: ntfy.sh/app → Account → Access
  tokens → create (starts tk_) → `npx wrangler secret put NTFY_TOKEN`. Then Claude confirms the name in
  `npx wrangler secret list` and watches D1 `bell_failed`. Also ask: the API worker has a secret NAMED
  `4faab4c13339b216d82d032b37fbc09c` (a value pasted as a name?) — delete only if the founder confirms.

- **2026-11-04 (founder: "add to do for tomorrow")** — Google Cloud OAuth clients: Google's "[Action Advised] Manage
  your inactive OAuth clients" email (2026-11-03 7:43 AM) says the project **globeskimmers102125** has OAuth clients
  inactive for 5+ months, to be **deleted around 2026-12-03** unless used. Steps: Google Cloud Console → that
  project → APIs & Services → Credentials, see which clients are flagged; if any is the one Supabase's Google
  sign-in (or anything live) uses, keep it by running one Sign in with Google flow / a refresh-token exchange;
  if they are leftovers from the Base44 days, let them go (restorable for 30 days after deletion).

- ~~**2026-11-24** — start **Passport Wrapped**~~ **SKIPPED for 2026 (founder 2026-11-26: "let's not do the wrap up"** — too few stamps
  to move anything; a one-day share-card mockup was shown; revisit for 2027 when the count justifies it). The December build
  time goes to the referral collectible and the partner tooling instead.

- **Now (2026-11-03)** — **Greylock Edge** takes applications on a rolling basis (pre-idea → seed, 3-month program,
  capital optional and unstandardised; apply via greylock.com/edge). Speedrun (submitted 10-25) and YC W27 (submitted
  by 11-02) are in; Edge is the one credible door open today.
  **2026-11-26 — a16z Speedrun SR008: DECLINED** ("we won't be moving forward with your application this cycle … not a
  reflection of what you're building … a meaningful number of teams selected applied more than once, so we hope you'll
  apply again"; no feedback given). Reapply next cycle (SR009) with more traction.
  **2026-12-11 — YC W27: DECLINED** (email Fri Dec 11 5:06 PM, shared by the founder 12-13: "not selected for an
  interview … we can't give you individual feedback … over 50% of the startups we accept are repeat applicants").
  Not a verdict on the product: the 11-26 research already named the day job, not users, as the blocker every door
  names. Nothing in the queue waited on YC. Reapply YC Spring 2027 (projected early-Feb deadline) with the first-1,000
  numbers and a dated full-time plan; Slauson & Co. / Wonder / Greylock Edge remain the open doors.

- **2026-11-03 — Border grace, PROPOSED (decisions open):** the founder drove I-10 into Arizona and never got the
  crossing prompt (Home-only, live-fix-only, 8-hour baseline, and one failed lookup at the river consumes the
  crossing for good). Proposal in `docs/plans/border-grace.md`: a 48-hour grace window on any page with a pending
  card in the passport (Phase 1, OTA), named ports of entry + "the line ahead" countdown (Phase 2), opt-in Border
  Watch notifications with background location (Phase 3, native + review). Flights stay airport-to-airport; ships
  get a ports table later. Five decisions listed at the end of the doc. **2026-11-05: DECIDED — 48 h window, random
  inks (built), "i do want the 48 hour window plan" → mapped in the doc ("Mapped out — 2026-11-05") and mocked up on
  https://claude.ai/artifact/7eFVCpHRPYwmWYwvJiMAJN (six artboards). Airports get the same window. **Phase 1 BUILT
  2026-11-05 (windows for crossings + airports, sheet on any page, mode question, Entry waiting card); 2026-11-06
  the sensed flight APPROVED ("for growth") and BUILT, with the one privacy line — "Your location stays on your
  phone. We only ask so you never miss a stamp." — on every sensed card and one Settings switch, "Suggest stamps
  from where I am". LIVE 11-06 (main 6644758 + OTA 1.0.2611061726). **Phase 2 BUILT 11-06 ("go"): ports of entry (interstate
  crossings named both sides + major US–MX/US–CA posts; stamps read "Ehrenberg · I-10") and the line ahead
  (offer → live count → slam at the line) — awaiting push (worker: meta.post) + OTA. Next: Phase 3 (Border
  Watch, native, opt-in per trip) with the next store builds; US-highway crossings (v2 of the ports table).**

- **2026-11-06 — Cards and the passport, PROPOSED (decisions open):** the founder: one card per city per year is
  unrealistic for a traveler (a "Mesa 2026" card for one Waffle House; Manhattan vs Brooklyn; Arcadia vs Santa
  Clarita vs Van Nuys). Proposal in `docs/plans/cards-and-passport.md`: "Greater" cards by metro (Census CSA →
  MSA → county; the city abroad + a curated world-metro list), 20 stamps, numbered and never expiring, Stay and
  Do categories (stays private by default with a per-stamp name switch and a private note), the passport-or-card
  rule "brag → passport, remember → card" with the table, and the card ledger as the quiet counts-only
  monetization. DECIDED 2026-11-06: yes to all six; the cards rebuild goes next; Passport Wrapped WAITS; Border Watch rides with the next store builds. Stays privacy spec written (name hidden by default, per-stamp switch, private note, no feed/board/share leak, minors never shown, night sensing in-app only, counts-only ledger). ≈ 3–4 days, one migration.

- **2027-01-15** — the early-2027 application windows, checked 2026-11-03: **Sequoia Arc** spring cohort (twice a
  year; fall 2026 closed Aug 17; spring windows have opened ~February; $500K–$1M; sequoiacap.com/arc/apply),
  **Neo Accelerator** (2026 deadline was May 15; applications have opened in January; ~$750K uncapped SAFE reported —
  verify on neo.com), **PearX** (year-round; $500K–$2M for ~7%; W = Jan–Apr, S = Jul–Oct, SF), **South Park Commons**
  Spring 2027 (spring deadlines have fallen on ~Feb 1–2; $400K for 7% + $600K in the next round), **Berkeley SkyDeck**
  Batch 24 (B23 closed Aug 21; ~$200K SAFE). Not a fit: HF0 (repeat founders), Snap Yellow (dormant since 2020).
  Only one in-person program fits a calendar: Speedrun Feb–Apr, YC Jan–Mar, PearX W Jan–Apr, Arc spring ~Mar–Apr.

- **~2027-01-15** — alert previews: re-decide postcard (then telegram) previews (decided 2026-10-19: none for now).

- ~2026-12-09: regenerate the Sign in with Apple client secret (M3, 6-month limit).
- ~2026-12-10: re-apply for Viator Full + Booking access (G34).
- Stripe Tax and an accountant conversation (G21) — **triggered 2026-09-27** (the Homewood
  commission locks after checkout 09-28). Stripe → Settings → Tax reviewed with the founder:
  head office address set (California); preset product category "General - Electronically
  Supplied Services" (set at application, wrong for travel packages, left until the accountant
  picks); Locations "No live transactions" (Stripe never monitors the home state — California is
  the accountant's call; hotel commissions arrive via Nuitée's own Stripe platform and never appear
  on this page — use Nuitée → Payments → Earnings and the bank deposits instead); no registration;
  automatic collection OFF and it must stay off — that toggle covers
  Dashboard invoices/payment links only, the app's package checkout (PaymentIntents via API)
  needs Stripe's Tax Calculation API wired in before the first sale (build item, Claude). Next:
  the founder books the accountant with the brief (revenue streams, seven questions; California
  Seller of Travel law added). Answers that change code/plans come back here.
- Before 2,000 monthly users: upgrade the Capgo plan (G10).

## Where the plans live

- Launch Ledger (pinned; item to-dos and ticks): https://claude.ai/code/artifact/c1a784c9-8694-46df-b0e0-f4bffeb00843
- Home canvas: https://claude.ai/code/artifact/06c2973f-3e2e-47d2-a4c1-b1a7510706ec
- Car-to-Door: https://claude.ai/code/artifact/0b957900-b0e4-44d0-9f01-09d0c1a935c3
- Who We Can Serve: https://claude.ai/code/artifact/3550974b-a863-4f4e-a0f5-f7848739594f
- My Trips Ledger: https://claude.ai/code/artifact/50256292-130d-4c34-ab35-cf2436dad91e
- North Star (brand + monetization register, 2026-10-02): docs/NORTH_STAR.md
- Full app audit — flows, engagement, components (2026-10-03): docs/APP_AUDIT_2026-10-03.md
- The Google of Travel brief: https://claude.ai/code/artifact/7b3b4221-403e-457b-9d65-838879a0d4a9
- Global Stamp Atlas: https://claude.ai/code/artifact/d49af076-9c43-4742-b0ba-5c44b1a40e8e
- The Passport Standard: https://claude.ai/code/artifact/d501e554-4e86-4b1a-be4c-ae5f43c97328
- Landing page preview: https://claude.ai/code/artifact/a8854364-b319-4e45-bdf7-2fb96c874a86
- Home, simplified (the Home proposal, 2026-09-21): https://claude.ai/code/artifact/cd56623a-c57f-42a2-a291-36541dace4cd
- Design review of today's app (what Claude Design built, and what to improve; 2026-10-12): https://claude.ai/artifact/Y555D69mYw2HVDz8yAN447
- New look canvas (zoned Home A/B, personal-world profile, finder colour worlds; 2026-10-12): https://claude.ai/artifact/AArKJHwntKyYgLj5mfYsmn
- Founder kit for Launchhouse Atlanta (pitches, prep-app answers, LinkedIn; fact-checked): docs/FOUNDER_KIT_2026-09.md
- Traveler scenarios, what real trips demand: docs/TRAVELER_SCENARIOS.md
- Shipped receipts: the bottom of docs/BUILD_TEST_CHECKLIST.md

## Virtual Luggage — retired 2026-10-30 (founder: "remove my luggage from all of users and … from future users")

What it was (2026-09-30 → 2026-10-30): a collectible travel trunk on the Profile ("My luggage · 3 of 9 placed"),
six skins (The Classic first; photo-real renders on R2 under `stamp-art/luggage/<type>/<face>.webp`), five faces
that turned in a pseudo-3D walk-around, and 1920s hotel-style labels DERIVED from the passport's stamps (never
bought) that the member placed on the faces; a shareable "My Virtual Luggage" story image; a visitor met the
owner's trunk on their page. Worker: `/luggage/get`, `/luggage/set`, the `luggage_state` row per member,
`luggage_save` events; the account purge deletes the row. The founder's call on 2026-10-30: off for everyone,
present and future, but keep the record. Done with one flag, `SHOW_LUGGAGE = false` in
`src/components/passport/Luggage.jsx` (Profile, Traveler and the passport's note read it); nothing deleted —
components, art, routes and rows all stay, so it can return with one line. The travel buddies (pets) are
separate and stay.

## Evening of 2026-10-30 — the founder's Android test and five asks (all built, committed, awaiting push + OTA)

- **Onboarding** (Samsung S10 test): a country typed alone ("US", "USA", "United States of America") is recognized
  and offered as home with its flag (`matchCountry` in src/lib/homePlace.js, ~75 countries with the short names
  people type; the city can follow in Settings). The choices stay above the keyboard (the step folds its icon away
  when the keyboard is up; the list's height follows the visual viewport). Location screen: two lines, boxes gone.
  Birthday asks say why: "We ask once so we know you're over 13 — Globeskimmers uses your location, so it isn't
  open to anyone 13 or younger." A @username claimed in Settings marks the account onboarded (an old install's
  friend was sent through the whole first run after claiming hers); a home already on the profile isn't asked again.
- **Follow:** every Requested / Following pill (Find people, Arrivals, Add friends, a traveler's page) is a button
  that cancels the request or unfollows, after the same confirm sheet the circle list uses. Unfollowing a friend ends
  the friendship on your side; they still follow you. Block remains the way to cut both directions. No "remove a
  follower" exists yet — a worker op if the founder wants it.
- **Profile → City Boards shelf:** "Upload to City Boards" first (full width, the upload icon, "Public photos and
  clips. Each goes to the board of the city where it was taken."), then MY UPLOADS (photos & clips, by city) and MY
  POSTCARDS (sent to boards). Screenshot: `Claude outputs/profile-shelf-upload-first-2026-10-30.png`.
- **Home tabs:** the Virtual Passport tab opens the Passport page itself (the bottom bar's page, full screen, no
  tabs); Home keeps the page it was on; a swipe passes over the tab.
- **Luggage retired** (section above).
- **Share sheet → clips (2026-10-30, late):** a video shared from Photos / Google Photos / a drive offers "Upload to
  a City Board" too (the share targets accept movies; a clip travels by path and is shrunk by VideoShrink). Needs
  Android 1.0.11 (built) and an iOS build (replace 1.0.6 build 17, or 1.0.7). Stamps and postcards from clips come
  with video postcards / memories later.

## Navigation redesign — one bar, the stamp in the middle (founder decision 2026-10-31; spec: docs/NAV_REDESIGN_2026-10-31.md)

**Replaces the 2026-10-25 "Bottom bar stays as it is."** A new Skimmer comes to stamp a photo, look at City Boards and
find their own page; those sat behind eleven doors in two menus. New map — **bottom bar: Boards · Nearby · Stamp
(raised, centre) · Passport · Profile.** One rule: Passport is what you've collected; Profile is who you are and who
you know. Mail becomes an envelope at the banner's top-left (red dot for new mail); Settings a gear on the Profile
cover. Retired: Home's six-tab pager, the Virtual Passport Home tab, the Settings and Mailbox tabs, Profile's passport
folder and photo packets (they move to Passport's Stamps · Photos · Cards tabs).

Build order, one commit each — **steps 1–5 built 2026-10-31** (commits c94dcd4, 5d1095f, 9cf9126, ef11958 and the
clean-up): (1) bar + banner envelope + Boards page + Home = Nearby only; (2) the Stamp sheet (Upload photos · Stamp
where I am · post to a City Board); (3) Passport: header, upload above the book for new members, Stamps · Photos ·
Cards; (4) Profile: passport folder + albums out, Friends' news (the Arrivals page, embedded) + "My passport ›" on the
bookplate; (5) clean-up: HomePager deleted, old `/Home?page=` links redirect (City Cards → Passport › Cards, Arrivals →
Profile, City Board → Boards), onboarding's "Not now" → Boards, the after-stamp card → See the board · Stamp another
photo (the postcard stays as the quiet third way; worded honestly — a stamp proves presence, album privacy decides
what hangs on the board). Steps 1–5 PUSHED 2026-10-31 (main f6a319c).

**Spec v2 (founder, 2026-10-31 evening, `NAV_REDESIGN_2026-10-31_2.md`, saved over the spec file) — BUILT the same
evening, committed on stamping-v2, not pushed:** the Stamp button holds a **3D rubber stamp** (not a camera, the button
doesn't open the camera). **Founder, 2026-11-01: option C** — the render stands on the bar by itself at 64 × 64, no disc,
a flared flat-topped handle (replaces option B's cream disc + ring); served by the API worker from R2 like the trunk
(`stamp-art/ui/stamp-button-2x.png` 128 px, `-3x.png` 192 px; the founder's prompt kit and the upload one-liners in
`docs/STAMP_ICON_RENDER_PROMPT.md`); until the files exist the bar shows the flat red disc with the lucide Stamp
glyph and switches on its own when they land — no OTA needed for the art. A **Profile dot** on the bar for a follow request or unread news; the envelope's dot is mail only
(one shared read, `src/lib/unreadStore.js`; the worker's /social/unread now returns news + requests). **YOUR CIRCLE** =
three count buttons (Friends · You follow · Follow you — counts only once loaded, a zero shows the name alone; the
orbit art gave way to them) + the **Friends' news card** ("FRIENDS' NEWS · N NEW", See all ›, the newest two lines, a
follow request answerable in place) + "+ Add friends". **Step 6 is a decision, built:** Mailbox keeps Postcards ·
Telegrams · Sent and drops News and "+ Add friends"; **Friends' news** is its own page (`/FriendsNews`, back to the
Profile): follow requests → On your passport → Where your friends have been → What your friends added → New arrivals
→ + Add friends; it marks the news seen (the Profile dot clears), mail stays unread until the Mailbox shows it; old
`/Mailbox?tab=news` links and the news notifications open it (the worker's friend-stamp and follow-accepted pushes
route to `/Mailbox?tab=news`, which the new build redirects and an old build shows as its News tab). **Open:** (7)
optional — the cold-start chooser default; the founder's stamp render files; push + OTA.

## Clips: the marks, the house frames, sealed mail and the rest — founder, 2026-11-03 (DIRECTION AGREED, decisions open)

The founder asked what a clip could do "that is cool that Instagram, Facebook, TikTok, and most social media doesn't
have". The answer: everything that comes from what we know and they don't — the clip was shot where it says, when it
says, by a member with a passport, a home city, a circle and a year of stamps. Same day, she said yes to all of this.
(Context: clips got looks the same morning — eight CSS filters stored by name, main 950c7ab — so every mark below rides
the same road: stored with the clip, drawn at playback, OTA, nothing re-encoded.)

**Marks only we can put on a clip** (founder: "i like all the marks"):
- Verified stamp outro — in the last two seconds the city's stamp slams onto the frame in ink red with the date; it
  comes from the clip's own metadata, so it can't be faked the way a location sticker can.
- Distance from home — "6,012 miles from home" from the member's home city; a public board shows the miles, never the city.
- Golden hour and local time — sunrise/sunset from the coordinates (no API); "golden hour, 7:42 PM"; the viewer may
  show the city's time right now.
- Nth traveler — "You're the 14th traveler to film this spot this year." ~~ON HOLD (founder, 2026-11-03)~~ **REOPENED as
  traveler numbers on STAMPS 2026-11-30 ("I'm down with the rarity plan"): built the same night, see the 11-30 checklist entry.
  The clip mark can reuse `place_key` later.**
- House frames — Airmail, Postmark, Passport page, Print; founder "curious", wants to see them first: mock-up canvas
  https://claude.ai/artifact/9T8zBNUdS8RNQYoF2n27Rr (2026-11-03).

**Sealed mail to a future date** (founder: "I Love Sealed Clips… also sealed postcard… birthday greetings… sealed
telegram for future would be good too"): a clip, a postcard or a telegram sealed until a date the sender picks; it opens
that morning in the recipient's local time with a notification; the sender's Sent shows "Opens Nov 20".
**DECIDED 2026-11-03 (founder):** (1) the recipient sees the sealed envelope before the date, **with the sender's
name** and the open date ("Yes and Yes with Sender Name"); (2) a seal goes **up to a year** ahead; (3) the sender
**can take it back** before it opens, but **cannot unseal it early**; (4) minors: today's rails unchanged, and a
minor **may receive sealed mail that opens on or after the day they turn 18** — the age rails are judged against the
recipient's age on the open date, so an 18th-birthday postcard can be sealed to a 17-year-old (the envelope shows
before the day; the content opens at 18). Build: sealing for postcards and telegrams first (`opens_at`, the compose
sheets' "Seal until" date, the Mailbox's sealed-until envelope, Sent's "Opens … · Take back", the morning
notification), then **video postcards** (a clip in a private postcard, the 10-30 plan's next item) so a sealed clip
is a sealed video postcard. **Status 2026-11-03:** sealing PUSHED + on phones (main ad600d1, OTA ~08:55 PT); video
postcards BUILT the same morning (BUILD_TEST_CHECKLIST 2026-11-03), awaiting push + OTA.

**Also agreed:** a clip earns a stamp (film the landmark → the passport stamps it; already in the video plan);
**Passport Wrapped** (a member's clips city by city with title cards in the passport style, sequenced in the viewer,
nothing re-encoded) — "before the end of the year and remind us" → dated reminder below; **Listen to the city** (an
audio-only mode for board clips, posters on screen, the member's own sound — no music licence); **Flight path** (an arc
from home to the spot over the map tiles we already use; the 10-13 OSM caution stands); **Then and now** (pair a clip
with a public-domain archive photo of the same place — the boards' then-and-now kit; per-city curation); **Same spot
across time** (clips filmed within ~50 m link into a strip, winter to summer, year to year).

**Parked:** background music or an inspirational voice bed — only with a licence we own (commissioned buyout or CC0;
never unlicensed songs; Pixabay needs a licence read for app use); sourcing decision pending (the 2026-11-03 answer:
nine 20-second loops ≈ $900–2,700 commissioned, voice lines $100–300).

**Build order (Claude's proposal, founder to confirm):** 1 verified stamp outro + house frames (2 d) → 2 same spot
strip + Nth traveler (2 d) → 3 sealed clips / postcards / telegrams (3 d) → 4 distance from home + golden hour / local
time (1 d) → 5 Listen to the city + flight path (2 d) → 6 then and now (curation first) → Passport Wrapped (4 d, late
November). **2026-11-03 later:** sealed mail and video postcards shipped first (see above); founder: "The verified
stamp outro and the House frames come first — build both" (all four frames); Nth traveler on hold; the same-spot
strip waits for a mock-up she asked to see (added to the frames canvas, 2026-11-03). **Then "i love same spot
strip" (built, pushed main b52a859) and "finish building everything except nth traveler mark" → BUILT the same
morning (BUILD_TEST_CHECKLIST 2026-11-03): distance from home, golden hour + local time, the flight path, Listen
to the city, then and now (the mechanism; the archive photos are the founder's curation), a clip earns a stamp
(stamp memories), marks on video postcards, the share sheet's video-postcard door. Only Passport Wrapped (11-24)
and the Nth-traveler mark (on hold) remain.** PUSHED by the founder: main fe29dc1 (2026-11-03 ~10:35 PT, workers +
migrations green). **2026-11-03 afternoon — two things from the founder's first video postcard:** (1) her 52 s .mov,
trimmed to 20 s, was refused "too big — 25 MB at most": Apple's 1280×720 export preset runs ~10 Mbps with no size
cap, so 20 s is ~26 MB. The door is now 40 MB (worker + app, a ceiling not a target) and the shrink makes a second
pass at 540p when a result is over it; the iOS plugin sets `fileLengthLimit` (22 MB) and honours 540/480 from the
**next store build** (native change, not OTA). (2) "if vertical video from iphone, can we create a vertical post
card?" + "vertical frames would be nice too" → DECIDED and BUILT: a portrait clip makes a portrait card everywhere a
clip plays (the shape is read at playback from the poster/metadata, nothing stored), the four frames hug it, the
editor previews it upright, the composer's front takes its shape. Committed on stamping-v2; needs push (worker) +
OTA.

### Philippines stamp series — 434 of 440 LIVE 2026-11-29 (001–438 drawn; six not drawn)
Art for 233 of the first 235 places is on R2 (Claude uploaded; `scripts/stamp-art/philippines/review-2026-11-27.md`).
Waiting on the founder: run `d1-philippines-stamps.sql` (64 promotions + 132 new rows) → push → `npm run ota`.
001–235 complete 11-29 (236 files live: SM Mall of Asia redraw, Antipolo Cathedral, Hanging Coffins added; Bamboo Organ keeps the Nov 14 drawing, founder's call). Next batches: drop the zips in
~/Downloads (or files in `~/Desktop/Stamp inbox/philippines/`), say "upload" — same pipeline, one SQL per batch.
**11-29 evening: 236–438 LIVE** (198 files from her Downloads folders + the 356-365 zip; 232–235 re-exports skipped). Not drawn as list entries: 236, 241, 245, 396, 397, 439 — but Boracay (241, 245 via alias) and Coron (236) show the world set's
engravings (audit 11-29; aliases coron-island / white-beach-boracay added in stampArt.js); truly without art: 396, 397, 439. Chocolate Hills + Kawasan
Falls replace world-set files. Rows: `d1-philippines-stamps.sql` now covers the whole series (64 ok · 99 promote · 271 insert; 8 hand pins VERIFY).
ACTIVATED 11-29 night: SQL run (D1: 274 stamp_art rows, 296 stampable), pushed (aa9f68e), OTA 1.0.2611300009 on phones. Ledger: `review-2026-11-27.md` (236–438 section).
Open: the six undrawn places; ten hand pins to VERIFY (hand-pins.json notes).

### The next 300 — 2026-11-29 (96 → 400 by 2027-01-31)
Plan: `docs/plans/next-300.md` (first leg of the first-thousand plan). Checkpoints 150 by Dec 14 · 200 by Dec 31 · 300 by Jan 17 · 400 by Jan 31;
if Dec 14 < 120, change the channel mix on Dec 15. Shipped 11-29 night: **globeskimmers.io/philippines** (434 stamps by region, store links
count per channel), the **launch kit** (`Claude outputs/ph-launch-kit/`, 30 images + captions and messages), **store copy refresh**
(`docs/growth/store-copy-2026-12.md`: promo text + Apple featuring nomination today, keywords/descriptions with the next build).
Founder this week: promo text + featuring nomination; 5 posts/wk from the kit; 10 creator DMs/wk; 2 group posts/wk; the fastest fifty.
Claude 11-30 DONE: creator shortlist (docs/growth/creators-ph-2026-11-30.md), stamp-of-the-day week 1 (7 images + captions in the kit),
the Simbang Gabi print card (Desktop PDF + kit), Facebook groups list (docs/growth/facebook-groups-ph-2026-11-30.md). Next: Product Hunt kit Jan 5;
Monday numbers each week; week-2 stamp-of-the-day set on Dec 6.
China on RedNote waits until January. Sign-up source is "unknown" in-app; the consoles' campaign/referrer reports are the source of truth.

### Traveler numbers — the rarity lever — 2026-11-30 (BUILT, push + OTA pending)
Why (founder 11-30): members don't feel the need to stamp; "why would a stamp matter?" → make the loss visible, make the count
brag-able, cue it at the place, and make stamps rare. She chose rarity first. Every verified stamp carries the member's number at
the place; the nearby prompt says "3 travelers so far · be the 4th". Backfilled, so founding members hold the low numbers.
Founder 11-30, same hour: never the word "province" in anything member-facing (it reads as "from the farm" in Filipino culture);
say places, destinations, tour spots, hometown. And "I love cue it at the place. I love a quiet notification" → the arrive-near-a-stamp
notification is DECIDED: the next build after this ships (native: significant-location + a local notification "You're at Kawasan
Falls. It has a stamp.", quiet hours respected, once per place per day; a store build). The count lever becomes "N of 441 Philippine
destinations", not provinces.

## 2026-12-01 — The Silver Seal for the first members (DECIDED, BUILT, push + OTA pending)

Founder: creators (and anyone she chooses) who join through a link she makes get the **Silver Seal** on their
@username, free, with a letter. Built the same night: `silver` tier, Seal links from the Seal desk (`/m/<code>`, one
claim, 90 days), the landing page copy, the claim in Mailbox, the letter. The gift pack per creator is now three files
(post, story, clear stamp PNG) plus the Seal link. **12-01 later:** she loves the letter; cap = **1,000** ("the First
Flight", Claude's name, hers was "wave makers"); the silver passes friend to friend on a first stamp (built); the ink
redrawn shinier with a sheen. **Decided 12-01 (her words): "we can give the first 1000
users a silver seal but later when the app gets more active."** So the members already here get theirs in one batch
later, not now; nothing is sent to them today. When she calls it: build the desk's one-click "founding members" grant
(every member with a @username and no Seal, oldest member number first, letter each) and run it before the seats left
fall under their count, so the letter's "first 1,000 members" stays true. **Still open:** confirm the cohort name
(First Flight is Claude's; hers was "wave makers"). **Copyright redraws: ON HOLD** (founder, 12-01) — the held
stamps stay held.

## 2026-12-16 — The Founding stamp (DECIDED, BUILT, push + OTA pending)

Founder, on the 11-13 mock she found again: "I just saw this right now and by the way I love it. Can we do this and also
make it feel exclusive where you always say the first thousand innovators only." / "i meant the stamp".

**The rule (commit 02e6daf):** member numbers 1–1,000 only. The stamp inks itself onto page one, with the member's number
and the year in Roman numerals, the first time the passport opens after five different places are stamped, one of them
verified. It never expires, is never exchanged, and nobody can take it off the page (who sees it is still theirs to set).
The line that goes with it everywhere: **"The first thousand innovators only."** Members past the thousand never see a
slot for it. Before it is earned, one of the thousand sees a ledger line on page one ("Founding stamp · first thousand
innovators only · 3 of 5 places" / "one verified stamp to go"), not a promise. Founder bell + `founding_stamp` event with
the user id when it lands.

**Open, her call:** the Silver Seal copy still calls the cohort "First Flight" (five strings + the letter). If she wants
one name for the first thousand, "innovators" replaces it everywhere in one commit. Nothing to draw: the stamp is drawn
in code (`src/components/passport/FoundingStamp.jsx`) because the number changes per member.

**Activate:** "push" (the worker deploys itself; no migration — it is one more `collectibles` row kind) → "run the OTA"
(page one, the ledger line, the toast). The first thousand numbers are already handed out in order (`member_numbers`),
so existing members who qualify get it on their next passport open after the OTA.

## 2026-12-16 — Stamp audit, the protected lists, the globe (founder, mid-day)

Founder: "can we protect the list of places we have… please audit if we have the correct art with the correct place
matching" / "i want to make sure that all of our stamp art locations are in the globe" / "can we build the globe in the app
and only put it in admin's phone for now? i want to find a cheaper way to get information for the globe places".

- **Done:** docs/audits/stamp-audit-2026-12-16.md (no wrong art on any of 1,044 files; Summer Palace fix; nine China ids;
  Balangiga pin SQL). Protected lists = the two manifests + `manifest.py verify`. Globe mock now carries every drawn stamp
  as its own dot (3,160). Philippines 136–186 vintage + 396/397/439 LIVE on R2 (push + OTA pending).
- **BUILT the same afternoon:** the globe inside the app as an admin-only page (`src/pages/Explore.jsx` framing
  globeskimmers.io/explore/?app=1; link under Admin → Analytics), data on the site, stamp thumbs on R2; every drawn stamp is a
  dot and `manifest.py verify` enforces it. Push + OTA pending. Next for members: a tab in the bar, the stamp-from-the-globe
  hand-off (postMessage), the place cards written in-session.
- **Cheaper cards:** no Anthropic key needed. Claude writes the place cards in-session from the Wikipedia/Wikivoyage
  sources already pulled (guide/sources, 438 PH), in batches; the API batch stays an option (Haiku 5.5 ≈ US$ 0.15 for the
  Philippines, Opus 5.5 ≈ US$ 5.66).
- **Founding stamp wording:** she wants "the first thousand ___" — options given (Skimmers / passports / travelers /
  collectors); Silver Seal copy untouched ("hold on silver seal for now").
- **Open, hers:** Secret Beach Siargao pin (San Isidro on the ribbon, Dapa on Google); the Terracotta twin line in the
  fixes SQL; the PH logo softs and dropped diacritics listed in the audit; the held IP items.

## 2026-12-16 (night) — "country list: <Country>": India and Japan lists delivered

Founder's one-word order from now on: **"country list: <Country>"** → the curated destination list by region (world-famous
first), tiers, categories, matched to the DB, places already drawn in the first thousand left out, xlsx + PDF on the Desktop,
JSON in `scripts/stamp-art/<country>/` (tool: `scripts/stamp-art/country-list.py`). Delivered tonight: **India 506 places, 475
to draw** (190 stampable today, 42 to promote, 243 to insert) and **Japan 450 places, 439 to draw** (162 / 39 / 238). When
her art lands: SQL for rows + pins, the art index, thumbs, the globe rebuild — the Philippine recipe.

## 2026-12-16 (night) — the globe, from her phone: adore mode, speeds, oceans, Earth from space

Founder: "I love that the globe is spinning here… the icons are covering each other… I want there to be a time where users can
just adore the globe spinning… three speeds… the ocean to also be labeled… one that looks like earth from space as another type
of view… build the most impressive out there." BUILT (site/explore, commit e627edf +): one button column, the panel tucked by
default and rising on a tap, 1×/2×/3× spin, oceans + 45 seas, the Earth look (NASA Blue Marble reprojected under the lines).
Ships with the site on "push"; no OTA needed (the app frames the site page).

## 2026-12-16 (night) — THE WORLD LIST PROGRAM (founder's standing order)

Founder: "I want an AI agent to create the list for the rest of the countries of the world, the same ask as… Philippines,
China, India, and Japan. I only need the list in PDF… save that list so that anytime I need it I can ask it of you. The next one
I wanna make is the USA list… only a list of places that are not in the top 1000… I want all of the cities we build to be in
the globe and placed there… tell me which ones we don't have information of… ensure they are stampable by current day users."

**How it runs (built tonight):** `scripts/stamp-art/COUNTRY_LIST_BRIEF.md` is the brief every agent follows; the tool is
`scripts/stamp-art/country-list.py` (build → PDF on the Desktop + `list-<date>.json` in the repo; pins → coordinates for every
place without a row + `d1-<folder>-stamps.sql` for her to run + lat/lng so the globe places them before the SQL; pdf → the list
again on request). `scripts/stamp-art/COUNTRIES.json` is the registry ("show me the X list" = `country-list.py pdf <folder>`).
The globe builder places every saved list. Stampable = the founder runs the country's SQL file; until then the dots show as pending.

**Founder's order (2026-12-16, 7:40 PM):** USA → France, Spain, Mexico, Thailand, UAE, Brazil → "then your call… provided you
build all the list for the countries of the world." **Running tonight:** US (built; pins), Thailand, South Korea, Vietnam, France,
Spain, Mexico, UAE, Brazil. **My order after that:** Italy, United Kingdom, Indonesia, Malaysia, Singapore, Taiwan, Hong Kong &
Macau, Türkiye, Greece, Portugal, Germany, Switzerland, Austria, Netherlands, Egypt, Morocco, Australia, New Zealand, Canada,
Peru, Argentina, then every remaining country by visitor volume. About five countries a session.

**Card information:** every place outside the 32 hand-written cards has none yet; the honest count per country is in each
agent's report. The cards get written in-session from Wikipedia/Wikivoyage sources (no API key), world-famous first.

**2026-12-17 06:00 — lists done for 16 countries** (US, IN, JP, TH, KR, VN, FR, ES, MX, AE, BR*, GB, IT, MY, TR, ID; *Brazil short at 236,
to extend) with pins and a SQL file each (4,481 rows, 1,406 promotions; 332 hand pins left). Globe rebuilt with all of them. Taiwan,
Singapore, Hong Kong & Macau stopped by the usage limit, resumed 06:00. Next on my call: Greece, Portugal, Germany, Switzerland,
Austria, Netherlands, Egypt, Morocco, Australia, New Zealand, Canada, Peru, Argentina, then the rest by visitor volume.

## 2026-12-27 — The YouTube channel and the Grok brief (founder's plan; brief written, nothing published yet)

Founder: "I have this for a plan with grok bot. Could you give Grok all the information it needs about the business and all the
information about the app Globeskimmers in order to succeed? … It would be nice to give it the website address."

**Her plan** (her own Claude doc, "Globeskimmers YouTube and marketing plan"): a faceless channel of top-10 country countdowns.
One long video (8–12 min) every two weeks, three to five Shorts cut from each and reposted to TikTok and Reels; every place ends
with its stamp landing on a demo Virtual Passport. Two jobs: YouTube income (fan funding at 500 subscribers; ads at 1,000
subscribers + 8,000 watch hours from 2027-02-01; Viator and GetYourGuide links) and downloads through labelled links. First ten:
Italy, France, California, India, Norway, Thailand, South Korea, Sweden, Finland, Denmark. Grok researches and writes; she
approves every video; 6–8 of her hours per episode.

**The brief (written 2026-12-27):** "Globeskimmers brief for Grok", https://claude.ai/artifact/Nh66aiXo8M1R7pNw9uaMZc — the
business, how the app works, what is in the app (5,408 places with art on phones today, 8,092 after the pending update), the
brand core lines, the rules (no Disney or Universal, the held stamps, no member data, no size claims, no booking), the links
(`globeskimmers.io/get?src=yt-<episode>`; the /get page already files yt/tiktok/ig/fb as social), and eight corrections to the
plan. It is dated: refresh it whenever a country goes live.

**What the check against the app found:**
- The plan's "Stampable today" numbers are the lists' `db` column, which only records what could be stamped when each list was
  written. Ignore it: once a country's SQL has run, every place with art can be stamped.
- The first-thousand icons (Colosseum, Trevi, Pisa, Eiffel Tower…) are all in the app; the plan thought their files were missing.
- Norway, Sweden, Finland, Denmark, Cuba, Tanzania, Costa Rica and Kenya are drawn but NOT uploaded (no art-index) — episodes
  5, 8, 9 and 10 wait for an upload.
- Five lineup places have no art in the app: Disneyland and Disneyland Paris (held), Sainte-Chapelle, Wat Saket and Seokguram
  Grotto (three of the 98 international redraws). Italy and India lineups: all ten confirmed.
- The airport stamp is a ring only for US/CA/GB/IE/AU/NZ/ZA; Schengen = rectangle with a plane, East and Southeast Asia = oval.

**Open, hers:** (1) the closing line — the plan says "There's a stamp for that. Make memories. Collect your world.", the brand
core's signature is "Go collect your world."; the brief ends on the signature until she says; (2) the spelling in videos — the
brief says Globeskimmers, as both stores and the site wordmark do (X and the Facebook Page say GlobeSkimmers); (3) "There's a
stamp for that" in App Store screenshots echoes Apple's own registered line "There's an app for that" — her call.
**Offered:** a folder of each episode's stamp files pulled from the server; uploading the Nordic sets when she says.
