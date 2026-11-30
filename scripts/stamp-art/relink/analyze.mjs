#!/usr/bin/env node
// Stamp art relink — step 2. Reads the rows step 1 returned (CSV from the Supabase SQL editor, or the
// Management API's JSON), runs the app's own art resolver over every stamp (the same rule StampThumb and
// PassportBook use: entity_id first, then the name), and for the TYPOGRAPHIC Philippine/Chinese stamps finds
// the drawn stamp of the same place by name. Writes 02-relink.sql (exact UPDATEs by stamp id, each guarded
// against the (user, kind, entity_id) unique index) next to the input, and prints the review table.
//
//   node scripts/stamp-art/relink/analyze.mjs "Claude outputs/stamps-relink/rows.csv"
//
// Only entity_id changes. Name, date, photos, note and privacy stay. A stamp whose place has no drawn art
// (a mall, a café, a beach not on the list) is listed as "no art for this place" and left alone.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { PH_ALIAS, PH_BY_ID, PH_ONLY, PH_CC } from "../../../src/lib/stampArtPhilippines.js";
import { CN_ALIAS, CN_BY_ID, CN_ONLY, CN_CC } from "../../../src/lib/stampArtChina.js";
import { ART_ALIAS, ART_BY_ID, ART_ONLY, ART_CC } from "../../../src/lib/stampArtIndex.js";
import { countryCode } from "../../../src/lib/countries.js";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "../../..");
const input = process.argv[2];
if (!input) { console.error("usage: analyze.mjs <rows.csv|rows.json>"); process.exit(1); }

// ── the app's resolver, verbatim from src/lib/stampArt.js (its hand-kept tables are read from the source) ──
const src = fs.readFileSync(path.join(ROOT, "src/lib/stampArt.js"), "utf8");
const table = (name) => {
  const m = src.match(new RegExp(`const ${name} = (\\{[\\s\\S]*?\\n\\});`));
  return m ? new Function(`return ${m[1]}`)() : {};
};
const ALIAS = table("ALIAS"), ONLY_ALSO = table("ONLY_ALSO"), CC_ALSO = table("CC_ALSO"), ONLY_HAND = table("ONLY_HAND");
const slug = (s) => String(s || "")
  .normalize("NFKD").replace(/[̀-ͯ]/g, "")
  .replace(/\([^)]*\)/g, " ")
  .toLowerCase().replace(/['’]/g, "").replace(/œ/g, "oe").replace(/æ/g, "ae")
  .trim().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
const ccOf = (c) => { const v = String(c || "").trim(); if (!v) return null; return /^[A-Za-z]{2}$/.test(v) ? v.toUpperCase() : countryCode(v); };
const isRowId = (id) => /^(wikidata|wv|icon|curated|auto|film|secret):/.test(id);   // mirrors src/lib/stampArt.js (2026-11-29)
function stampArtSlug(name, { entityId, country } = {}) {
  const id = entityId == null ? "" : String(entityId);
  if (id && (PH_BY_ID[id] || CN_BY_ID[id] || ART_BY_ID[id])) return PH_BY_ID[id] || CN_BY_ID[id] || ART_BY_ID[id];
  const s = slug(name);
  if (!s) return null;
  const art = ALIAS[s] || PH_ALIAS[s] || CN_ALIAS[s] || ART_ALIAS[s] || s;
  const only = PH_ONLY[art] || CN_ONLY[art] || ART_ONLY[art] || ONLY_HAND[art];
  if (only && isRowId(id) && !only.includes(id) && !(ONLY_ALSO[art] || []).includes(id)) return null;
  const ccs = PH_CC[art] || CN_CC[art] || ART_CC[art] || CC_ALSO[art], cc = ccOf(country);
  if (ccs && cc && !ccs.includes(cc)) return null;
  return art;
}
// A slug the resolver returns is only art if a file exists for it: the drawn sets, or the world set.
const phIndex = JSON.parse(fs.readFileSync(path.join(ROOT, "scripts/stamp-art/philippines/ph-art-index.json"), "utf8"));
const cnIndex = JSON.parse(fs.readFileSync(path.join(ROOT, "scripts/stamp-art/china/cn-art-index.json"), "utf8"));
const worldFiles = new Set(Object.values(ART_BY_ID));
const hasFile = (art) => !!(phIndex[art] || cnIndex[art] || worldFiles.has(art) || Object.values(ART_ALIAS).includes(art));

// ── input ──
const text = fs.readFileSync(input, "utf8");
let rows;
if (text.trim().startsWith("[") || text.trim().startsWith("{")) {
  const j = JSON.parse(text); rows = Array.isArray(j) ? j : (j.rows || j.result || j.data || []);
} else {
  const lines = text.split(/\r?\n/).filter((l) => l.trim());
  const parse = (line) => { const out = []; let cur = "", q = false; for (let i = 0; i < line.length; i++) { const ch = line[i]; if (q) { if (ch === '"' && line[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch; } else if (ch === '"') q = true; else if (ch === ",") { out.push(cur); cur = ""; } else cur += ch; } out.push(cur); return out; };
  const head = parse(lines[0]).map((h) => h.trim());
  rows = lines.slice(1).map((l) => Object.fromEntries(parse(l).map((v, i) => [head[i], v === "" || v === "null" || v === "NULL" ? null : v])));
}

// ── targets: every drawn Philippine / Chinese stamp, by file slug → the database row that carries it ──
const FILLER = new Set(["the", "of", "and", "a", "an", "de", "la", "del", "los", "las", "san", "santa", "santo", "sto", "sta", "mt", "mount", "island", "islands", "beach", "falls", "church", "park", "city", "town", "resort", "complex", "view", "viewpoint", "deck"]);
const toks = (s) => slug(s).split("-").filter((t) => t && !FILLER.has(t));
const targets = [];
for (const [art, v] of Object.entries(phIndex)) targets.push({ cc: "PH", art, id: v.id, name: v.name });
for (const [art, v] of Object.entries(cnIndex)) targets.push({ cc: "CN", art, id: v.id, name: v.name });
const aliasesFor = (cc) => Object.entries(cc === "PH" ? PH_ALIAS : CN_ALIAS);
function bestTarget(name, cc) {
  const s = slug(name); if (!s) return null;
  const pool = targets.filter((t) => t.cc === cc);
  let best = null;
  const consider = (t, score, how) => { if (score > (best?.score || 0)) best = { ...t, score, how }; };
  for (const t of pool) {
    if (t.art === s || slug(t.name) === s) consider(t, 1, "same name");
  }
  for (const [al, art] of aliasesFor(cc)) if (al === s) { const t = pool.find((x) => x.art === art); if (t) consider(t, 1, "alias"); }
  if (best) return best;
  const myT = toks(name);
  for (const t of pool) {
    const tt = toks(t.name);
    const a = t.art, long = Math.max(a.length, s.length), short = Math.min(a.length, s.length);
    if (short >= 6 && (s.includes(a) || a.includes(s))) consider(t, 0.9 * (short / long) + 0.1, "one name inside the other");
    if (myT.length && tt.length) {
      const inter = myT.filter((x) => tt.includes(x)).length, uni = new Set([...myT, ...tt]).size;
      if (inter) consider(t, inter / uni, `${inter}/${uni} words shared`);
    }
  }
  return best && best.score >= 0.5 ? best : null;
}

// ── walk the rows ──
const out = [], updates = [], maybe = [];
const CC_OF_SERIES = (row) => { const cc = ccOf(row.country); if (cc === "PH" || cc === "CN") return cc; if (cc === "HK" || cc === "MO") return "CN"; return null; };
for (const r of rows) {
  if (!r.stamp_id) { out.push({ member: r.member_no, handle: r.handle, name: "(no stamps)", now: "—", action: "—" }); continue; }
  const kind = String(r.kind || "");
  const base = { member: r.member_no, handle: r.handle, kind, name: r.name, place: [r.city, r.country].filter(Boolean).join(", "), entity_id: r.entity_id };
  if (kind === "country") { out.push({ ...base, now: "flag", action: "—" }); continue; }
  if (kind === "airport" || /^lf:/.test(String(r.entity_id || "")) || kind === "state") { out.push({ ...base, now: kind === "airport" ? "airport stamp" : kind === "state" ? "land stamp" : "local favorite", action: "—" }); continue; }
  const art = r.art_choice === "plain" ? null : stampArtSlug(r.name, { entityId: r.entity_id, country: r.country });
  const nowArt = art && hasFile(art) ? art : null;
  if (nowArt) { out.push({ ...base, now: `art: ${nowArt}`, action: "already art" }); continue; }
  if (r.art_choice === "plain") { out.push({ ...base, now: "typographic (owner chose text)", action: "left alone (their choice)" }); continue; }
  const cc = CC_OF_SERIES(r);
  if (!cc) { out.push({ ...base, now: "typographic", action: "not PH/CN — out of scope" }); continue; }
  const t = bestTarget(r.name, cc);
  if (!t) { out.push({ ...base, now: "typographic", action: "no drawn art for this place" }); continue; }
  const sql = `update api.passport_stamps ps set entity_id = '${t.id}', updated_at = now()\n  where ps.id = '${r.stamp_id}' and ps.entity_id is distinct from '${t.id}'\n    and not exists (select 1 from api.passport_stamps d where d.user_id = ps.user_id and d.kind = ps.kind and d.entity_id = '${t.id}' and d.id <> ps.id); -- @${r.handle || "?"} · ${r.name} → ${t.name} (${t.art}, ${t.how}, ${t.score.toFixed(2)})`;
  if (t.score >= 0.9) { updates.push(sql); out.push({ ...base, now: "typographic", action: `RELINK → ${t.name} [${t.id}] (${t.how})` }); }
  else { maybe.push(sql); out.push({ ...base, now: "typographic", action: `maybe → ${t.name} [${t.id}] (${t.how}, ${t.score.toFixed(2)}) — Claude decides` }); }
}
console.table(out);
const sqlPath = path.join(path.dirname(input), "02-relink.sql");
fs.writeFileSync(sqlPath, `-- Stamp art relink, step 2 (write): generated ${new Date().toISOString().slice(0, 16)} from ${path.basename(input)}.\n-- Each UPDATE touches one stamp by id, changes only entity_id (+ updated_at), and skips itself if the member\n-- already holds a stamp with that id (the (user, kind, entity_id) unique index).\nbegin;\n${updates.join("\n")}\n${maybe.length ? `\n-- Lower-confidence matches, OFF until Claude reviews them (remove the leading '-- ' to apply):\n${maybe.map((s) => s.split("\n").map((l) => "-- " + l).join("\n")).join("\n")}\n` : ""}\nselect count(*) as stamps_now_pointing_at_drawn_art from api.passport_stamps where entity_id in (${[...new Set([...updates, ...maybe].map((s) => s.match(/entity_id = '([^']+)'/)[1]))].map((i) => `'${i}'`).join(", ") || "''"});\ncommit;\n`);
console.log(`\n${updates.length} relink(s) ready, ${maybe.length} to review → ${sqlPath}`);
