#!/usr/bin/env node
// 360 px WebP thumbnails of squared stamps, for the Philippines page (site/philippines, served from R2 at
// stamp-art/thumb/<slug>.webp). Needs node_modules/sharp (the same module square.mjs uses).
//
//   node scripts/stamp-art/thumbs.mjs <dir of squared PNGs> <out dir> [slug …]
//   then upload: for f in <out dir>/*.webp; do npx wrangler r2 object put "globeskimmers-media/stamp-art/thumb/$(basename $f)" --file=$f --content-type image/webp --remote; done
import fs from "node:fs"; import path from "node:path"; import sharp from "sharp";
const [dir, out, ...only] = process.argv.slice(2);
if (!dir || !out) { console.error("usage: thumbs.mjs <dir> <out dir> [slug …]"); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const want = new Set(only);
const files = fs.readdirSync(dir).filter((f) => f.endsWith(".png") && (!want.size || want.has(f.slice(0, -4))));
let n = 0;
for (const f of files) {
  await sharp(path.join(dir, f)).resize(360, 360, { fit: "contain", background: { r: 0, g: 0, b: 0, alpha: 0 } }).webp({ quality: 82 }).toFile(path.join(out, f.slice(0, -4) + ".webp"));
  n++;
}
console.log(`${n} thumbnails → ${out}`);
