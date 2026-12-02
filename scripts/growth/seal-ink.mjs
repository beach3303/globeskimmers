#!/usr/bin/env node
// The Seal inks as images for mail (mail clients drop inline SVG): site/img/seal-<tier>.png for every tier and,
// for silver, site/img/seal-silver.gif — the sheen sweeping across, as OfficialSeal.jsx animates it in the app
// (founder 2026-12-01: "it isn't that visible or shiny… can we make it shimmer more"). The geometry and stops
// are copied from OfficialSeal.jsx; change them there first. GIF89a is written by hand (no ImageMagick here).
//   node scripts/growth/seal-ink.mjs            → site/img/seal-*.png + seal-silver.gif
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url"; import { createRequire } from "node:module";
const require = createRequire(import.meta.url); const sharp = require("sharp");
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const OUT = path.join(ROOT, "site/img");
const STAR = "M10 4.6 L11.45 8.1 L15.2 8.35 L12.3 10.75 L13.25 14.4 L10 12.35 L6.75 14.4 L7.7 10.75 L4.8 8.35 L8.55 8.1 Z";
const HEART = "M10 15.6 C8.1 13.8 4.8 11.4 4.8 8.5 C4.8 6.6 6.3 5.2 8 5.2 C9 5.2 9.7 5.8 10 6.3 C10.3 5.8 11 5.2 12 5.2 C13.7 5.2 15.2 6.6 15.2 8.5 C15.2 11.4 11.9 13.8 10 15.6 Z";
const three = (c) => [[0, c[0]], [0.45, c[1]], [1, c[2]]];
const TIERS = {
  silver: { stops: [[0, "#3A424B"], [0.33, "#FFFFFF"], [0.5, "#B9C2CB"], [0.72, "#6C757E"], [1, "#EEF2F6"]] },
  gold: { stops: three(["#6B4F09", "#F2D878", "#9A7414"]) },
  burgundy: { ink: "#7A1F2B" },
  "sunshine-heart": { stops: three(["#FFC400", "#FFE565", "#FFB300"]), glyph: HEART },
  "sunshine-star": { stops: three(["#FFC400", "#FFE565", "#FFB300"]) },
};
// `a` slides the gradient along its diagonal: 0 at rest, towards -1.3 mid-sweep (OfficialSeal's keyframes).
const svg = (t, a = 0, bg = null, shadow = false) => `<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="-1 -1 22 22">
${bg ? `<rect x="-1" y="-1" width="22" height="22" fill="${bg}"/>` : ""}
<defs>${t.stops ? `<linearGradient id="f" x1="${a}" y1="0" x2="${a + 1}" y2="1">${t.stops.map(([o, c]) => `<stop offset="${o}" stop-color="${c}"/>`).join("")}</linearGradient>` : ""}
${shadow ? `<filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="0.35" stdDeviation="0.45" flood-color="#12161A" flood-opacity="0.38"/></filter>` : ""}</defs>
<g ${shadow ? 'filter="url(#s)"' : ""}><circle cx="10" cy="10" r="8.6" fill="none" stroke="${t.stops ? "url(#f)" : t.ink}" stroke-width="1.7" stroke-dasharray="2.4 1.6" stroke-linecap="round"/><path d="${t.glyph || STAR}" fill="${t.stops ? "url(#f)" : t.ink}"/></g></svg>`;

for (const [tier, t] of Object.entries(TIERS)) await sharp(Buffer.from(svg(t))).png().toFile(path.join(OUT, `seal-${tier}.png`));

// ── the silver GIF: 64px frames on the letter's cream, the same rest/sweep/return timing as the app ──
const SIZE = 64, CREAM = "#FBF6EC";
const keyA = (p) => (p < 0.55 ? 0 : p < 0.8 ? -1.3 * ((p - 0.55) / 0.25) : -1.3 * (1 - (p - 0.8) / 0.2));   // x1 over one 3.6 s loop
const N = 36, DELAY = 10;   // 36 frames × 100 ms = 3.6 s
const frames = [];
for (let i = 0; i < N; i++) {
  const { data } = await sharp(Buffer.from(svg(TIERS.silver, keyA(i / N), CREAM, true))).resize(SIZE, SIZE).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  frames.push(data);
}
// Palette: median cut over every pixel of every frame, 255 colours + none spare (opaque image, no transparency).
const px = []; for (const f of frames) for (let i = 0; i < f.length; i += 3) px.push([f[i], f[i + 1], f[i + 2]]);
const cut = (list, n) => {
  if (n === 1 || list.length === 0) { const m = [0, 1, 2].map((k) => Math.round(list.reduce((s, p) => s + p[k], 0) / Math.max(1, list.length))); return [m]; }
  const rng = [0, 1, 2].map((k) => { let lo = 255, hi = 0; for (const p of list) { if (p[k] < lo) lo = p[k]; if (p[k] > hi) hi = p[k]; } return hi - lo; });
  const k = rng.indexOf(Math.max(...rng)); list.sort((a, b) => a[k] - b[k]);
  const mid = list.length >> 1; return [...cut(list.slice(0, mid), n >> 1), ...cut(list.slice(mid), n - (n >> 1))];
};
const pal = cut(px, 256).slice(0, 256);
const nearest = new Map();
const idx = (r, g, b) => { const key = (r << 16) | (g << 8) | b; let v = nearest.get(key); if (v !== undefined) return v; let best = 0, bd = 1e9; for (let i = 0; i < pal.length; i++) { const d = (pal[i][0] - r) ** 2 + (pal[i][1] - g) ** 2 + (pal[i][2] - b) ** 2; if (d < bd) { bd = d; best = i; } } nearest.set(key, best); return best; };
// LZW, GIF flavour (min code size 8, clear/eoi codes, 12-bit cap).
const lzw = (pixels) => {
  const out = []; let cur = 0, bits = 0;
  const emit = (code, size) => { cur |= code << bits; bits += size; while (bits >= 8) { out.push(cur & 255); cur >>= 8; bits -= 8; } };
  const CLEAR = 256, EOI = 257; let dict = new Map(), next = 258, size = 9;
  emit(CLEAR, size);
  let w = pixels[0];
  for (let i = 1; i < pixels.length; i++) {
    const c = pixels[i], k = w * 4096 + c;
    if (dict.has(k)) { w = dict.get(k); continue; }
    emit(w, size); dict.set(k, next++);
    if (next === 4097) { emit(CLEAR, size); dict = new Map(); next = 258; size = 9; } else if (next > (1 << size)) size++;
    w = c;
  }
  emit(w, size); emit(EOI, size); if (bits > 0) out.push(cur & 255);
  return out;
};
const bytes = [];
const u16 = (v) => bytes.push(v & 255, (v >> 8) & 255);
bytes.push(...Buffer.from("GIF89a")); u16(SIZE); u16(SIZE); bytes.push(0xF7, 0, 0);   // global palette, 256 colours
for (let i = 0; i < 256; i++) { const c = pal[i] || [0, 0, 0]; bytes.push(c[0], c[1], c[2]); }
bytes.push(0x21, 0xFF, 0x0B, ...Buffer.from("NETSCAPE2.0"), 0x03, 0x01, 0, 0, 0);   // loop forever
for (const f of frames) {
  bytes.push(0x21, 0xF9, 0x04, 0x00); u16(DELAY); bytes.push(0, 0);   // graphic control: no disposal, no transparency
  bytes.push(0x2C); u16(0); u16(0); u16(SIZE); u16(SIZE); bytes.push(0);   // image descriptor, global palette
  const ix = new Array(SIZE * SIZE); for (let i = 0, j = 0; i < f.length; i += 3, j++) ix[j] = idx(f[i], f[i + 1], f[i + 2]);
  bytes.push(8); const data = lzw(ix);
  for (let i = 0; i < data.length; i += 255) { const chunk = data.slice(i, i + 255); bytes.push(chunk.length, ...chunk); }
  bytes.push(0);
}
bytes.push(0x3B);
fs.writeFileSync(path.join(OUT, "seal-silver.gif"), Buffer.from(bytes));
console.log("inks →", Object.keys(TIERS).map((t) => `seal-${t}.png`).join(" "), "+ seal-silver.gif", `(${N} frames, ${bytes.length} bytes)`);

// A board for the eye: old brushed silver vs the new polished one, small and big, on cream and on dark.
const OLD = { stops: three(["#5F666E", "#E8ECF1", "#8F979F"]) };
const cell = async (t, bg, w, shadow) => sharp(Buffer.from(svg(t, 0, bg, shadow))).resize(w, w).png().toBuffer();
const row = async (bg, shadow) => {
  const tiles = await Promise.all([cell(OLD, bg, 26, false), cell(OLD, bg, 96, false), cell(TIERS.silver, bg, 26, shadow), cell(TIERS.silver, bg, 96, shadow)]);
  return sharp({ create: { width: 560, height: 140, channels: 3, background: bg } })
    .composite([{ input: tiles[0], left: 40, top: 57 }, { input: tiles[1], left: 100, top: 22 }, { input: tiles[2], left: 320, top: 57 }, { input: tiles[3], left: 380, top: 22 }]).png().toBuffer();
};
const board = await sharp({ create: { width: 560, height: 280, channels: 3, background: "#FFFFFF" } })
  .composite([{ input: await row(CREAM, true), left: 0, top: 0 }, { input: await row("#1B1F24", false), left: 0, top: 140 }]).png().toFile(path.join(process.env.BOARD_DIR || OUT, "silver-before-after.png"));
console.log("board → silver-before-after.png (left: before, right: after)");
