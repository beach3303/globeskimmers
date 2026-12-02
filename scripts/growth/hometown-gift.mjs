#!/usr/bin/env node
// The hometown-stamp gift (the next-300 plan, engine 1): one creator's place, drawn, on a cream card with
// one line from the founder — sent in a DM as a present, not a pitch. Three files per place (founder,
// 2026-12-01: "yes story and post version"):
//
//   node scripts/growth/hometown-gift.mjs <slug> [<slug> …]
//     → Claude outputs/gifts/<slug>-post.jpg    1080×1080, shows whole in an Instagram or Facebook message
//     → Claude outputs/gifts/<slug>-story.jpg   1080×1920, the story / reel cover, safe zones kept clear
//     → Claude outputs/gifts/<slug>-stamp.png   the stamp itself on a clear background, for their own photo
//
// The place name and where come from the Philippine numbering list (scripts/stamp-art/philippines/) or the
// extras on the /philippines page; the art is the live PNG on R2. Needs Chrome and sharp (node_modules).
import fs from "node:fs"; import path from "node:path"; import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url"; import { createRequire } from "node:module";
const require = createRequire(import.meta.url); const sharp = require("sharp");
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const ART = "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art";
const REV = "2026-12-01";
const OUT = path.join(ROOT, "Claude outputs/gifts"); fs.mkdirSync(OUT, { recursive: true });
const num = JSON.parse(fs.readFileSync(path.join(ROOT, "scripts/stamp-art/philippines/numbering-2026-11-13.json"), "utf8"));
const EXTRA = { boracay: { name: "Boracay", where: "Malay, Aklan" }, coron: { name: "Coron", where: "Coron, Palawan" }, "el-nido": { name: "El Nido", where: "El Nido, Palawan" }, sagada: { name: "Sagada", where: "Mountain Province" }, siargao: { name: "Siargao", where: "General Luna, Surigao del Norte" }, "pinatubo-lahar-canyon": { name: "Pinatubo Lahar Canyon", where: "Capas, Tarlac" } };
const esc = (t) => String(t).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
const slugs = process.argv.slice(2); if (!slugs.length) { console.error("usage: hometown-gift.mjs <slug> …"); process.exit(1); }

// One page, two sizes. The story keeps 300px clear top and bottom (Instagram's own chrome sits there).
const page = (p, slug, stampFile, story) => `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@500;600&family=JetBrains+Mono:wght@500&display=swap"><style>
html,body{margin:0;width:1080px;height:${story ? 1920 : 1080}px;overflow:hidden;background:#FBF6EC;font-family:'Inter Tight',sans-serif}
.card{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;text-align:center;padding:${story ? "300px 70px 300px" : "64px 70px 54px"};box-sizing:border-box}
.k{font:500 ${story ? 17 : 15}px/1 'JetBrains Mono',monospace;letter-spacing:.22em;text-transform:uppercase;color:#736657}
.stamp{width:${story ? 820 : 640}px;height:${story ? 820 : 640}px;margin:${story ? "40px 0 20px" : "14px 0 6px"};display:grid;place-items:center}
.stamp img{max-width:100%;max-height:100%;transform:rotate(-4deg);filter:drop-shadow(0 14px 24px rgba(22,17,13,.22))}
h1{font-family:'Instrument Serif',serif;font-weight:400;font-size:${story ? 78 : 62}px;line-height:1.02;letter-spacing:-.015em;margin:0;color:#16110D}
h1 em{color:#B0472F}
.wh{font:500 ${story ? 19 : 17}px/1 'JetBrains Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#736657;margin-top:${story ? 18 : 14}px}
.sig{font-family:'Instrument Serif',serif;font-style:italic;font-size:${story ? 36 : 30}px;color:#3A3128;margin-top:auto}
.sig small{display:block;font-family:'JetBrains Mono',monospace;font-style:normal;font-size:${story ? 14 : 12}px;letter-spacing:.16em;text-transform:uppercase;color:#736657;margin-top:${story ? 12 : 8}px}
</style></head><body><div class="card">
<div class="k">Drawn for the Globeskimmers passport · 2026</div>
<div class="stamp"><img src="file://${stampFile}"></div>
<h1>We drew <em>your ${esc(p.name)}.</em></h1><div class="wh">${esc(p.where)}</div>
<div class="sig">It's in the passport now. Be there, and it's yours.<small>— Maiza · globeskimmers.io/philippines</small></div>
</div></body></html>`;

for (const slug of slugs) {
  const p = num[slug] ? { name: num[slug].name, where: `${num[slug].where}, ${num[slug].province}` } : EXTRA[slug];
  if (!p) { console.error("unknown slug:", slug); continue; }
  const res = await fetch(`${ART}/${slug}.png?r=${REV}`, { headers: { "User-Agent": "Mozilla/5.0" } });
  if (!res.ok) { console.error("no art on R2 for", slug, res.status); continue; }
  const raw = Buffer.from(await res.arrayBuffer());
  // The stamp itself: trimmed to the ink, a little clear margin, as drawn (no shadow, no tilt) so it sits on any photo.
  const stampOut = path.join(OUT, `${slug}-stamp.png`);
  await sharp(raw).trim({ threshold: 8 }).extend({ top: 40, bottom: 40, left: 40, right: 40, background: { r: 0, g: 0, b: 0, alpha: 0 } }).png({ compressionLevel: 9 }).toFile(stampOut);
  for (const story of [false, true]) {
    const hp = path.join(OUT, `.${slug}-${story ? "story" : "post"}.html`); fs.writeFileSync(hp, page(p, slug, stampOut, story));
    const png = path.join(OUT, `.${slug}-${story ? "story" : "post"}.png`);
    execFileSync(CH, ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", `--window-size=1080,${story ? 1920 : 1080}`, "--virtual-time-budget=6000", `--screenshot=${png}`, `file://${hp}`], { stdio: "ignore" });
    await sharp(png).jpeg({ quality: 90, mozjpeg: true }).toFile(path.join(OUT, `${slug}-${story ? "story" : "post"}.jpg`));
    fs.unlinkSync(hp); fs.unlinkSync(png);
  }
  console.log("gift →", `Claude outputs/gifts/${slug}-{post.jpg,story.jpg,stamp.png}`);
}
