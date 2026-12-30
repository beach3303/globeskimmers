// photoExif — read a photo's own location tag and capture time from the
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
    if (v.byteLength >= 12 && v.getUint32(4) === 0x66747970) return await readHeifExif(file);   // "ftyp": HEIC, HEIF, AVIF
    if (v.byteLength < 12 || v.getUint16(0) !== 0xffd8) return null;
    let off = 2;
    while (off + 10 < v.byteLength) {
      const marker = v.getUint16(off);
      if ((marker & 0xff00) !== 0xff00) break;
      const len = v.getUint16(off + 2);
      if (marker === 0xffe1 && v.getUint32(off + 4) === 0x45786966) return parseTiff(v, off + 10);
      if (marker === 0xffda) break; // start of image data — no EXIF ahead
      off += 2 + len;
    }
    return null;
  } catch { return null; }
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
  // "Exif\0\0" followed by a TIFF header, anywhere in the first megabyte.
  for (let i = 0; i + 12 < v.byteLength; i++) {
    if (v.getUint8(i) !== 0x45 || v.getUint32(i) !== 0x45786966 || v.getUint16(i + 4) !== 0) continue;
    const order = v.getUint16(i + 6), magic = v.getUint16(i + 8);
    if (!((order === 0x4d4d && magic === 0x002a) || (order === 0x4949 && magic === 0x2a00))) continue;
    try { const r = parseTiff(v, i + 6); if (r) return r; } catch { /* keep looking */ }
  }
  return null;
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
