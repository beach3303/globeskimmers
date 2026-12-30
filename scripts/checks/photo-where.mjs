#!/usr/bin/env node
// LOCKED by the founder, 2026-12-30: "Ensure that it is locked, nobody's able to change it even myself that we
// should be able to read all the location of all photo files and movie files moving forward."
//
// This check proves, on real files, that the app still reads where and when every kind of photo and clip was
// taken. It runs before EVERY build (package.json "prebuild"), so a build, a store release or an OTA cannot be
// made while one of these fails. The files in ./photo-where/fixtures all carry one known place and time
// (Big Bear Lake village, 34.2439 N 116.9114 W, 2026-12-25 14:03:11) or, the "plain" ones, nothing.
//
// DO NOT delete a case, loosen an expectation, skip this script or take it out of "prebuild". Adding a kind
// of file is always welcome: add its fixture and its line. The only way to change the rule is the founder
// saying, in these words, "unlock the photo location rule".
//
//   npm run photo-check
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { readPhotoExif, readMovieWhere } from "../../src/lib/photoExif.js";
import { readFileSync } from "node:fs";

const DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), "photo-where", "fixtures");
const LAT = 34.2439, LNG = -116.9114, WHEN = "2026-12-25T14:03:11";
const blob = (name, type = "") => new Blob([fs.readFileSync(path.join(DIR, name))], { type });
const near = (a, b) => a != null && Math.abs(a - b) < 0.0006;

// [what it is, the file, the type the phone reports ("" = none), location expected, date expected]
const CASES = [
  ["JPEG, Exif", "exif.jpg", "image/jpeg", true, true],
  ["JPEG, location only in XMP (an editor's export)", "xmp.jpg", "image/jpeg", true, true],
  ["HEIC, the iPhone's own format", "exif.heic", "image/heic", true, true],
  ["HEIC handed over with no type", "exif.heic", "", true, true],
  ["PNG, Exif chunk before the picture", "exif-before.png", "image/png", true, true],
  ["PNG, Exif chunk after the picture", "exif-after.png", "image/png", true, true],
  ["PNG, XMP", "xmp.png", "image/png", true, true],
  ["WebP, Exif chunk", "exif.webp", "image/webp", true, true],
  ["WebP, XMP", "xmp.webp", "image/webp", true, true],
  ["TIFF (and DNG, the same layout)", "exif.tiff", "image/tiff", true, true],
  ["MOV clip, an iPhone's location and date lines", "iphone.mov", "video/quicktime", true, true],
  ["MOV clip handed over with no type", "iphone.mov", "", true, true],
  ["MP4 clip, Android's location line", "android.mp4", "video/mp4", true, false],
  // Nothing in the file: the answer must stay "none", never a guess.
  ["JPEG with nothing (a forwarded copy)", "plain.jpg", "image/jpeg", false, false],
  ["PNG with nothing (a screenshot)", "plain.png", "image/png", false, false],
  ["HEIC with nothing", "plain.heic", "image/heic", false, false],
  ["MP4 clip with nothing", "plain.mp4", "video/mp4", false, false],
];

let failed = 0;
const say = (ok, label, got) => { if (!ok) failed++; console.log(`${ok ? "ok  " : "FAIL"} ${label.padEnd(52)} ${got}`); };
const show = (r) => (r ? `${r.lat == null ? "no location" : "location"} · ${r.taken_at || "no date"}` : "none");

for (const [label, file, type, loc, date] of CASES) {
  let r, err = null;
  try { r = await readPhotoExif(blob(file, type)); } catch (e) { err = e; }
  const okLoc = loc ? !!r && near(r.lat, LAT) && near(r.lng, LNG) : !r || r.lat == null;
  const okDate = date ? !!r && r.taken_at === WHEN : !r || !r.taken_at;
  say(!err && okLoc && okDate, label, err ? `threw: ${err.message}` : show(r));
}

// A clip whose index sits at the END of a file too big to read whole (the camera's usual layout).
{
  const atom = (t, d) => { const b = Buffer.alloc(8 + d.length); b.writeUInt32BE(8 + d.length, 0); b.write(t, 4, "latin1"); d.copy(b, 8); return b; };
  const moov = atom("moov", atom("meta", Buffer.from("com.apple.quicktime.location.ISO6709\x00+34.2439-116.9114+2058.000/\x00com.apple.quicktime.creationdate\x002026-12-25T14:03:11-0800", "latin1")));
  const big = new Blob([atom("ftyp", Buffer.from("qt  \x00\x00\x00\x00qt  ", "latin1")), atom("mdat", Buffer.alloc(9 * 1024 * 1024)), moov], { type: "video/quicktime" });
  for (const [label, read] of [["MOV clip, index at the end of a 9 MB file", readPhotoExif], ["the same clip through the clip reader", readMovieWhere]]) {
    let r, err = null;
    try { r = await read(big); } catch (e) { err = e; }
    say(!err && !!r && near(r.lat, LAT) && near(r.lng, LNG) && r.taken_at === WHEN, label, err ? `threw: ${err.message}` : show(r));
  }
}

// Broken files never throw: the form must keep working.
for (const cut of [0, 5, 40, 300]) {
  let r = null, err = null;
  try { r = await readPhotoExif(new Blob([fs.readFileSync(path.join(DIR, "exif.heic")).subarray(0, cut)], { type: "image/heic" })); } catch (e) { err = e; }
  say(!err && (r === null || typeof r === "object"), `a HEIC cut off after ${cut} bytes: no error`, err ? `threw: ${err.message}` : show(r));
}

// The clip reader the app uses must be this one, and the lock must still be wired into every build.
{
  const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
  const clips = readFileSync(path.join(root, "src/lib/clips.js"), "utf8");
  say(/readMovieWhere\(file\)/.test(clips) && /from "@\/lib\/photoExif"/.test(clips), "clips are read by this same reader (src/lib/clips.js)", "");
  const pkg = JSON.parse(readFileSync(path.join(root, "package.json"), "utf8"));
  say(/photo-check/.test(pkg.scripts?.prebuild || ""), 'the check runs before every build (package.json "prebuild")', pkg.scripts?.prebuild || "missing");
  say(CASES.length >= 17, "no case has been removed (17 or more)", String(CASES.length));
}

if (failed) {
  console.error(`\nphoto-check: ${failed} FAILED. The app must read the location and date of every kind of photo and clip`);
  console.error("(locked by the founder, 2026-12-30). Fix src/lib/photoExif.js; do not change this check.");
  process.exit(1);
}
console.log("\nphoto-check: every kind of photo and clip still gives its location and date.");
