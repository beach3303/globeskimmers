import { airportStampConfig } from "@/lib/airportStamp";

// The crossing stamps' eight pads: navy, oxblood, forest, indigo, sepia, black, violet, teal. One is
// DRAWN AT RANDOM when a crossing is offered (founder, 2026-11-05: "when 6 friends are driving … they
// always check each other's stamp and it would be nice if random colors are stamped") and kept with
// the stamp (meta.ink), so a passport shows the same ink forever.
export const INKS = ["#274268", "#7E1C28", "#2E5A3A", "#24316B", "#5A3A1E", "#232323", "#4B2E62", "#1E5556"];
export const pickInk = () => INKS[Math.floor(Math.random() * INKS.length)];
export const validInk = (v) => (/^#[0-9a-f]{6}$/i.test(String(v || "")) ? String(v).toUpperCase() : null);

// A NEW INK EVERY TIME (founder, 2026-12-28: "a different color of stamp each time, even typographical
// cities … a different color from the last time I was in or out"). The worker draws every new stamp's ink
// (ppDrawInk in the worker: never the colour family of the member's last stamp at the same place, nor of
// their most recent stamp) and its word is final. A prompt that SHOWS a stamp before the tap draws by the
// same rule here, from the inks this phone last saw, and sends its draw along: the worker keeps a draw
// that clears both, so the stamp on the prompt is the stamp in the passport.
const FAMILY = { "#274268": "blue", "#24316B": "blue", "#7E1C28": "red", "#2E5A3A": "green", "#1E5556": "green", "#5A3A1E": "brown", "#232323": "black", "#4B2E62": "purple" };
// The family of any ink, old ones included (an airport's old "#8E1F2B" is a red): the nearest of the eight.
export function inkFamily(hex) {
  const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(String(hex || ""));
  if (!m) return null;
  const c = [parseInt(m[1], 16), parseInt(m[2], 16), parseInt(m[3], 16)];
  let best = null, bd = Infinity;
  for (const k of INKS) {
    const d = (parseInt(k.slice(1, 3), 16) - c[0]) ** 2 + (parseInt(k.slice(3, 5), 16) - c[1]) ** 2 + (parseInt(k.slice(5, 7), 16) - c[2]) ** 2;
    if (d < bd) { bd = d; best = k; }
  }
  return FAMILY[best];
}
// The place an ink is compared at (the worker's ppInkPlace): an airport, a border or a state line whatever
// the day and the direction ("NRT:2026-12-28:arr" and "NRT" → "NRT"), a visit whatever the day.
export const inkPlace = (id) => { const t = String(id || ""); return t.startsWith("visit:") ? t.split(":").slice(0, 3).join(":") : /:\d{4}-\d{2}-\d{2}:(arr|dep)$/.test(t) ? t.split(":")[0] : t; };

// What this phone last saw: { last: the most recent stamp's ink, at: { place: the last ink pressed there } }.
const MEM = "pp_inks_v1";
export const INKS_EVENT = "inks:changed";
function readMem() {
  try {
    const v = JSON.parse(localStorage.getItem(MEM) || "null");
    return v && typeof v === "object" ? { last: v.last || null, at: v.at && typeof v.at === "object" ? v.at : {} } : { last: null, at: {} };
  } catch { return { last: null, at: {} }; }
}
function writeMem(m) {
  try { localStorage.setItem(MEM, JSON.stringify(m)); } catch { /* ignore */ }
  try { window.dispatchEvent(new CustomEvent(INKS_EVENT)); } catch { /* no window */ }
}
// The ink of a stamp row: its own, or (an airport stamped before 2026-12-28) its country's one old ink.
// Other old stamps printed in a region's ink, outside these eight, and count as no ink — as in the worker.
function rowInk(r) {
  if (validInk(r?.meta?.ink)) return validInk(r.meta.ink);
  return r?.kind === "airport" && r.country ? airportStampConfig(String(r.country).slice(0, 2)).ink : null;
}
// Only a place that can be stamped again is remembered: an airport, a border or a state line (a short code,
// alone or with its day and direction) and a visit. A famous place is one stamp for life.
const recurs = (id) => { const t = String(id || ""); return t.startsWith("visit:") || /:\d{4}-\d{2}-\d{2}:(arr|dep)$/.test(t) || /^[A-Za-z]{2,4}$/.test(t); };
const CAP = 500;   // places kept, oldest dropped first
// The passport as the worker holds it (listPassport) sets the memory afresh.
export function seedInks(stamps) {
  const rows = (Array.isArray(stamps) ? stamps : []).filter((r) => r && r.created_at)
    .sort((a, b) => String(a.created_at).localeCompare(String(b.created_at)));   // oldest first
  if (!rows.length) return;
  const at = {};
  for (const r of rows) {
    if (!recurs(r.entity_id)) continue;
    const p = inkPlace(r.entity_id), k = rowInk(r);
    delete at[p];              // the newest stamp at a place speaks for it, and sits last
    if (k) at[p] = k;
  }
  const keys = Object.keys(at);
  for (const x of keys.slice(0, Math.max(0, keys.length - CAP))) delete at[x];
  const m = { last: rowInk(rows[rows.length - 1]), at };
  if (JSON.stringify(readMem()) !== JSON.stringify(m)) writeMem(m);
}
// A stamp the worker just made, with the ink it kept or drew.
export function rememberInk(entityId, ink) {
  const k = validInk(ink);
  if (!k) return;
  const m = readMem();
  m.last = k;
  if (recurs(entityId)) {
    const p = inkPlace(entityId);
    delete m.at[p]; m.at[p] = k;
    const keys = Object.keys(m.at);
    for (const x of keys.slice(0, Math.max(0, keys.length - CAP))) delete m.at[x];
  }
  writeMem(m);
}
// An ink for the next stamp at `entityId`. `keep` is one already on a prompt: it stays while it still
// clears the rule. `after` is the ink of a stamp about to be pressed just before this one (a flight's
// departure, before its arrival).
export function drawInk(entityId, keep = null, after = null) {
  const m = readMem();
  const p = inkPlace(entityId);
  const avoid = new Set([inkFamily(p ? m.at[p] : null), inkFamily(m.last), inkFamily(after)].filter(Boolean));
  let pool = INKS.filter((c) => !avoid.has(FAMILY[c]));
  if (!pool.length) pool = INKS.slice();
  const k = validInk(keep);
  return k && pool.includes(k) ? k : pool[Math.floor(Math.random() * pool.length)];
}
