#!/usr/bin/env node
// A stamp exported on an opaque black card (Grok, 2026-12-20: Kujukushima, Kushiro Marsh) → the same stamp on clear pixels.
// Flood-fills from the image border through near-black pixels only, so dark ink inside the stamp is never touched.
//   node scripts/stamp-art/key-black.mjs <in.png> <out.png> [threshold=48]
import sharp from "sharp";
const [src, dst, th = "48"] = process.argv.slice(2);
if (!src || !dst) { console.error("usage: key-black.mjs <in.png> <out.png> [threshold]"); process.exit(1); }
const { data, info } = await sharp(src).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
const W = info.width, H = info.height, T = +th, seen = new Uint8Array(W * H), stack = [];
const dark = (i) => data[i * 4] < T && data[i * 4 + 1] < T && data[i * 4 + 2] < T && data[i * 4 + 3] > 0;
const push = (x, y) => { if (x < 0 || y < 0 || x >= W || y >= H) return; const i = y * W + x; if (!seen[i] && (dark(i) || data[i * 4 + 3] === 0)) { seen[i] = 1; stack.push(i); } };
for (let x = 0; x < W; x++) { push(x, 0); push(x, H - 1); }
for (let y = 0; y < H; y++) { push(0, y); push(W - 1, y); }
let n = 0;
while (stack.length) { const i = stack.pop(), x = i % W, y = (i / W) | 0; if (data[i * 4 + 3]) { data[i * 4 + 3] = 0; n++; } push(x + 1, y); push(x - 1, y); push(x, y + 1); push(x, y - 1); }
await sharp(data, { raw: { width: W, height: H, channels: 4 } }).png().toFile(dst);
console.log(`${src.split("/").pop()}: ${n} black pixels → clear`);
