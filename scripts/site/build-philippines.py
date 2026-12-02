#!/usr/bin/env python3
"""Builds site/philippines/index.html — the public page of the Philippine stamp series.

  python3 scripts/site/build-philippines.py

Reads scripts/stamp-art/philippines/numbering-2026-11-13.json (the founder's list) and the drawn files in
~/Desktop/Stamp inbox/philippines (what is live on R2), groups the stamps into 14 regions north → south, and writes one
static page: the data is inlined, the thumbnails come from R2 (stamp-art/thumb/<slug>.webp, 360 px WebP). Re-run when
new Philippine art lands; the Action ships site/** on push.
"""
import json, os, re
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
NUM = REPO / "scripts/stamp-art/philippines/numbering-2026-11-13.json"
INBOX = Path(os.environ.get("STAMP_INBOX") or Path.home() / "Desktop/Stamp inbox/philippines")
OUT = REPO / "site/philippines/index.html"
THUMB = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/thumb/"
THUMB_REV = "2026-12-01"   # bumps every <img src> so browsers drop the 30-day cache after a redraw (the vintage pass)
REGIONS = [("METRO MANILA", "Metro Manila"), ("SOUTHERN LUZON (CALABARZON)", "Southern Luzon"), ("CENTRAL LUZON", "Central Luzon"),
           ("ILOCOS AND PANGASINAN", "Ilocos & Pangasinan"), ("CORDILLERA AND CAGAYAN VALLEY", "Cordillera & Cagayan Valley"), ("BATANES", "Batanes"),
           ("BICOL", "Bicol"), ("PALAWAN AND MIMAROPA", "Palawan & Mimaropa"), ("BORACAY AND WESTERN VISAYAS", "Boracay & Western Visayas"),
           ("CEBU", "Cebu, Bohol & Negros Oriental"), ("EASTERN VISAYAS", "Eastern Visayas"), ("NORTHERN MINDANAO AND CAMIGUIN", "Northern Mindanao & Camiguin"),
           ("SIARGAO AND CARAGA", "Siargao & Caraga"), ("DAVAO", "Davao, Soccsksargen & Zamboanga")]
# Places outside the 439 list that have art: the five towns the world set drew (all redrawn by the founder 2026-11-29)
# and Pinatubo Lahar Canyon, drawn the same night. Listed first in their region unless a series file uses the slug.
EXTRA = [
    {"s": "boracay", "n": "Boracay", "w": "Malay", "p": "Aklan", "r": "BORACAY AND WESTERN VISAYAS", "t": "W"},
    {"s": "coron", "n": "Coron", "w": "Coron", "p": "Palawan", "r": "PALAWAN AND MIMAROPA", "t": "W"},
    {"s": "el-nido", "n": "El Nido", "w": "El Nido", "p": "Palawan", "r": "PALAWAN AND MIMAROPA", "t": "W"},
    {"s": "sagada", "n": "Sagada", "w": "Sagada", "p": "Mountain Province", "r": "CORDILLERA AND CAGAYAN VALLEY", "t": "N"},
    {"s": "vigan", "n": "Vigan", "w": "Vigan", "p": "Ilocos Sur", "r": "ILOCOS AND PANGASINAN", "t": "W"},
    {"s": "siargao", "n": "Siargao", "w": "General Luna", "p": "Surigao del Norte", "r": "SIARGAO AND CARAGA", "t": "W"},
    {"s": "pinatubo-lahar-canyon", "n": "Pinatubo Lahar Canyon", "w": "Capas", "p": "Tarlac", "r": "CENTRAL LUZON", "t": "R"},
]
HERO = ["intramuros", "chocolate-hills", "mayon-volcano", "banaue-rice-terraces", "cloud-9", "kawasan-falls", "puerto-princesa-underground-river", "taal-volcano"]
anchor = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

num = json.load(open(NUM))
drawn = {p.stem for p in INBOX.glob("*.png")}
rows = [{"s": k, "n": v["name"], "w": v["where"], "p": v["province"], "r": v["region"], "t": v["tier"]} for k, v in num.items() if k in drawn]
if "people-power-monument" in drawn:
    rows.append({"s": "people-power-monument", "n": "People Power Monument", "w": "Quezon City", "p": "Metro Manila", "r": "METRO MANILA", "t": "N"})
# Extras go first in their region (the island before its beaches) when the 439 list does not already carry the slug.
for e in EXTRA:
    if e["s"] not in num: rows.insert(0, dict(e))
regions = []
for key, label in REGIONS:
    items = [r for r in rows if r["r"] == key]
    provs = []
    for r in items:
        if r["p"] not in provs: provs.append(r["p"])
    regions.append({"id": anchor(label), "label": label, "key": key, "count": len(items), "provinces": provs})
assert sum(x["count"] for x in regions) == len(rows)
total = len(rows); nprov = len({r["p"] for r in rows})
data = json.dumps({"regions": regions, "stamps": rows}, ensure_ascii=False, separators=(",", ":"))
hero_imgs = "".join(f'<img src="{THUMB}{s}.webp?r={THUMB_REV}" alt="" width="150" height="150" style="--r:{(-7, 5, -3, 6, -5, 4, -6, 3)[i]}deg">' for i, s in enumerate(HERO) if s in drawn)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Philippines in {total} stamps — Globeskimmers</title>
<meta name="description" content="Travel spots hiding in plain sight near your hometown: {total} Philippine places, from Batanes to Tawi-Tawi, drawn as passport stamps. Be there and the stamp is yours, free, in the Globeskimmers virtual passport.">
<link rel="canonical" href="https://globeskimmers.io/philippines/">
<link rel="icon" href="/img/icon-64.png" sizes="64x64">
<link rel="apple-touch-icon" href="/img/icon-192.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Globeskimmers">
<meta property="og:title" content="Hiding in plain sight, near your hometown: the Philippines in {total} stamps.">
<meta property="og:description" content="{total} Philippine places drawn as passport stamps: the famous ones, and the spots you drove past all your life. Be there and the stamp is yours, free. Go collect your world.">
<meta property="og:url" content="https://globeskimmers.io/philippines/">
<meta property="og:image" content="https://globeskimmers.io/img/og-philippines.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6753154199">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://globeskimmers-api.maizasimeon.workers.dev" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap">
<style>
/* Papers & Inks, the same stock as the landing page: an ivory desk, a navy cover, cream folders with red tabs.
   Paper keeps its own inks in dark mode. Built by scripts/site/build-philippines.py — edit the script, not this file. */
:root {{
  color-scheme: light;
  --ground: #FFFCF7; --ground-2: #F7F4EC; --ink: #16110D; --ink-2: #3A3128; --ink-3: #736657; --rule: rgba(22,17,13,.10);
  --teal: #0E7C73; --link: #0B5F55; --header-bg: rgba(255,252,247,.86);
  --p-ink: #16110D; --p-ink-2: #3A3128; --p-ink-3: #736657; --paper: #FFFFFF; --paper-line: #E6DFD0; --teal-deep: #0B5F55;
  --stamp: #B0472F; --open: #2E6B4E; --cream: #FBF6EC; --cream-rule: #EADFC9; --navy: #0C2B50; --gold: #D6A64A; --gold-pale: #E8D3A3;
  --serif: "Instrument Serif", Georgia, "Times New Roman", serif;
  --sans: "Inter Tight", ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --pad-x: 40px;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ color-scheme: dark; --ground: #14110E; --ground-2: #1C1814; --ink: #EFE8DC; --ink-2: #CEC4B5; --ink-3: #A69B8A; --rule: rgba(239,232,220,.12); --teal: #57BFB3; --link: #6CCFC2; --header-bg: rgba(20,17,14,.84); }} }}
:root[data-theme="dark"] {{ color-scheme: dark; --ground: #14110E; --ground-2: #1C1814; --ink: #EFE8DC; --ink-2: #CEC4B5; --ink-3: #A69B8A; --rule: rgba(239,232,220,.12); --teal: #57BFB3; --link: #6CCFC2; --header-bg: rgba(20,17,14,.84); }}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; scroll-behavior: smooth; scroll-padding-top: 132px; }}
body {{ margin: 0; background: var(--ground); color: var(--ink); font-family: var(--sans); font-size: 17px; line-height: 1.55; overflow-x: hidden; -webkit-font-smoothing: antialiased; }}
img {{ display: block; max-width: 100%; }}
a {{ color: var(--link); }}
:focus-visible {{ outline: 2px solid var(--teal); outline-offset: 3px; border-radius: 4px; }}
.box :focus-visible {{ outline-color: var(--teal-deep); }}
.cover :focus-visible {{ outline-color: var(--gold); }}
.wrap {{ width: 100%; max-width: 1180px; margin: 0 auto; padding: 0 16px; }}
.top {{ position: sticky; top: 0; z-index: 50; background: var(--header-bg); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-bottom: 1px solid var(--rule); }}
.top .wrap {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: 64px; }}
.brand {{ display: flex; align-items: center; gap: 10px; text-decoration: none; color: var(--ink); font-weight: 700; font-size: 17px; letter-spacing: -.01em; }}
.brand img {{ width: 32px; height: 32px; border-radius: 8px; }}
.top nav {{ display: flex; gap: 22px; font-size: 15px; }}
.top nav a {{ color: var(--ink-2); text-decoration: none; white-space: nowrap; }}
.top nav a:hover {{ color: var(--teal); }}
@media (max-width: 560px) {{ .top nav a.hide-sm {{ display: none; }} }}
@media (max-width: 430px) {{ .top nav a.hide-xs {{ display: none; }} .top nav {{ gap: 16px; }} }}
/* the cover */
.cover {{ background: var(--navy); color: var(--cream); padding: 64px 0 56px; position: relative; overflow: hidden; }}
.cover .wrap {{ display: grid; grid-template-columns: minmax(0, 1fr); gap: 34px; align-items: center; }}
@media (min-width: 880px) {{ .cover .wrap {{ grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); gap: 48px; }} .cover {{ padding: 84px 0 80px; }} }}
.k {{ font: 500 11px/1 var(--mono); letter-spacing: .18em; text-transform: uppercase; color: var(--gold); }}
.cover h1 {{ font-family: var(--serif); font-weight: 400; font-size: clamp(46px, 6.4vw, 84px); line-height: .98; letter-spacing: -.02em; margin: 18px 0 0; color: var(--cream); }}
.cover h1 em {{ color: var(--gold); }}
.cover .lead {{ font-size: clamp(17px, 1.6vw, 20px); line-height: 1.55; color: rgba(251,246,236,.86); max-width: 30em; margin: 22px 0 0; }}
.ctas {{ display: flex; flex-wrap: wrap; gap: 12px; margin-top: 30px; }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 20px; border-radius: 12px; font-weight: 600; font-size: 15px; text-decoration: none; border: 1px solid transparent; }}
.btn-gold {{ background: var(--gold); color: #1B1407; }}
.btn-line {{ border-color: rgba(214,166,74,.6); color: var(--cream); }}
.btn-ink {{ background: var(--navy); color: var(--cream); }}
.btn-paper {{ border-color: var(--cream-rule); color: var(--p-ink); background: var(--paper); }}
.spread {{ position: relative; display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; padding: 18px; background: var(--cream); border-radius: 16px; box-shadow: 0 30px 60px -34px rgba(0,0,0,.7); transform: rotate(-1.2deg); }}
.spread img {{ width: 100%; height: auto; aspect-ratio: 1; object-fit: contain; transform: rotate(var(--r)); filter: drop-shadow(0 3px 6px rgba(22,17,13,.18)); }}
.spread .cap {{ grid-column: 1 / -1; font: 500 10px/1.4 var(--mono); letter-spacing: .14em; text-transform: uppercase; color: var(--p-ink-3); text-align: center; padding-top: 6px; }}
/* the finder */
.finder {{ position: sticky; top: 64px; z-index: 40; background: var(--header-bg); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-bottom: 1px solid var(--rule); }}
.finder .wrap {{ display: flex; flex-direction: column; gap: 8px; padding-top: 10px; padding-bottom: 10px; }}
.search {{ display: flex; align-items: center; gap: 10px; }}
.search input {{ flex: 1; min-width: 0; height: 44px; padding: 0 14px; border-radius: 12px; border: 1px solid var(--rule); background: var(--ground-2); color: var(--ink); font: 500 16px/1 var(--sans); }}
.search input::placeholder {{ color: var(--ink-3); }}
.search .n {{ font: 500 11px/1 var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-3); white-space: nowrap; }}
.chips {{ display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none; -webkit-overflow-scrolling: touch; padding-bottom: 2px; }}
.chips::-webkit-scrollbar {{ display: none; }}
.chip {{ flex: none; height: 34px; padding: 0 12px; border-radius: 999px; border: 1px solid var(--rule); background: transparent; color: var(--ink-2); font: 500 13px/1 var(--sans); cursor: pointer; white-space: nowrap; }}
.chip:hover {{ border-color: var(--teal); color: var(--teal); }}
.chip b {{ font-weight: 600; color: var(--ink-3); margin-left: 6px; }}
/* folders */
.folders {{ display: grid; gap: 40px; padding: 48px 0 64px; }}
.folder {{ position: relative; padding-top: 28px; display: flex; flex-direction: column; min-width: 0; }}
.folder[hidden] {{ display: none; }}
.tab {{ position: absolute; top: 0; left: 20px; z-index: 2; height: 29px; margin: 0; padding: 1px 14px 0 16px; display: inline-flex; align-items: center; border-radius: 10px 10px 0 0; font: 500 10.5px/1 var(--mono); letter-spacing: .16em; text-transform: uppercase; white-space: nowrap; background: var(--stamp); color: var(--cream); }}
.box {{ position: relative; flex: 1; border: 1px solid var(--cream-rule); border-radius: 18px 18px 6px 6px; padding: 30px var(--pad-x) 34px; background: var(--cream); color: var(--p-ink); color-scheme: light; }}
.box::after {{ content: ""; position: absolute; z-index: 3; left: 9px; right: 9px; bottom: -1px; height: 8px; background: radial-gradient(circle at 8px 8px, var(--ground) 0 5.3px, #DCCDB0 5.3px 6.3px, transparent 6.5px) 0 0 / 16px 8px repeat-x; pointer-events: none; }}
@media (max-width: 700px) {{ :root {{ --pad-x: 18px; }} }}
.head {{ display: flex; align-items: baseline; justify-content: space-between; gap: 14px; flex-wrap: wrap; }}
.h2 {{ font-family: var(--serif); font-weight: 400; font-size: clamp(30px, 3.4vw, 42px); line-height: 1.04; letter-spacing: -.01em; margin: 0; color: var(--p-ink); text-wrap: balance; }}
.h2 em {{ color: var(--stamp); }}
.count {{ font: 500 11px/1 var(--mono); letter-spacing: .16em; text-transform: uppercase; color: var(--p-ink-3); }}
.copy {{ height: 32px; padding: 0 12px; border-radius: 999px; border: 1px solid var(--cream-rule); background: var(--paper); color: var(--p-ink-2); font: 500 12.5px/1 var(--sans); cursor: pointer; }}
.copy:hover {{ border-color: var(--teal-deep); color: var(--teal-deep); }}
.prov {{ margin-top: 22px; padding-top: 18px; border-top: 1px solid var(--cream-rule); }}
.prov h3 {{ margin: 0 0 12px; font: 600 13px/1.3 var(--sans); letter-spacing: .02em; color: var(--p-ink-2); }}
.prov h3 span {{ font: 500 10.5px/1 var(--mono); letter-spacing: .12em; color: var(--p-ink-3); margin-left: 8px; }}
.grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px 10px; }}
@media (min-width: 560px) {{ .grid {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }} }}
@media (min-width: 820px) {{ .grid {{ grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 18px 14px; }} }}
.card {{ min-width: 0; text-align: center; }}
.card[hidden] {{ display: none; }}
.card img {{ width: 100%; height: auto; aspect-ratio: 1; object-fit: contain; filter: drop-shadow(0 3px 5px rgba(22,17,13,.16)); transform: rotate(var(--r, 0deg)); transition: transform .25s ease; }}
.card:hover img {{ transform: rotate(0deg) scale(1.04); }}
.card .nm {{ margin-top: 7px; font: 600 12.5px/1.25 var(--sans); color: var(--p-ink); overflow-wrap: anywhere; }}
.card .wh {{ font: 500 10.5px/1.3 var(--mono); letter-spacing: .04em; color: var(--p-ink-3); margin-top: 2px; }}
.empty {{ display: none; padding: 40px 0; text-align: center; color: var(--ink-3); }}
.empty[data-show] {{ display: block; }}
/* how + share */
.steps {{ display: grid; gap: 18px; margin-top: 22px; }}
@media (min-width: 760px) {{ .steps {{ grid-template-columns: repeat(3, 1fr); }} }}
.step .n {{ font: 500 10.5px/1 var(--mono); letter-spacing: .16em; text-transform: uppercase; color: var(--stamp); }}
.step h3 {{ font-family: var(--serif); font-weight: 400; font-size: 26px; line-height: 1.1; margin: 8px 0 6px; color: var(--p-ink); }}
.step h3 em {{ color: var(--stamp); }}
.step p {{ margin: 0; color: var(--p-ink-2); font-size: 15.5px; }}
.honest {{ margin-top: 22px; padding: 14px 16px; border: 1px dashed #CDBB98; border-radius: 12px; font-size: 14.5px; color: var(--p-ink-2); }}
.honest b {{ color: var(--open); }}
.f-navy .tab {{ background: var(--navy); color: var(--gold); border: 1px solid rgba(214,166,74,.55); border-bottom: 0; }}
.f-navy .box {{ background: var(--navy); border-color: rgba(214,166,74,.55); border-radius: 22px; color: var(--cream); color-scheme: dark; }}
.f-navy .box::after {{ display: none; }}
.f-navy .h2 {{ color: var(--cream); }} .f-navy .h2 em {{ color: var(--gold); }}
.f-navy p {{ color: var(--gold-pale); max-width: 40em; }}
footer {{ border-top: 1px solid var(--rule); padding: 30px 0 40px; }}
.foot {{ display: flex; flex-direction: column; gap: 12px; }}
.foot .tag {{ font-family: var(--serif); font-size: 22px; color: var(--ink); }}
.foot nav {{ display: flex; flex-wrap: wrap; gap: 16px; font-size: 14px; }}
.foot nav a {{ color: var(--ink-2); text-decoration: none; }}
.foot .legal {{ font-size: 13px; color: var(--ink-3); }}
.toast {{ position: fixed; left: 50%; bottom: 24px; transform: translateX(-50%) translateY(20px); opacity: 0; background: var(--ink); color: var(--ground); padding: 10px 16px; border-radius: 999px; font-size: 14px; pointer-events: none; transition: all .25s ease; z-index: 60; }}
.toast[data-on] {{ opacity: 1; transform: translateX(-50%) translateY(0); }}
@media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior: auto; }} .card img, .toast {{ transition: none; }} }}
</style>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/"><img src="/img/icon-64.png" alt="" width="32" height="32">Globeskimmers</a>
    <nav aria-label="Main">
      <a class="hide-sm" href="/#how">How it works</a>
      <a class="hide-xs" href="#how">How you earn it</a>
      <a href="#get">Get the app</a>
    </nav>
  </div>
</header>

<section class="cover" aria-labelledby="t">
  <div class="wrap">
    <div>
      <div class="k">The Philippines · {total} stamps · {len(regions)} regions</div>
      <h1 id="t">Hiding in plain sight, <em>near your hometown.</em></h1>
      <p class="lead">{total} Philippine places, from Batanes to Tawi-Tawi, drawn as passport stamps: the famous ones, and the spots you drove past all your life. Be there, and the stamp is yours. Free.</p>
      <div class="ctas" id="get">
        <a class="btn btn-gold" id="ios" href="https://apps.apple.com/us/app/globeskimmers/id6753154199">Download on the App Store</a>
        <a class="btn btn-line" id="play" href="https://play.google.com/store/apps/details?id=com.globeskimmers.app">Get it on Google Play</a>
      </div>
    </div>
    <div class="spread" aria-hidden="true">{hero_imgs}<div class="cap">Drawn by hand for the Globeskimmers passport · 2026</div></div>
  </div>
</section>

<div class="finder" role="search">
  <div class="wrap">
    <div class="search">
      <input id="q" type="search" placeholder="Find your hometown or a place — Vigan, Siargao, Bohol…" aria-label="Find your hometown or a place" autocomplete="off">
      <span class="n" id="n">{total} stamps</span>
    </div>
    <div class="chips" id="chips" aria-label="Regions"></div>
  </div>
</div>

<main class="wrap">
  <div class="folders" id="folders"></div>
  <p class="empty" id="empty">No stamp by that name yet. Try the nearest town, or the region.</p>

  <div class="folders" style="padding-top: 0">
    <section class="folder" id="how" aria-labelledby="how-t">
      <div class="tab">How you earn it</div>
      <div class="box">
        <h2 class="h2" id="how-t">Be there. <em>Stamp it.</em> Keep it.</h2>
        <div class="steps">
          <div class="step"><div class="n">01 · Be there</div><h3>Open the passport <em>at the place</em></h3><p>Your phone knows you are at Kawasan Falls, so Kawasan Falls can be stamped. One tap.</p></div>
          <div class="step"><div class="n">02 · Or bring the photo</div><h3>Your old trips <em>count too</em></h3><p>Upload the photos from your last trip. The ones taken at a stamp place earn it, dated the day you were there.</p></div>
          <div class="step"><div class="n">03 · Keep it</div><h3>Pin your photos <em>to the page</em></h3><p>Every stamp holds your own photos. Share one page, or the whole passport, with the people you choose.</p></div>
        </div>
        <div class="honest">The <b>green check</b> means you proved it: your phone was there, or your photo shows it. Nobody can buy a stamp, and nobody is stamped for a place they have not seen.</div>
      </div>
    </section>

    <section class="folder f-navy" aria-labelledby="send-t">
      <div class="tab">Send it home</div>
      <div class="box">
        <h2 class="h2" id="send-t">Know someone from <em>one of these places?</em></h2>
        <p>Send them their hometown. The link opens on this page; the app is free on iPhone and Android. Go collect your world.</p>
        <div class="ctas"><button class="btn btn-gold" type="button" id="share">Copy the link to this page</button><a class="btn btn-line" href="/">About Globeskimmers</a></div>
      </div>
    </section>
  </div>
</main>

<footer>
  <div class="wrap foot">
    <div class="tag">For the places that make you feel alive.</div>
    <nav aria-label="Legal"><a href="/legal/privacy">Privacy</a><a href="/legal/terms">Terms</a><a href="/delete-account/">Delete your account</a><a href="mailto:founder@globeskimmers.io">Contact</a></nav>
    <div class="legal">© 2026 Globeskimmers · Maiza Simeon · founder@globeskimmers.io</div>
  </div>
</footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script id="data" type="application/json">{data}</script>
<script>
(function () {{
  var D = JSON.parse(document.getElementById("data").textContent);
  var THUMB = "{THUMB}";
  var esc = function (s) {{ return String(s).replace(/[&<>"]/g, function (c) {{ return {{"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}}[c]; }}); }};
  var fold = function (s) {{ return String(s || "").normalize("NFKD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase(); }};
  var tilt = function (s) {{ var h = 0; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return ((h % 9) - 4) + "deg"; }};

  // Folders: one per region, provinces inside, the stamps as cards (thumbnails load as they scroll into view).
  var folders = document.getElementById("folders"), chips = document.getElementById("chips");
  D.regions.forEach(function (r) {{
    var byProv = {{}};
    D.stamps.forEach(function (s) {{ if (s.r === r.key) (byProv[s.p] = byProv[s.p] || []).push(s); }});
    var provs = r.provinces.map(function (p) {{
      var cards = byProv[p].map(function (s) {{
        return '<div class="card" data-k="' + esc(fold(s.n + " " + s.w + " " + s.p + " " + r.label)) + '"><img loading="lazy" decoding="async" width="180" height="180" src="' + THUMB + s.s + '.webp?r={THUMB_REV}" alt="' + esc(s.n) + ' stamp" style="--r:' + tilt(s.s) + '"><div class="nm">' + esc(s.n) + '</div><div class="wh">' + esc(s.w) + '</div></div>';
      }}).join("");
      return '<div class="prov"><h3>' + esc(p) + '<span>' + byProv[p].length + '</span></h3><div class="grid">' + cards + '</div></div>';
    }}).join("");
    var sec = document.createElement("section");
    sec.className = "folder"; sec.id = r.id; sec.setAttribute("aria-labelledby", r.id + "-t");
    sec.innerHTML = '<div class="tab">' + esc(r.label) + '</div><div class="box"><div class="head"><h2 class="h2" id="' + r.id + '-t">' + esc(r.label) + '</h2><div style="display:flex;gap:10px;align-items:center"><span class="count">' + r.count + ' stamps</span><button class="copy" type="button" data-copy="' + r.id + '">Copy link</button></div></div>' + provs + '</div>';
    folders.appendChild(sec);
    var c = document.createElement("button"); c.type = "button"; c.className = "chip"; c.innerHTML = esc(r.label) + "<b>" + r.count + "</b>";
    c.addEventListener("click", function () {{ q.value = ""; filter(""); location.hash = r.id; }});
    chips.appendChild(c);
  }});

  // Search: filters cards; a folder or province with nothing left hides.
  var q = document.getElementById("q"), n = document.getElementById("n"), empty = document.getElementById("empty");
  var cards = Array.prototype.slice.call(folders.querySelectorAll(".card"));
  function filter(v) {{
    var t = fold(v).trim(), shown = 0;
    cards.forEach(function (c) {{ var ok = !t || c.getAttribute("data-k").indexOf(t) !== -1; c.hidden = !ok; if (ok) shown++; }});
    folders.querySelectorAll(".prov").forEach(function (p) {{ p.hidden = !p.querySelector(".card:not([hidden])"); }});
    folders.querySelectorAll(".folder").forEach(function (f) {{ f.hidden = !f.querySelector(".card:not([hidden])"); }});
    n.textContent = shown + (shown === 1 ? " stamp" : " stamps");
    if (shown) empty.removeAttribute("data-show"); else empty.setAttribute("data-show", "");
  }}
  q.addEventListener("input", function () {{ filter(q.value); }});

  // Copy links: the page, or one region (the hash scrolls to its folder).
  var toast = document.getElementById("toast"), tt;
  function say(msg) {{ toast.textContent = msg; toast.setAttribute("data-on", ""); clearTimeout(tt); tt = setTimeout(function () {{ toast.removeAttribute("data-on"); }}, 1800); }}
  function copy(text) {{
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () {{ say("Link copied"); }}, function () {{ prompt("Copy this link", text); }});
    else prompt("Copy this link", text);
  }}
  var base = "https://globeskimmers.io/philippines/";
  document.getElementById("share").addEventListener("click", function () {{ copy(base + (src ? "?src=" + src : "")); }});
  folders.addEventListener("click", function (e) {{ var b = e.target.closest("[data-copy]"); if (b) copy(base + (src ? "?src=" + src : "") + "#" + b.getAttribute("data-copy")); }});

  // Store links carry the source the visitor arrived with (?src=fb-ph, ig-ph, dm, card…), the way /get does, so
  // App Store Connect (campaign ct) and Play Console (referrer) count installs by channel.
  var m = /[?&]src=([A-Za-z0-9_-]{{1,32}})/.exec(location.search), src = m ? m[1] : "ph-page";
  var medium = /^card([_-]|$)/.test(src) ? "print" : /^(fb|ig|tiktok|yt|pinterest|threads|linkedin)|^(x|li)([_-]|$)/.test(src) ? "social" : "referral";
  var APPLE_PT = "121139771";
  document.getElementById("ios").href = "https://apps.apple.com/app/apple-store/id6753154199?pt=" + APPLE_PT + "&ct=" + encodeURIComponent(src) + "&mt=8";
  document.getElementById("play").href = "https://play.google.com/store/apps/details?id=com.globeskimmers.app&referrer=" + encodeURIComponent("utm_source=" + src + "&utm_medium=" + medium);
}})();
</script>
</body>
</html>
"""
OUT.write_text(html)
print(f"wrote {OUT.relative_to(REPO)}: {total} stamps · {len(regions)} regions · {nprov} areas · {len(html)//1024} KB")
