// The resolver regression: which drawing does the app show on each row, by row id and by name alone.
//   npx esbuild scripts/stamp-art/pin-audit/regress.mjs --bundle --platform=node --format=esm --alias:@=./src --outfile=<tmp>/reg.mjs
//   node <tmp>/reg.mjs <rows.json> <out.json>      rows.json: [[id, name, country, city, region], …]
// Run it before and after any change to src/lib/stampArt*.js and read every row whose answer changes. A first-thousand
// drawing that no live row shows is a stamp a newer series has knocked out (Grand Bazaar, Tottori Sand Dunes, 2026-12-28).
import fs from "node:fs";
import { stampArtSlug } from "@/lib/stampArt";
const rows = JSON.parse(fs.readFileSync(process.argv[2], "utf8")); const out = {};
for (const [id, name, country, city, region] of rows) {
  out[id] = [stampArtSlug(name, { entityId: id, country, city, region }), stampArtSlug(name, { country, city, region })];
}
fs.writeFileSync(process.argv[3], JSON.stringify(out));
console.log(Object.keys(out).length, "rows,", Object.values(out).filter((v) => v[0]).length, "with art by id");
