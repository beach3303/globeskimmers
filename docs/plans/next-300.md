# The next 300 — plan, 2026-11-29

Founder, 2026-11-29: "Going back to our plan on getting the next thousand users, let's work on getting the next 300."
This is the first leg of docs/plans/first-1000.md: from 96 accounts to 400. Same rules (docs/plans/first-1000.md, "The
rule from October"): lead with the single-player value, never "social network", onboard in person when you can, no
paid ads until the pitch passes the five-second test with strangers.

## Where we stand tonight (D1, 2026-11-29)

| Number | Value |
|---|---|
| Accounts | 96 (member numbers to 98) |
| Sign-ups per week, Oct 13 → Nov 29 | 3 · 5 · 5 · 8 · 1 · 1 · 0 |
| Members active per week, same span | 15 · 14 · 13 · 17 · 10 · 5 |
| Sign-up source | "unknown" for every one; installs by source exist only in App Store Connect / Play Console |
| Place stamps logged | none since Nov 15 (checked 11-29; verify the first stamp after OTA 1.0.2611300009 logs with a member id) |

Read plainly: growth stopped for two weeks while the Philippine series was drawn. Nothing was being pushed out, and
nothing is broken that we can see (no page errors; sessions continue). The series is now the asset.

## Target

**400 accounts by 2027-01-31** (9 weeks, about 34 a week), checkpoints **150 by Dec 14 · 200 by Dec 31 · 300 by
Jan 17 · 400 by Jan 31.** If Dec 14 lands under 120, we change the channel mix on Dec 15, not the target. The
activation line (first stamp with a photo within a day) is reported every Monday alongside the count; it is the number
that decides whether the 300 become 1,000.

## What shipped tonight (the launch surface)

- **globeskimmers.io/philippines** — all 434 stamps by region and province, search, store links that count per channel
  (`?src=fb-ph`, `ig-ph`, `tiktok-ph`, `creator`, `dm`, `card-ph`), a Copy-link button per region, a social preview image.
  Live on push. Built by `scripts/site/build-philippines.py`; re-run when new art lands.
- **The launch kit** — `Claude outputs/ph-launch-kit/`: a feed image (1080×1350) and a story image (1080×1920) for the
  whole series and for each of the 14 regions, plus `captions-and-messages.md`: one caption per image, the link rule,
  the creator message (with the hometown stamp as the gift), the Facebook-group post, the friend text, and the
  five-second table script.
- **Store copy refresh** — `docs/growth/store-copy-2026-12.md`: promotional text and an Apple featuring nomination to
  submit today (no release needed); keywords, descriptions and What's New for the next build.
- Already live from November: Stamp with a friend (both people earn a collectible when an invited friend makes a first
  stamp), the profile QR, the Monday numbers panel, 572 China stamps.

## Four engines, about 34 a week

| Engine | Target / wk | The founder does | Claude does |
|---|---|---|---|
| **1. Filipino homes, December** (balikbayan season, Simbang Gabi Dec 16–24) | 18 | 5 posts a week from the kit, hometown region first, FB Page + IG + TikTok; 10 creator messages a week with their place's stamp; 2 Facebook-group posts a week (OFW / balikbayan / province groups you belong to); a table at 3 Simbang Gabi nights, doing it for them with the ph card | the kit (done); a creator shortlist of 30 (5k–50k, hometown pride) by Dec 2; a weekly "stamp of the day" caption set; the Simbang Gabi print card |
| **2. The fastest fifty** (people you know) | 8 through Dec 14, then 4 | the friend text, one-on-one, in person where possible; their own last trip on their own phone | nothing to build: Stamp with a friend pays both of you |
| **3. LA in person** | 4 | cards at Griffith, the Hollywood Sign trail, Santa Monica Pier, Pink's; one Saturday table in January | the kit card for print; the three partner emails are still yours when you name the three |
| **4. Product loops** | 4, compounding | submit the featuring nomination and the promotional text today; Product Hunt the weekend of Jan 10 | Product Hunt kit (Jan 5); the rating prompt after the first stamp; keyword set in the next build |

China (RedNote "stamp of the day") waits until January so December is one audience, told well.

## The week, every week

- **Monday, 15 minutes:** the Monday numbers panel (accounts, sign-ups, activation, week-two return) + App Store Connect
  Campaigns and Play acquisition by source. Claude posts the same numbers here.
- **Tuesday:** 5 posts scheduled from the kit (Meta Business Suite schedules FB + IG in one go); 10 creator DMs sent.
- **Weekend:** the in-person part: the fastest fifty, then Simbang Gabi (Dec 16–24), then the LA table in January.

## Honest risks

- 34 a week is four times the best week we have ever had. The December calendar is the reason to believe it; January
  has no such calendar, which is why Product Hunt and LA sit there.
- One founder with a hospital schedule: the plan asks for about 4 hours a week plus the Simbang Gabi nights. Say the
  hours you actually have and the quotas move to match.
- Activation is still unproven: 74 of 80 accounts had never stamped in October. The table script exists to learn why,
  in person, before January.
- Boracay and Coron were never missing: the world set (her earlier 1,000) draws them under the town's name, and Willy's
  Rock already shows the Boracay art. Audit 11-29: the page now carries six world-set engravings (Boracay, Coron, El Nido,
  Sagada, Vigan, Siargao) beside her 434. Still without any art: Alegria Beach Siargao, Secret Beach Siargao, Malamawi
  White Beach.
