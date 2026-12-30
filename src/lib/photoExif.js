// LOCKED by the founder, 2026-12-30: "we should be able to read all the location of all photo files and
// movie files moving forward … nobody's able to change it even myself". Every kind of file read below must
// keep reading. `npm run photo-check` (scripts/checks/photo-where.mjs) proves it on real files and runs
// before EVERY build, so an app that cannot read one of them cannot be built or sent to phones. Add kinds
// freely; never remove one, and never loosen that check, unless she says "unlock the photo location rule".
//
// photoExif — read a photo's (or a clip's) own location tag and capture time from the
// ORIGINAL file, before resizePhoto strips all metadata (founder, 2026-09-28:
// photo proof for passport stamps). Returns { lat, lng, taken_at } or null.
// Only these three values ever leave the device, and the worker uses them for
// one yes/no check without storing them. JPEG and HEIC/HEIF. iOS hands the WEB
// picker a JPEG and may remove the location, so "no location" is a normal
// answer there, not an error. The phone's own picker (2026-11-21) hands over
// the original file, and an iPhone's original is HEIC unless its camera is set
// to "Most Compatible": until 2026-12-30 this read JPEG only, so those photos
// came back with no location and no date and could only be proven by what the
// picture shows (a member's Big Bear Lake photos, refused seven times).
export async function readPhotoExif(file) {
  try {
    if (!file || typeof file.slice !== "function") return null;
    const buf = await file.slice(0, 256 * 1024).arrayBuffer();
    const v = new DataView(buf);
    if (v.byteLength < 12) return null;
    // Every kind of file that can say where it was taken (founder, 2026-12-30: "read location from all types
    // of files that's possible"): JPEG, HEIC/HEIF/AVIF, PNG, WebP, TIFF/DNG, and MP4/MOV clips. A screenshot,
    // a forwarded copy or a PDF carries no location: that stays "none".
    const kind = String(file.type || "");
    const brand = v.getUint32(4) === 0x66747970 ? ascii4(v, 8) : "";
    const movieAtom = ["moov", "mdat", "wide", "free", "skip"].includes(ascii4(v, 4));
    if (kind.startsWith("video/") || movieAtom || (brand && !/^(hei[cxms]|hev[cxms]|mif1|msf1|avif|avis)$/.test(brand) && !kind.startsWith("image/"))) return await readMovieWhere(file);
    if (brand) return await readHeifExif(file);
    if (v.getUint32(0) === 0x89504e47) return await readPngWhere(file);
    if (v.getUint32(0) === 0x52494646 && ascii4(v, 8) === "WEBP") return await readWebpWhere(file);
    if (v.getUint32(0) === 0x49492a00 || v.getUint32(0) === 0x4d4d002a) return parseTiff(new DataView(await file.slice(0, 1024 * 1024).arrayBuffer()), 0);
    if (v.getUint16(0) !== 0xffd8) return scanWhere(new DataView(await file.slice(0, 1024 * 1024).arrayBuffer()));
    // JPEG: the Exif segment, and the XMP segment for what Exif does not say (an export from an editor).
    let exif = null, xmp = null;
    let off = 2;
    while (off + 10 < v.byteLength) {
      const marker = v.getUint16(off);
      if ((marker & 0xff00) !== 0xff00) break;
      const len = v.getUint16(off + 2);
      if (marker === 0xffe1 && v.getUint32(off + 4) === 0x45786966 && !exif) { try { exif = parseTiff(v, off + 10); } catch { exif = null; } }
      else if (marker === 0xffe1 && !xmp && latin1(v, off + 4, 28).startsWith("http://ns.adobe.com/xap/1.0/")) xmp = parseXmp(latin1(v, off + 4, len - 2));
      if (marker === 0xffda) break; // start of image data — nothing ahead
      off += 2 + len;
    }
    return merge(exif, xmp);
  } catch { return null; }
}

const ascii4 = (v, o) => (o + 4 <= v.byteLength ? String.fromCharCode(v.getUint8(o), v.getUint8(o + 1), v.getUint8(o + 2), v.getUint8(o + 3)) : "");
const latin1 = (v, o, n) => { let t = ""; const end = Math.min(v.byteLength, o + Math.max(0, n)); for (let i = o; i < end; i++) t += String.fromCharCode(v.getUint8(i)); return t; };
// What one block says first, the other for what it leaves out.
function merge(a, b) {
  if (!a) return b || null;
  if (!b) return a;
  const out = { lat: a.lat ?? b.lat ?? null, lng: a.lat != null ? a.lng : b.lng ?? null, taken_at: a.taken_at || b.taken_at || null };
  return out.lat == null && !out.taken_at ? null : out;
}

// XMP (the text block editors and some cameras write): exif:GPSLatitude="34,14.634N" or 34,14,38.04N or a
// plain decimal; the capture time under one of three names.
function parseXmp(s) {
  const pick = (name) => { const m = new RegExp(`${name}\\s*=\\s*["']([^"']+)["']|<${name}[^>]*>([^<]+)<`).exec(s); return m ? String(m[1] || m[2]).trim() : null; };
  const coord = (t) => {
    const m = /^([+-]?\d+(?:\.\d+)?)(?:,\s*(\d+(?:\.\d+)?))?(?:,\s*(\d+(?:\.\d+)?))?\s*([NSEW])?$/i.exec(String(t || "").trim());
    if (!m) return null;
    const val = Math.abs(Number(m[1])) + (Number(m[2]) || 0) / 60 + (Number(m[3]) || 0) / 3600;
    return /[SW]/i.test(m[4] || "") || Number(m[1]) < 0 ? -val : val;
  };
  const lat = coord(pick("exif:GPSLatitude")), lng = coord(pick("exif:GPSLongitude"));
  const d = pick("exif:DateTimeOriginal") || pick("xmp:CreateDate") || pick("photoshop:DateCreated");
  const takenAt = d && /^\d{4}-\d{2}-\d{2}/.test(d) ? `${d.slice(0, 10)}T${/T\d{2}:\d{2}:\d{2}/.test(d) ? d.slice(11, 19) : "00:00:00"}` : null;
  const ok = Number.isFinite(lat) && Number.isFinite(lng) && Math.abs(lat) <= 90 && Math.abs(lng) <= 180 && !(lat === 0 && lng === 0);
  return ok || takenAt ? { lat: ok ? lat : null, lng: ok ? lng : null, taken_at: takenAt } : null;
}

// A file of some other kind: an Exif block or an XMP block anywhere in its first megabyte.
function scanWhere(v) {
  let exif = null;
  for (let i = 0; i + 12 < v.byteLength && !exif; i++) {
    if (v.getUint8(i) !== 0x45 || v.getUint32(i) !== 0x45786966 || v.getUint16(i + 4) !== 0) continue;
    const order = v.getUint16(i + 6), magic = v.getUint16(i + 8);
    if (!((order === 0x4d4d && magic === 0x002a) || (order === 0x4949 && magic === 0x2a00))) continue;
    try { exif = parseTiff(v, i + 6); } catch { exif = null; }
  }
  if (exif && exif.lat != null && exif.taken_at) return exif;
  const text = latin1(v, 0, v.byteLength);
  const x = text.indexOf("<x:xmpmeta");
  return merge(exif, x >= 0 ? parseXmp(text.slice(x, x + 262144)) : null);
}

// PNG: an "eXIf" chunk holds the Exif block as it is; an "iTXt" chunk named XML:com.adobe.xmp holds XMP.
// The chunks are walked by their own lengths, so one after the picture data is found too.
async function readPngWhere(file) {
  let exif = null, xmp = null;
  for (let off = 8, n = 0; off + 12 <= file.size && n < 4000 && !(exif && xmp); n++) {
    const h = new DataView(await file.slice(off, off + 8).arrayBuffer());
    if (h.byteLength < 8) break;
    const len = h.getUint32(0), type = ascii4(h, 4);
    if (type === "eXIf" || type === "iTXt") {
      const d = new DataView(await file.slice(off + 8, off + 8 + Math.min(len, 1024 * 1024)).arrayBuffer());
      if (type === "eXIf") { try { exif = parseTiff(d, 0); } catch { exif = null; } }
      else if (latin1(d, 0, 17) === "XML:com.adobe.xmp") xmp = parseXmp(latin1(d, 0, d.byteLength));
    }
    if (type === "IEND") break;
    off += 12 + len;
  }
  return merge(exif, xmp);
}

// WebP: a RIFF file whose "EXIF" chunk is the Exif block (with or without its six-byte header) and whose
// "XMP " chunk is XMP. Chunk sizes are little-endian and padded to an even length.
async function readWebpWhere(file) {
  let exif = null, xmp = null;
  for (let off = 12, n = 0; off + 8 <= file.size && n < 4000 && !(exif && xmp); n++) {
    const h = new DataView(await file.slice(off, off + 8).arrayBuffer());
    if (h.byteLength < 8) break;
    const type = ascii4(h, 0), len = h.getUint32(4, true);
    if (type === "EXIF" || type === "XMP ") {
      const d = new DataView(await file.slice(off + 8, off + 8 + Math.min(len, 1024 * 1024)).arrayBuffer());
      if (type === "EXIF") { try { exif = parseTiff(d, d.byteLength > 6 && d.getUint32(0) === 0x45786966 ? 6 : 0); } catch { exif = null; } }
      else xmp = parseXmp(latin1(d, 0, d.byteLength));
    }
    off += 8 + len + (len % 2);
  }
  return merge(exif, xmp);
}

// MP4 and MOV clips: the camera writes where it was as one line, "+34.2439-116.9114+2058.000/", and when as
// "2026-12-25T14:03:11-0800", in the clip's index, which sits at the start or the end of the file
// (src/lib/clips.js reads a picked clip the same way; the phone's own picker reads it natively).
export async function readMovieWhere(file) {
  const MAX = 4 * 1024 * 1024;
  const parts = file.size > 2 * MAX ? [file.slice(0, MAX), file.slice(file.size - MAX)] : [file];
  let lat = null, lng = null, takenAt = null;
  for (const part of parts) {
    const b = new Uint8Array(await part.arrayBuffer());
    let t = "";
    for (let i = 0; i < b.length; i += 65536) t += String.fromCharCode.apply(null, b.subarray(i, i + 65536));
    if (lat == null) {
      const m = /([+-]\d{1,2}\.\d{2,})([+-]\d{1,3}\.\d{2,})(?:[+-]\d+(?:\.\d+)?)?\//.exec(t);
      if (m) { lat = Number(m[1]); lng = Number(m[2]); }
    }
    if (!takenAt) {
      const d = /(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.\d+)?[+-]\d{2}:?\d{2}/.exec(t);
      if (d) takenAt = d[1];
    }
    if (lat != null && takenAt) break;
  }
  const ok = Number.isFinite(lat) && Number.isFinite(lng) && Math.abs(lat) <= 90 && Math.abs(lng) <= 180 && !(lat === 0 && lng === 0);
  return ok || takenAt ? { lat: ok ? lat : null, lng: ok ? lng : null, taken_at: takenAt } : null;
}

// HEIC / HEIF: the Exif block is an item of the file's "meta" box. The item typed "Exif" is named in
// "iinf", its place in the file is in "iloc", and the block opens with the count of bytes before its
// TIFF header. A file laid out some other way is searched for the Exif header itself.
async function readHeifExif(file) {
  const v = new DataView(await file.slice(0, 1024 * 1024).arrayBuffer());
  const str = (o) => String.fromCharCode(v.getUint8(o), v.getUint8(o + 1), v.getUint8(o + 2), v.getUint8(o + 3));
  const uint = (o, n) => { let x = 0; for (let i = 0; i < n; i++) x = x * 256 + v.getUint8(o + i); return x; };
  try {
    let meta = null;
    for (let off = 0; off + 8 <= v.byteLength;) {
      let size = v.getUint32(off), hdr = 8;
      if (size === 1) { size = uint(off + 8, 8); hdr = 16; } else if (size === 0) size = v.byteLength - off;
      if (size < hdr) break;
      if (str(off + 4) === "meta") { meta = [off + hdr + 4, Math.min(off + size, v.byteLength)]; break; }   // a full box: 4 bytes of version and flags
      off += size;
    }
    let exifId = null, iloc = null, idat = 0;
    for (let o = meta ? meta[0] : Infinity; o + 8 <= (meta ? meta[1] : 0);) {
      const size = v.getUint32(o), type = str(o + 4);
      if (size < 8) break;
      if (type === "iinf") {
        for (let p = o + 12 + (v.getUint8(o + 8) === 0 ? 2 : 4); p + 8 <= o + size;) {
          const s = v.getUint32(p);
          if (s < 8) break;
          const ver = v.getUint8(p + 8);
          if (str(p + 4) === "infe" && ver >= 2) {
            const idLen = ver === 2 ? 2 : 4;
            if (str(p + 12 + idLen + 2) === "Exif") exifId = uint(p + 12, idLen);
          }
          p += s;
        }
      } else if (type === "iloc") iloc = o;
      else if (type === "idat") idat = o + 8;
      o += size;
    }
    if (exifId != null && iloc != null) {
      const ver = v.getUint8(iloc + 8);
      const b1 = v.getUint8(iloc + 12), b2 = v.getUint8(iloc + 13);
      const offSize = b1 >> 4, lenSize = b1 & 15, baseSize = b2 >> 4, idxSize = ver === 1 || ver === 2 ? b2 & 15 : 0;
      const idSize = ver < 2 ? 2 : 4;
      let p = iloc + 14;
      const count = uint(p, idSize); p += idSize;
      for (let i = 0; i < count; i++) {
        const id = uint(p, idSize); p += idSize;
        let method = 0;
        if (ver === 1 || ver === 2) { method = uint(p, 2) & 15; p += 2; }
        p += 2;   // data reference
        const base = uint(p, baseSize); p += baseSize;
        const extents = uint(p, 2); p += 2;
        let first = null;
        for (let e = 0; e < extents; e++) {
          p += idxSize;
          const eo = uint(p, offSize); p += offSize;
          const el = uint(p, lenSize); p += lenSize;
          if (e === 0) first = [eo, el];
        }
        if (id !== exifId || !first) continue;
        const at = (method === 1 ? idat : 0) + base + first[0];
        const d = new DataView(await file.slice(at, at + Math.min(first[1] || 262144, 524288)).arrayBuffer());
        const t = 4 + d.getUint32(0);   // the bytes before the TIFF header, "Exif\0\0" as a rule
        const order = d.getUint16(t);
        if (order === 0x4949 || order === 0x4d4d) { const r = parseTiff(d, t); if (r) return r; }
        break;
      }
    }
  } catch { /* an odd layout: look for the header below */ }
  return scanWhere(v);   // an Exif or XMP block anywhere in the first megabyte
}

function parseTiff(v, t) {
  const le = v.getUint16(t) === 0x4949;
  const u16 = (o) => v.getUint16(t + o, le);
  const u32 = (o) => v.getUint32(t + o, le);
  const ifd = (o) => {
    const n = u16(o), out = {};
    for (let i = 0; i < n; i++) { const e = o + 2 + i * 12; out[u16(e)] = { count: u32(e + 4), at: e + 8 }; }
    return out;
  };
  const ascii = (ent) => {
    const o = ent.count > 4 ? u32(ent.at) : ent.at;
    let s = "";
    for (let i = 0; i < ent.count - 1; i++) s += String.fromCharCode(v.getUint8(t + o + i));
    return s;
  };
  const rational = (o) => u32(o) / (u32(o + 4) || 1);
  const dms = (ent) => { const o = u32(ent.at); return rational(o) + rational(o + 8) / 60 + rational(o + 16) / 3600; };
  const refChar = (ent) => String.fromCharCode(v.getUint8(t + ent.at));
  const root = ifd(u32(4));
  let taken = null;
  if (root[0x8769]) {
    const ex = ifd(u32(root[0x8769].at));
    const d = ex[0x9003] || ex[0x9004];
    if (d) taken = ascii(d);
  }
  if (!taken && root[0x0132]) taken = ascii(root[0x0132]);
  let lat = null, lng = null;
  if (root[0x8825]) {
    const g = ifd(u32(root[0x8825].at));
    if (g[2] && g[4]) {
      lat = dms(g[2]); lng = dms(g[4]);
      if (g[1] && refChar(g[1]) === "S") lat = -lat;
      if (g[3] && refChar(g[3]) === "W") lng = -lng;
    }
  }
  const takenAt = taken && /^\d{4}:\d{2}:\d{2}/.test(taken) ? `${taken.slice(0, 10).replace(/:/g, "-")}T${taken.slice(11, 19) || "00:00:00"}` : null;
  const okLat = Number.isFinite(lat) && Math.abs(lat) <= 90, okLng = Number.isFinite(lng) && Math.abs(lng) <= 180;
  if (!(okLat && okLng) && !takenAt) return null;
  return { lat: okLat && okLng ? lat : null, lng: okLat && okLng ? lng : null, taken_at: takenAt };
}
