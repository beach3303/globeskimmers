#!/usr/bin/env node
// White paper → clear pixels, for stamp art that arrives on an opaque white background (the founder's ChatGPT
// exports, 1024×1536, Philippines series 2026-11-27). The passport draws stamps as ink on paper, so the picture is
// keyed the way a multiply blend would show it: ink amount k = 255 − min(r,g,b) becomes the alpha, and the colour is
// un-multiplied so that compositing over white gives back the original pixel exactly. Then the clear margin is
// trimmed so intake.py's square step fills the frame. Transparent inputs are copied through untouched.
//
//   node scripts/stamp-art/key-white.mjs <in.png> <out.png>  [--floor 12]
//   node scripts/stamp-art/key-white.mjs --dir <in dir> <out dir>
import fs from "node:fs";
import path from "node:path";
import sharp from "sharp";

const args = process.argv.slice(2);
const floorIx = args.indexOf("--floor"); const FLOOR = floorIx >= 0 ? +args.splice(floorIx, 2)[1] : 12;

async function key(src, dst) {
  const meta = await sharp(src).metadata();
  if (meta.hasAlpha) {                      // already a stamp on clear pixels (Grok exports): leave the file alone
    fs.copyFileSync(src, dst); return { src, dst, how: "copied (already transparent)" };
  }
  const { data, info } = await sharp(src).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  for (let i = 0; i < data.length; i += 4) {
    const r = data[i], g = data[i + 1], b = data[i + 2];
    const k = 255 - Math.min(r, g, b);      // how much ink is on this pixel
    if (k < FLOOR) { data[i + 3] = 0; data[i] = data[i + 1] = data[i + 2] = 0; continue; }
    const un = (c) => Math.max(0, Math.min(255, Math.round(255 * (c - 255 + k) / k)));
    data[i] = un(r); data[i + 1] = un(g); data[i + 2] = un(b); data[i + 3] = k;
  }
  // the picture's real extent: rows and columns with at least three pixels of honest ink (alpha ≥ 40), so a stray
  // speck or a faint edge line left by the export never keeps the whole margin
  const W = info.width, H = info.height, rows = new Uint16Array(H), cols = new Uint16Array(W);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (data[(y * W + x) * 4 + 3] >= 40) { rows[y]++; cols[x]++; }
  let top = 0, bottom = H - 1, left = 0, right = W - 1;
  while (top < H && rows[top] < 3) top++; while (bottom > top && rows[bottom] < 3) bottom--;
  while (left < W && cols[left] < 3) left++; while (right > left && cols[right] < 3) right--;
  const pad = 6; top = Math.max(0, top - pad); left = Math.max(0, left - pad); bottom = Math.min(H - 1, bottom + pad); right = Math.min(W - 1, right + pad);
  const out = await sharp(data, { raw: { width: W, height: H, channels: 4 } })
    .extract({ left, top, width: right - left + 1, height: bottom - top + 1 })
    .png({ compressionLevel: 9 }).toFile(dst);
  return { src, dst, how: `keyed ${W}×${H} → ${out.width}×${out.height}` };
}

if (args[0] === "--dir") {
  const [inDir, outDir] = args.slice(1); fs.mkdirSync(outDir, { recursive: true });
  const files = fs.readdirSync(inDir).filter((f) => /\.png$/i.test(f));
  const q = [...files]; const results = [];
  await Promise.all(Array.from({ length: 4 }, async () => { while (q.length) { const f = q.shift(); results.push(await key(path.join(inDir, f), path.join(outDir, f))); } }));
  for (const r of results.sort((a, b) => a.src.localeCompare(b.src))) console.log(`${path.basename(r.src)}  ${r.how}`);
} else {
  const r = await key(args[0], args[1]); console.log(r.how);
}
