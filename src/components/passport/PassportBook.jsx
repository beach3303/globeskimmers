import React, { useState, useRef, useEffect, useCallback, useMemo } from "react";
import { motion, AnimatePresence, useReducedMotion } from "framer-motion";
import html2canvas from "html2canvas";
import { ChevronLeft, ChevronRight, X, Share2 } from "lucide-react";
import { Capacitor } from "@capacitor/core";
import { showToast } from "@/components/Toast";
import { logEvent } from "@/lib/analytics";
import { SHARE_TARGETS, targetById, shareUseLabel, composeShare, MAX_PHOTO_SLIDES, photoSlide } from "@/lib/shareCanvas";
import { getShareLink } from "@/lib/passport";
import { countryCode } from "@/lib/countries";
import { stampArtUrl } from "@/lib/stampArt";
import { travelerLine, numbersFor } from "@/lib/travelerNo";
import { isPlainArt } from "@/lib/respectPlaces";
import { STAMP_INK_STRENGTH, typographicStampConfig } from "@/lib/stampDesign";
import { isPhotoFirst } from "@/lib/passport";
import { calmEdge } from "@/lib/photoEdge";
import AirportStamp from "@/components/passport/AirportStamp";
import LandStamp from "@/components/passport/LandStamp";
import TypographicStamp from "@/components/passport/TypographicStamp";
import LocalFavoriteStamp, { isLocalFavorite, localFavoriteLine } from "@/components/passport/LocalFavoriteStamp";
import { collectibleOf } from "@/lib/collectibles";
import FoundingStamp, { FOUNDING_LINE } from "@/components/passport/FoundingStamp";

// ============================================================================
// PassportBook — the Virtual Passport rendered as a real booklet you open and
// flip through. Closed = the navy Globeskimmers cover (a photo-real render that
// carries its own depth + shadow). Tap/swipe → the cover swings open from the
// left spine and the interior pages appear beneath: an ownership page first,
// then one portrait page per country with the stamps pressed onto ivory paper.
//
// Fictional collectible journal — NOT a government document. No MRZ, seal,
// passport number, or nationality code (see the spec + acceptance criteria).
//
// The book ENGINE is data-driven: pass cover + pages + owner as props so future
// purchasable country covers reuse it unchanged.
// ============================================================================
export const PASSPORT_COVER_URL =
  "https://globeskimmers-api.maizasimeon.workers.dev/stamp-art/passport-cover-default-v2.jpg";

const SERIF = '"Instrument Serif", "Iowan Old Style", Georgia, serif';
const SANS = '"Inter Tight", ui-sans-serif, system-ui, -apple-system, sans-serif';
const MONO = '"JetBrains Mono", ui-monospace, Menlo, monospace';
const INK = "#243447", INK3 = "#66717D", STAMP = "#B0472F";
// Cool inks for city/place visit stamps — a different one per stamp (deterministic).
// ── Stamp tiers in the booklet (founder, 2026-10-15) ────────────────────────
// A viewer's payload carries no visibility — only the owner's does — so null
// means "not ours to police here".
const PP_TIER_RANK = { public: 0, followers: 1, inner: 2, me: 3 };
const ppTierOf = (st) => st.visibility || (st.hidden ? "me" : null);
const PP_TIER_MARK = { me: "🔒", inner: "🤝", followers: "👥", public: "🌍" };
const PP_TIER_WORD = { me: "Only me", inner: "Friends", followers: "Friends & followers", public: "Everyone" };

const CITY_INKS = ["#1F6E6A", "#2B4A7E", "#3E5AA8", "#0E7C86", "#2E6B4E", "#5B4B8A", "#6D3A6E", "#2C6E9B", "#3A7D5B", "#4453A6"];
// Inks for the iconic-place PLACEHOLDER stamp (used until bespoke art is uploaded
// for #301–1006). Includes the warm STAMP red so variety spans warm + cool.
const STAMP_INKS = ["#B0472F", "#2B4A7E", "#2E6B4E", "#5B4B8A", "#6D3A6E", "#0E7C86", "#8A3B2F"];
const hashStr = (s) => { let h = 0; const str = String(s || ""); for (let i = 0; i < str.length; i++) h = (h * 31 + str.charCodeAt(i)) >>> 0; return h; };
const PAPER = "#FBF6EC", PAPER_EDGE = "#EADFC9";
// The Local favorite's deep teal: its disclosure line reads at caption size on the paper.
const LF_INK = "#0A5F58";
const NAVY = "#0C2B50", NAVY_DEEP = "#071B33", GOLD = "#D6A64A";
const fs = (px) => `calc(${px}px * var(--fs, 1))`;
// The Local favorite line's size where a page is shared (2026-10-12). A story
// draws the page 647.5 px wide (story_meta, src/lib/shareCanvas.js), so the
// booklet's 10px put it at ~18 px of a 1080-px story on a 390-pt iPhone, ~15 on
// an iPad. Sized off the page instead: the biggest that keeps "Recommended by
// 9,999 people who’ve been there" (23.4 em in Inter Tight 600; 1,112 is 22.7)
// on one line inside a photo-first page's caption (the page less 46px), ≈24 px
// in the story on every phone and iPad. The share floor (30 px) can't be had on
// one line: there the line runs 1.05× the whole page width. The reader's text
// size wins when it's bigger (fs(10), as before), so it never wraps where it didn't.
const lfShareSize = (frameW) => `max(${+((frameW - 46) / 23.6).toFixed(2)}px, ${fs(10)})`;
// Stamp width as a share of the page width. The 2026-09-28 "Updated B" sizing
// (0.76, one stamp per page) existed only because the SHARED image was drawn
// from the page. 2026-09-29 the share renderer decoupled: a share can render
// ONE chosen stamp at hero size (HERO_FRAC below, matching Updated B's on-story
// text sizes), so the booklet itself returns to a denser, more passport-like
// 0.56 — two stamps pack a page again.
const ART_FRAC = 0.56;
// The hidden hero page a single-stamp share captures — Updated B's scale.
const HERO_FRAC = 0.76;
// The booklet itself (founder, 2026-10-05): two stamps to a page — one in the
// top half, one in the bottom, each at its own spot — so stamps print compact
// here. A share captures a hidden copy of the page at the sizes above, so the
// shared image stays exactly as big as before.
const BOOK = { art: 0.40, airport: 0.62, thumb: 0.10, text: 0.8 };

const KIND = {
  country: "🌍", city: "🏙️", airport: "✈️", icon: "🗽", wonder: "🏔️", attraction: "📍", state: "🛣️",
};
// A border crossing prints the LandStamp (founder, 2026-10-05): state/nation
// lines always; a country stamp only when it carries a direction — legacy
// border stamps keep their flag badge.
const isLandCrossing = (s) => s.kind === "state" || (s.kind === "country" && s.entity_type === "border" && s.meta?.direction);
const flagFor = (country) => {
  const cc = countryCode(country);
  if (!cc || !/^[a-z]{2}$/i.test(cc)) return "🗺️";
  return String.fromCodePoint(...[...cc.toUpperCase()].map((ch) => 0x1f1e6 + ch.charCodeAt(0) - 65));
};

// Photos on a page are cover-sized backgrounds, not <img object-fit>, because
// html2canvas 1.4 (the share capture) ignores object-fit and would stretch
// them; it does honour background-size: cover.
const clip = (t, n) => { const s = String(t || "").trim(); if (s.length <= n) return s; const cut = s.slice(0, n); return cut.slice(0, Math.max(cut.lastIndexOf(" "), n - 12)).replace(/[,.;:\s]+$/, "") + "…"; };
const coverBg = (url) => ({ backgroundImage: `url("${String(url || "").replace(/"/g, "%22")}")`, backgroundSize: "cover", backgroundPosition: "center", backgroundRepeat: "no-repeat" });
// The context under a scene stamp (founder, 2026-09-29: "include the
// context"): the work, one line on the scene, the two leads. The photo-first
// page prints its own fuller version; this is for a scene stamp with no photos.
function FilmCaption({ film, t = 1 }) {
  if (!film || !film.title) return null;
  const cast = (film.cast || []).filter((c) => c && c.actor).slice(0, 2).map((c) => (c.role ? `${c.actor} as ${c.role}` : c.actor)).join(" · ");
  return (
    <div style={{ textAlign: "center", marginTop: 8, padding: "0 6px", maxWidth: "100%" }}>
      <div style={{ fontFamily: SERIF, fontSize: fs(16 * t), color: INK, lineHeight: 1.15 }}>
        The scene from <i>{film.title}</i>{film.year ? ` (${film.year})` : ""}
      </div>
      {film.scene && <div style={{ fontFamily: SANS, fontSize: fs(11.5 * t), color: "#3F4A52", lineHeight: 1.35, marginTop: 3 }}>{clip(film.scene, 110)}</div>}
      {cast && <div style={{ fontFamily: MONO, fontSize: fs(9.5 * t), color: "#2E6B4E", letterSpacing: ".02em", lineHeight: 1.4, marginTop: 4 }}>{cast}</div>}
    </div>
  );
}
const filmCaptionH = (film) => (film && film.title ? 30 + (film.scene ? 34 : 0) + ((film.cast || []).length ? 18 : 0) : 0);

// ── Booklet pages: two stamps to a page ─────────────────────────────────────
// The page's usable height: the paper (border-box: 18px padding + 1px border,
// top and bottom), a 10px top pad and the 26px page-number strip. Two stamps
// share it with a 12px gap; each sits in its own region with 2+2px padding.
const HALF_PAD = { top: 10, bottom: 26, gap: 12 };
const SLOT_PAD = 4;
const pageInner = (pageW) => pageW * 1.6 - 38 - HALF_PAD.top - HALF_PAD.bottom;
const halfH = (pageW) => (pageInner(pageW) - HALF_PAD.gap) / 2 - SLOT_PAD;
// The reader's text size (Settings → text size sets --fs, 1–1.45): captions grow with it.
export const readFontScale = () => {
  try { return Math.max(1, parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--fs")) || 1); } catch { return 1; }
};
// A compact stamp's height, over-counted a little so a half never overflows.
const compactH = (s, pageW, fsScale = 1) => {
  const t = BOOK.text * fsScale;
  const n = Math.min(4, (s.photos || []).length);
  const photosH = n ? BOOK.thumb * pageW + 8 : 0;
  const withTag = s.tagged_by_name || s.tagged_by_handle ? 18 * t : 0;
  if (s.kind === "airport" || isLandCrossing(s)) return 0.659 * BOOK.airport * pageW + 8 + photosH + withTag;
  // A place visit: "VISITED <city>, <country>" can wrap to two lines, then the
  // venue and the date. Everything else: "I was here!" and the date.
  const caption = (s.kind === "city" ? 84 : 50) * t;
  const numbered = numbersFor(s) ? 16 * t : 0;   // "Traveler № 12 · 37 so far" under the date
  return BOOK.art * pageW + caption + photosH + withTag + filmCaptionH(s.meta && s.meta.film) * t + numbered + 6;
};
// Two stamps fit one page when their heights together fit it (a tall photo stamp
// can share with an airport stamp; two tall ones can't).
export const fitsTogether = (a, b, pageW, fsScale = 1) =>
  compactH(a, pageW, fsScale) + compactH(b, pageW, fsScale) + HALF_PAD.gap + 2 * SLOT_PAD <= pageInner(pageW);
// Pages in booklet order. A scene stamp with photos (photo-first) or a stamp too
// tall for a page fills one; 'solo' keeps a page to itself; two stamps the
// traveler put together ("Move to another page" → meta.page_with) share one,
// the newest move winning a contested page; everything else pairs up in order
// when the two fit, a later stamp back-filling the first page with room.
export function packBookPages(stamps, pageW, fsScale = 1) {
  const list = stamps || [];
  const full = (s) => isPhotoFirst(s) || compactH(s, pageW, fsScale) + SLOT_PAD > pageInner(pageW);
  const fits = (a, b) => fitsTogether(a, b, pageW, fsScale);
  const byId = new Map(list.map((s) => [s.id, s]));
  const asked = list
    .filter((s) => s.meta && s.meta.page_with && s.meta.page_with !== s.id && byId.has(s.meta.page_with))
    .sort((a, b) => String(b.meta.page_with_at || "").localeCompare(String(a.meta.page_with_at || "")));
  // mover → the stamp it was moved beside. The pair lands on the page where that
  // stamp sits, so the page the traveler picked is the page it joins.
  const moverTo = new Map(), joinedBy = new Map();
  for (const a of asked) {
    const b = byId.get(a.meta.page_with);
    const taken = (x) => moverTo.has(x.id) || joinedBy.has(x.id);
    if (taken(a) || taken(b) || full(a) || full(b) || a.layout === "solo" || b.layout === "solo" || !fits(a, b)) continue;
    moverTo.set(a.id, b.id); joinedBy.set(b.id, a.id);
  }
  const pages = [];
  const placed = new Set();
  for (const s of list) {
    if (placed.has(s.id) || moverTo.has(s.id)) continue;
    placed.add(s.id);
    const mid = joinedBy.get(s.id);
    if (mid) { pages.push({ items: [s, byId.get(mid)], pinned: true }); placed.add(mid); continue; }
    if (full(s)) { pages.push({ items: [s], solo: true, full: true }); continue; }
    if (s.layout === "solo") { pages.push({ items: [s], solo: true }); continue; }
    const open = pages.find((pg) => !pg.solo && !pg.pinned && pg.items.length === 1 && fits(pg.items[0], s));
    if (open) open.items.push(s); else pages.push({ items: [s] });
  }
  return pages.map((p, i) => ({ key: `pg-${i}`, stamps: p.items, solo: !!p.solo, full: !!p.full }));
}

// A large stamp pressed onto the page, sized off the page width so heights are a
// constant fraction across phones (lets pagination fit each page with no scroll).
// Airport ≈ ⅓ page; iconic ≈ ½ page with "I was here!", a big ink date, and up
// to 4 memory photos in a 2×2 grid.
function StampToken({ stamp, idx, onOpen, pageW, frameW = pageW, compact = false, tierMark = false, onPhoto = null }) {
  const [artFail, setArtFail] = useState(false);
  // In the booklet each stamp keeps its own tilt (its half of the page places
  // it); on a shared page the tilt and nudge follow its order on the page.
  const h = hashStr(stamp.id || stamp.entity_id || stamp.name);
  const rot = compact ? (h % 9) - 4 : ((idx * 47 + 3) % 9) - 4;   // deterministic -4..+4°
  const nudge = compact ? 0 : ((idx * 53) % 26) - 13;            // deterministic -13..+12px horizontal
  const t = compact ? BOOK.text : 1;                              // caption type scale
  // What kind of stamp this is comes first: `flag` below reads isLand, and
  // reading it before its declaration threw for every country stamp.
  const isAirport = stamp.kind === "airport";
  const isLand = isLandCrossing(stamp);
  const isCity = stamp.kind === "city";
  // A Local favorite (founder, 2026-10-12) prints its own teal stamp, never
  // the icon art or the typographic stamp, sized like an attraction's.
  const isLocalFav = isLocalFavorite(stamp);
  // A memorial stamp its owner chose to keep as text only prints typographic.
  const art = isLocalFav || stamp.kind === "country" || isPlainArt(stamp) ? null : stampArtUrl(stamp.name, { entityId: stamp.entity_id, country: stamp.country, city: stamp.city, region: stamp.region });
  const showArt = !!art && !artFail;
  const flag = stamp.kind === "country" && !isLand ? flagFor(stamp.country || stamp.name) : null;
  // No bespoke art and not a country -> the typographic stamp carries its own
  // date and "I was here!" strike, so the duplicate lines below are suppressed.
  const showTypo = !showArt && !flag;
  const venue = isCity && stamp.name && stamp.name !== stamp.city ? stamp.name : null;
  // The stamp's own ink since 2026-12-28 (founder: "a different color of stamp each time, even typographical
  // cities"): drawn when it was pressed and kept with it. An older stamp keeps the ink its id always gave it.
  const ownInk = /^#[0-9a-f]{6}$/i.test(String(stamp.meta?.ink || "")) ? stamp.meta.ink : null;
  const cityInk = ownInk || CITY_INKS[hashStr(stamp.id || stamp.entity_id || stamp.name) % CITY_INKS.length];
  const placeInk = ownInk || STAMP_INKS[hashStr(stamp.id || stamp.entity_id || stamp.name) % STAMP_INKS.length];
  const iconicInk = showArt ? STAMP : placeInk; // "I was here!"/date matches the placeholder ink
  const bigDate = stamp.visited_on
    ? new Date(stamp.visited_on + "T00:00:00").toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" })
    : "";
  // The place's own name in its own alphabet, under the English one (founder, 2026-10-14:
  // "both names in original character and tokyo"), in the ink of what it sits under: the
  // caption's under the art, the stamp's own under a typographic stamp.
  const localName = isCity && stamp.meta?.local_name ? (
    <div style={{ fontFamily: SERIF, fontSize: fs(17 * t), marginTop: 4 * t, lineHeight: 1.15,
      color: showArt ? cityInk : (ownInk || typographicStampConfig({ entityId: stamp.entity_id || stamp.id, name: stamp.name, country: stamp.country }).ink) }}>
      {stamp.meta.local_name}
    </div>
  ) : null;
  const photos = (stamp.photos || []).slice(0, 4);
  const artW = Math.round((compact ? BOOK.art : ART_FRAC) * pageW);
  const badgeW = Math.round((compact ? 0.36 : 0.5) * pageW);
  const airportW = Math.round((compact ? BOOK.airport : 0.82) * pageW);
  const thumbW = Math.round((compact ? BOOK.thumb : 0.185) * pageW);
  // The ✓ sits on the stamp itself, never on the photos (founder,
  // 2026-09-28), top-left so it never covers the red "I was here!".
  // Earned by GPS at the place, a photo's own location, or the place
  // recognised in a photo.
  const tick = (stamp.verified === "gps" || stamp.verified === "photo_loc" || stamp.verified === "photo_ai") && (
    <span className="absolute" title={stamp.verified === "gps" ? "Verified visit" : "Verified by photo"} style={{ top: -6, left: isAirport ? 10 : 14, background: "#2E6B4E", color: "#fff", fontSize: 14, fontWeight: 700, width: 26, height: 26, borderRadius: 999, display: "grid", placeItems: "center", boxShadow: "0 1px 3px rgba(0,0,0,.3)" }}>✓</span>
  );
  const tier = tierMark ? ppTierOf(stamp) : null;
  return (
    <button
      onClick={() => onOpen(stamp)}
      aria-label={`Open stamp: ${stamp.name}${tier ? ` — ${PP_TIER_WORD[tier]}` : ""}`}
      className="relative active:scale-95 transition-transform"
      style={{ transform: `translateX(${nudge}px) rotate(${rot}deg)`, maxWidth: "100%" }}
    >
      {tier && (
        // The owner's at-a-glance disclosure mark (never drawn into a shared image).
        <span aria-hidden="true" className="absolute" style={{ top: -8, right: -4, zIndex: 3, fontSize: 11, lineHeight: 1, background: "rgba(255,253,246,.92)", border: "1px solid rgba(22,17,13,.14)", borderRadius: 999, padding: "2.5px 4px" }}>
          {PP_TIER_MARK[tier]}
        </span>
      )}
      {isAirport ? (
        <div className="flex flex-col items-center">
          <AirportStamp ink={stamp.meta?.ink || null} iata={String(stamp.entity_id || "").split(":")[0]} city={stamp.city} country={stamp.country} countryCode={stamp.country} date={stamp.visited_on} direction={stamp.meta?.direction || null} width={airportW} />
        </div>
      ) : isLand ? (
        <div className="flex flex-col items-center">
          {stamp.kind === "state"
            ? <LandStamp template="state" name={stamp.region || stamp.name} date={stamp.visited_on} direction={stamp.meta?.direction || null} ink={stamp.meta?.ink || null} post={stamp.meta?.post || null} width={airportW} />
            : <LandStamp template="country" name={String(stamp.name || "").split(" · ")[0]} countryCode={String(stamp.entity_id || "").split(":")[0]} date={stamp.visited_on} direction={stamp.meta?.direction || null} ink={stamp.meta?.ink || null} post={stamp.meta?.post || null}
                via={stamp.meta?.mode === "air" ? "air" : null} code={String(stamp.name || "").split(" · ")[1] || null} width={airportW} />}
        </div>
      ) : isLocalFav ? (
        // The stamp carries its own name, place and date. Under it, the one
        // line every Local favorite discloses (founder, 2026-10-12): who
        // recommended it. A shared image carries it too, and it sits in the
        // caption room compactH already keeps for a place stamp, so pages
        // pack as before. It can run wider than the stamp, so the ✓ rides on
        // the stamp itself. A share prints it bigger (lfShareSize; frameW is
        // the shared page's width, which the hero's scaled-up pageW is not).
        <div className="flex flex-col items-center text-center">
          <div className="relative">
            <LocalFavoriteStamp name={stamp.name} city={stamp.city} country={stamp.country} date={stamp.visited_on} width={artW} strength={STAMP_INK_STRENGTH} />
            {tick}
          </div>
          {/* The signature on every stamp (founder, 2026-12-28), as under a drawn place. */}
          <div style={{ fontFamily: SERIF, fontStyle: "italic", color: STAMP, fontSize: fs(19 * t), marginTop: 6 * t, lineHeight: 1 }}>I was here!</div>
          <div style={{ fontFamily: SANS, fontWeight: 600, color: LF_INK, fontSize: compact ? fs(10 * t) : lfShareSize(frameW), letterSpacing: ".01em", lineHeight: 1.25, marginTop: 6 * t }}>
            {localFavoriteLine(stamp)}
          </div>
          {(stamp.tagged_by_name || stamp.tagged_by_handle) && (
            <div style={{ fontFamily: MONO, fontSize: fs(10 * t), color: "#2E6B4E", letterSpacing: ".06em", marginTop: 6 * t, textTransform: "uppercase" }}>
              WITH {(stamp.tagged_by_name || `@${stamp.tagged_by_handle}`).toUpperCase()}
            </div>
          )}
        </div>
      ) : isCity ? (
        // A city / place visit (everything minted by "Stamp a place"). This
        // branch used to be text-only and silently DROPPED the engraved art
        // and the typographic stamp that the detail sheet shows — a curated
        // "Lake Louise" engraving never reached the keepsake page. Now it gets
        // the same art-or-typographic treatment as an iconic place, with the
        // "Visited / I was here @" typography kept as the caption.
        <div className="flex flex-col items-center text-center" style={{ maxWidth: airportW, padding: "0 6px" }}>
          {showArt ? (
            <img src={art} alt={stamp.name} loading={compact ? "lazy" : "eager"} onError={() => setArtFail(true)} style={{ width: artW, height: artW, objectFit: "contain" }} />
          ) : (
            // No bespoke art yet → the typographic stamp (carries its own name,
            // date and "I was here!" strike). Auto-upgrades when a PNG lands on R2.
            <TypographicStamp
              name={stamp.name} city={stamp.city} region={stamp.region}
              country={stamp.country} date={stamp.visited_on}
              entityId={stamp.entity_id || stamp.id} width={artW} overprint strength={STAMP_INK_STRENGTH} film={stamp.meta?.film || null} ink={ownInk || undefined}
            />
          )}
          {showArt ? (
            // Under the engraving: the full caption.
            <>
              <div style={{ fontFamily: SANS, fontWeight: 800, textTransform: "uppercase", letterSpacing: ".012em", color: cityInk, fontSize: fs(15 * t), lineHeight: 1.08, marginTop: 8 * t }}>
                Visited {stamp.city || stamp.name}{stamp.country ? `, ${stamp.country}` : ""}
              </div>
              {/* The signature on every stamp (founder, 2026-12-28): with a spot, "I was here @ <spot>"; a city alone, "I was here!". */}
              <div style={{ fontFamily: SERIF, fontStyle: "italic", color: cityInk, fontSize: fs(17 * t), marginTop: 4 * t, lineHeight: 1.1 }}>{venue ? `I was here @ ${venue}` : "I was here!"}</div>
              {localName}
              {bigDate && <div style={{ fontFamily: MONO, color: cityInk, opacity: 0.7, fontSize: fs(11.5 * t), letterSpacing: ".03em", marginTop: 6 * t }}>{bigDate}</div>}
              {travelerLine(stamp) && <div style={{ fontFamily: MONO, color: cityInk, opacity: 0.85, fontSize: fs(10.5 * t), letterSpacing: ".08em", textTransform: "uppercase", marginTop: 4 * t }}>{travelerLine(stamp)}</div>}
            </>
          ) : (
            // The typographic stamp already says the name + date + "I was
            // here!" — only add the city context when the stamp is a specific
            // spot within a city (e.g. LAKE LOUISE → "Visited Banff, Canada").
            <>
              {venue && stamp.city && (
                <div style={{ fontFamily: MONO, color: cityInk, opacity: 0.95, fontSize: fs(13 * t), letterSpacing: ".04em", textTransform: "uppercase", marginTop: 8 * t }}>
                  Visited {stamp.city}{stamp.country ? `, ${stamp.country}` : ""}
                </div>
              )}
              {localName}
            </>
          )}
          <FilmCaption film={stamp.meta?.film} t={t} />
          {(stamp.tagged_by_name || stamp.tagged_by_handle) && (
            <div style={{ fontFamily: MONO, fontSize: fs(10 * t), color: "#2E6B4E", letterSpacing: ".06em", marginTop: 6 * t, textTransform: "uppercase" }}>
              WITH {(stamp.tagged_by_name || `@${stamp.tagged_by_handle}`).toUpperCase()}
            </div>
          )}
        </div>
      ) : (
        <div className="flex flex-col items-center">
          {showArt ? (
            <img src={art} alt={stamp.name} loading={compact ? "lazy" : "eager"} onError={() => setArtFail(true)} style={{ width: artW, height: artW, objectFit: "contain" }} />
          ) : flag ? (
            // Country stamp with no bespoke art → flag badge.
            <div className="flex flex-col items-center justify-center text-center" style={{ width: badgeW, height: badgeW, borderRadius: 20, border: `2.5px solid ${STAMP}`, background: "rgba(255,255,255,.45)", padding: 12 }}>
              <span style={{ fontSize: Math.round(0.1 * pageW), lineHeight: 1 }}>{flag}</span>
              <span className="leading-tight" style={{ fontFamily: SERIF, fontSize: fs(22 * t), color: STAMP, marginTop: 4 }}>{stamp.name}</span>
            </div>
          ) : (
            // Iconic place, bespoke art not uploaded yet → an inked rubber-stamp
            // placeholder. Auto-upgrades to the illustration once its art lands on R2.
            <TypographicStamp
              name={stamp.name} city={stamp.city} region={stamp.region}
              country={stamp.country} date={stamp.visited_on}
              entityId={stamp.entity_id || stamp.id} width={artW} overprint strength={STAMP_INK_STRENGTH} film={stamp.meta?.film || null} ink={ownInk || undefined}
            />
          )}
          {!showTypo && (<>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", color: iconicInk, fontSize: fs(19 * t), marginTop: 6 * t, lineHeight: 1 }}>I was here!</div>
            {bigDate && <div style={{ fontFamily: SERIF, color: iconicInk, fontSize: fs(23 * t), letterSpacing: ".01em", marginTop: 2, lineHeight: 1 }}>{bigDate}</div>}
            {travelerLine(stamp) && <div style={{ fontFamily: MONO, color: iconicInk, opacity: 0.85, fontSize: fs(10.5 * t), letterSpacing: ".08em", textTransform: "uppercase", marginTop: 5 * t }}>{travelerLine(stamp)}</div>}
          </>)}
          <FilmCaption film={stamp.meta?.film} t={t} />
          {(stamp.tagged_by_name || stamp.tagged_by_handle) && (
            <div style={{ fontFamily: MONO, fontSize: fs(10 * t), color: "#2E6B4E", letterSpacing: ".06em", marginTop: 6 * t, textTransform: "uppercase" }}>
              WITH {(stamp.tagged_by_name || `@${stamp.tagged_by_handle}`).toUpperCase()}
            </div>
          )}
        </div>
      )}

      {/* Memory photos, max 4, under the date — a 2×2 grid on a shared page,
          one small row in the booklet. */}
      {photos.length > 0 && (
        <div style={compact
          ? { display: "grid", gridTemplateColumns: `repeat(${photos.length}, ${thumbW}px)`, gap: 6, marginTop: 8, justifyContent: "center" }
          : { display: "grid", gridTemplateColumns: "1fr 1fr", gap: 8, marginTop: 12, width: thumbW * 2 + 8, marginLeft: "auto", marginRight: "auto" }}>
          {photos.map((p, i) => (
            // A tap on a memory photo opens the photo itself, full screen (founder, 2026-11-08), not the stamp's card.
            <span key={p.id} role={onPhoto ? "button" : "img"} aria-label={onPhoto ? "Open memory photo" : "Memory photo"}
              onClick={onPhoto ? (e) => { e.stopPropagation(); onPhoto(i); } : undefined}
              style={{ display: "block", width: thumbW, height: thumbW, borderRadius: compact ? 7 : 10, border: `1px solid ${PAPER_EDGE}`, cursor: onPhoto ? "zoom-in" : undefined, ...coverBg(p.photo_url) }} />
          ))}
        </div>
      )}

      {/* The ✓ (tick, above). A Local favorite carries it on its stamp. */}
      {!isLocalFav && tick}
    </button>
  );
}

// The photo-first page for a scene stamp (founder, 2026-09-28): "one photo is
// open at a time with the stamp at the top or bottom of the photo, depending on
// making sure the stamp does not block the iconic photo". The second photo is
// a thumbnail; tapping it swaps. The stamp only touches the photo's edge, on
// the calmer edge of the open photo (calmEdge), unless the traveller pinned it
// above or below from the stamp options (meta.stamp_pos). The scene and the
// two leads print underneath. Always a page of its own.
function PhotoFirstToken({ stamp, onOpen, pageW, onPhoto = null }) {
  const photos = (stamp.photos || []).filter((p) => p && p.photo_url).slice(0, 4);
  const [cur, setCur] = useState(0);
  const main = photos[cur % photos.length] || photos[0];
  const next = photos.length > 1 ? photos[(cur + 1) % photos.length] : null;
  const innerW = Math.round(pageW - 38);
  const photoH = Math.round(0.72 * pageW); // the floor; the photo grows into any spare page height
  const stampW = Math.round(0.5 * pageW);
  const overlap = Math.round(0.07 * pageW);
  const thumbW = Math.round(0.2 * pageW);
  const pinned = stamp.meta?.stamp_pos === "top" || stamp.meta?.stamp_pos === "bottom" ? stamp.meta.stamp_pos : null;
  const mainUrl = main ? main.photo_url : "";
  const [auto, setAuto] = useState("bottom");
  useEffect(() => {
    let live = true;
    if (!pinned && mainUrl) calmEdge(mainUrl, innerW, photoH).then((e) => { if (live) setAuto(e); });
    return () => { live = false; };
  }, [pinned, mainUrl, innerW, photoH]);
  const pos = pinned || auto;
  const film = stamp.meta?.film || {};
  const cast = (film.cast || []).filter((c) => c && c.actor).slice(0, 2).map((c) => (c.role ? `${c.actor} as ${c.role}` : c.actor)).join(" · ");
  const verified = stamp.verified === "gps" || stamp.verified === "photo_loc" || stamp.verified === "photo_ai";
  const open = () => onOpen(stamp);
  const photo = (
    <div style={{ position: "relative", width: "100%", flex: "1 1 auto", minHeight: photoH, maxHeight: Math.round(1.05 * pageW), borderRadius: Math.round(0.035 * pageW), overflow: "hidden", background: "#E9E1D2" }}>
      <div role={onPhoto ? "button" : "img"} aria-label={onPhoto ? `Open my photo at ${stamp.name}` : `My photo at ${stamp.name}`}
        onClick={onPhoto ? (e) => { e.stopPropagation(); onPhoto(cur % photos.length); } : undefined}
        style={{ position: "absolute", inset: 0, cursor: onPhoto ? "zoom-in" : undefined, ...coverBg(main.photo_url) }} />
      {next && (
        <button type="button" aria-label={`Show photo ${((cur + 1) % photos.length) + 1} of ${photos.length}`}
          onClick={(e) => { e.stopPropagation(); setCur((c) => (c + 1) % photos.length); }}
          style={{ position: "absolute", right: 10, [pos === "top" ? "bottom" : "top"]: 10, width: thumbW, height: thumbW, borderRadius: 9, overflow: "hidden", border: "3px solid #fff", boxShadow: "0 2px 8px rgba(0,0,0,.25)", padding: 0, background: "#fff" }}>
          <span aria-hidden style={{ position: "absolute", inset: 0, ...coverBg(next.photo_url) }} />
          <span style={{ position: "absolute", right: 4, bottom: 4, minWidth: 20, height: 20, padding: "0 5px", borderRadius: 999, background: "#fff", color: "#141A1F", fontFamily: MONO, fontSize: 11, display: "grid", placeItems: "center" }}>
            {photos.length > 2 ? `${((cur + 1) % photos.length) + 1}/${photos.length}` : "2"}
          </span>
        </button>
      )}
    </div>
  );
  const stampEl = (
    <div style={{ position: "relative", width: stampW, height: stampW, flex: "none", transform: "rotate(-3deg)", zIndex: 1, marginTop: pos === "top" ? 0 : -overlap, marginBottom: pos === "top" ? -overlap : 0 }}>
      {/* Soft ivory discs so the stamp reads where it crosses the photo's
          edge. Two flat fills stepped in alpha — no radial-gradient (html2canvas
          1.4 then drew the whole page blank) and no box-shadow (it drew those
          in the wrong place inside this rotated box). Measured 2026-09-28. */}
      <div aria-hidden style={{ position: "absolute", inset: "6%", borderRadius: "50%", background: "rgba(251,246,236,.45)" }} />
      <div aria-hidden style={{ position: "absolute", inset: "15%", borderRadius: "50%", background: "rgba(251,246,236,.6)" }} />
      <div style={{ position: "relative" }}>
        {isLocalFavorite(stamp)
          ? <LocalFavoriteStamp name={stamp.name} city={stamp.city} country={stamp.country} date={stamp.visited_on} width={stampW} strength={STAMP_INK_STRENGTH} />
          : <TypographicStamp name={stamp.name} city={stamp.city} region={stamp.region} country={stamp.country} date={stamp.visited_on}
              entityId={stamp.entity_id || stamp.id} width={stampW} overprint strength={STAMP_INK_STRENGTH} film={stamp.meta?.film || null} ink={/^#[0-9a-f]{6}$/i.test(String(stamp.meta?.ink || "")) ? stamp.meta.ink : undefined} />}
      </div>
      {verified && (
        <span title={stamp.verified === "gps" ? "Verified visit" : "Verified by photo"} style={{ position: "absolute", top: 4, left: 4, background: "#2E6B4E", color: "#fff", fontSize: 13, fontWeight: 700, width: 26, height: 26, borderRadius: 999, display: "grid", placeItems: "center", border: "2px solid #fff" }}>✓</span>
      )}
    </div>
  );
  return (
    <div role="button" tabIndex={0} aria-label={`Open stamp: ${stamp.name}`} onClick={open}
      onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } }}
      style={{ display: "flex", flexDirection: "column", alignItems: "center", width: "100%", height: "100%", cursor: "pointer" }}>
      {pos === "top" ? <>{stampEl}{photo}</> : <>{photo}{stampEl}</>}
      <div style={{ textAlign: "center", padding: "6px 4px 0", maxWidth: "100%", flex: "none" }}>
        {isLocalFavorite(stamp) && (
          <div style={{ fontFamily: SANS, fontWeight: 600, color: LF_INK, fontSize: lfShareSize(pageW), letterSpacing: ".01em", lineHeight: 1.25, marginBottom: 4 }}>{localFavoriteLine(stamp)}</div>
        )}
        {film.title && (
          <div style={{ fontFamily: SERIF, fontSize: fs(21), color: INK, lineHeight: 1.1 }}>
            The scene from <i>{film.title}</i>{film.year ? ` (${film.year})` : ""}
          </div>
        )}
        {film.scene && <div style={{ fontFamily: SANS, fontSize: fs(12.5), color: "#3F4A52", lineHeight: 1.35, marginTop: 4 }}>{clip(film.scene, 120)}</div>}
        {cast && <div style={{ fontFamily: MONO, fontSize: fs(10.5), color: "#2E6B4E", letterSpacing: ".02em", lineHeight: 1.4, marginTop: 5 }}>{cast}</div>}
      </div>
    </div>
  );
}

// Someone else's cover: the art's own "My Virtual Passport" (56–69% down the 1:1.6 cover) is
// covered by a blank band of the same cover from lower down, feathered top and bottom so the
// grain runs on, and their name is set in its place in the art's gold. Only the default
// cover's words sit there, so only it gets the band.
const COVER_GOLD = "#D9B26A";
const COVER_SERIF = '"Cormorant Garamond", "Instrument Serif", Georgia, serif'; // the art's own lettering
function CoverName({ url, owner }) {
  const fade = "linear-gradient(180deg, transparent, #000 22%, #000 78%, transparent)";
  return (
    <>
      <div aria-hidden style={{ position: "absolute", left: 0, right: 0, top: "56%", height: "13%", backgroundImage: `url(${url})`, backgroundSize: "100% 769.2%", backgroundPosition: "0 85%", WebkitMaskImage: fade, maskImage: fade, pointerEvents: "none" }} />
      <div aria-hidden style={{ position: "absolute", left: "9%", right: "9%", top: "57.5%", textAlign: "center", fontFamily: COVER_SERIF, fontWeight: 500, color: COVER_GOLD, textShadow: "0 1px 0 rgba(0,0,0,.4)", pointerEvents: "none" }}>
        <div style={{ fontSize: "calc(min(94vw, 440px) * 0.042)", letterSpacing: ".24em", textTransform: "uppercase", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{owner}’s</div>
        <div style={{ fontSize: "calc(min(94vw, 440px) * 0.1)", lineHeight: 1.02, marginTop: "0.12em" }}>Virtual Passport</div>
      </div>
    </>
  );
}

// Ivory paper wrapper shared by every interior page. Carries a faint alternating
// ✈️/🌍 watermark and a page number in the lower outer (right) corner. running: someone
// else's passport names its owner in a faint line across the top of every page
// (founder, 2026-10-25: "so we don't get confused that it isn't ours").
// Pinch to zoom an open page (founder, 2026-11-08: "pinch in and out to zoom in and out a passport page
// so they can see the stamps"). Two fingers scale the page 1–3× about the pinch; one finger pans while
// zoomed; pinching back under 1.05× snaps to 1×. At 1× nothing changes: taps open stamps and photos, a
// horizontal swipe turns the page; the book's swipe reads zoomRef and stands down while zoomed. Pure touch
// math — no library — and nothing to prevent: the viewport is already unscalable, and touch-action: none
// keeps a zoomed pan from scrolling the page behind.
function ZoomStage({ children, zoomRef, resetKey }) {
  const [tf, setTf] = useState({ s: 1, x: 0, y: 0 });
  const g = useRef(null);      // the live gesture
  const box = useRef(null);
  useEffect(() => { setTf({ s: 1, x: 0, y: 0 }); }, [resetKey]);
  useEffect(() => { if (zoomRef) zoomRef.current = { zoomed: tf.s > 1.02 }; }, [tf.s, zoomRef]);
  const clamp = (t) => {
    const el = box.current;
    if (!el) return t;
    const w = el.clientWidth, h = el.clientHeight;
    const s = Math.min(3, Math.max(1, t.s));
    const minX = w - w * s, minY = h - h * s;   // the page keeps covering its frame
    return { s, x: Math.min(0, Math.max(minX, t.x)), y: Math.min(0, Math.max(minY, t.y)) };
  };
  const pt = (e, i) => { const r = box.current.getBoundingClientRect(); const t = e.touches[i]; return { x: t.clientX - r.left, y: t.clientY - r.top }; };
  const onStart = (e) => {
    if (e.touches.length === 2) {
      const a = pt(e, 0), b = pt(e, 1);
      g.current = { kind: "pinch", d0: Math.hypot(a.x - b.x, a.y - b.y) || 1, mid: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }, t0: tf };
    } else if (e.touches.length === 1 && tf.s > 1.02) {
      g.current = { kind: "pan", p0: pt(e, 0), t0: tf };
    } else g.current = null;
  };
  const onMove = (e) => {
    const cur = g.current;
    if (!cur) return;
    if (cur.kind === "pinch" && e.touches.length === 2) {
      const a = pt(e, 0), b = pt(e, 1);
      const s = Math.min(3, Math.max(1, cur.t0.s * (Math.hypot(a.x - b.x, a.y - b.y) / cur.d0)));
      // Scale about the pinch midpoint: what sits under the fingers stays under them.
      const m = cur.mid, k = s / cur.t0.s;
      setTf(clamp({ s, x: m.x - (m.x - cur.t0.x) * k, y: m.y - (m.y - cur.t0.y) * k }));
    } else if (cur.kind === "pan" && e.touches.length === 1) {
      const a = pt(e, 0);
      setTf(clamp({ s: cur.t0.s, x: cur.t0.x + (a.x - cur.p0.x), y: cur.t0.y + (a.y - cur.p0.y) }));
    }
  };
  const onEnd = (e) => {
    if (e.touches.length > 0) return;
    g.current = null;
    setTf((t) => (t.s < 1.05 ? { s: 1, x: 0, y: 0 } : t));
  };
  return (
    <div ref={box} onTouchStart={onStart} onTouchMove={onMove} onTouchEnd={onEnd} onTouchCancel={onEnd}
      style={{ position: "absolute", inset: 0, overflow: "hidden", touchAction: tf.s > 1.02 ? "none" : "pan-y" }}>
      <div style={{ position: "absolute", inset: 0, transformOrigin: "0 0", transform: `translate(${tf.x}px, ${tf.y}px) scale(${tf.s})`, transition: g.current ? "none" : "transform 160ms ease-out" }}>
        {children}
      </div>
    </div>
  );
}

function Paper({ children, coverH, pageNo, watermark, grow = false, running = null }) {
  return (
    <div style={{
      background: PAPER, border: `1px solid ${PAPER_EDGE}`, borderRadius: 16,
      padding: 18, position: "relative", overflow: "hidden",
      minHeight: coverH, height: grow ? "auto" : "100%",
      boxShadow: "inset 13px 0 22px -18px rgba(0,0,0,.4), inset -6px 0 14px -12px rgba(0,0,0,.2)",
    }}>
      {watermark && (
        <div aria-hidden style={{ position: "absolute", inset: 0, display: "grid", placeItems: "center", opacity: 0.06, fontSize: 180, pointerEvents: "none" }}>{watermark}</div>
      )}
      {running && (
        <div aria-hidden style={{ position: "absolute", top: 5, left: 16, right: 16, textAlign: "center", fontFamily: MONO, fontSize: fs(8.5), letterSpacing: ".2em", textTransform: "uppercase", color: INK3, opacity: 0.7, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis", pointerEvents: "none" }}>{running}</div>
      )}
      <div style={{ position: "relative", height: grow ? "auto" : "100%", overflow: grow ? "visible" : "hidden" }}>{children}</div>
      {pageNo != null && (
        <div aria-hidden style={{ position: "absolute", bottom: 10, [pageNo % 2 === 0 ? "left" : "right"]: 16, fontFamily: MONO, fontSize: fs(10.5), color: INK3, opacity: 0.75, pointerEvents: "none" }}>{pageNo}</div>
      )}
    </div>
  );
}

// Page 0 — the ownership page (passport-inspired, clearly fictional). It carries the collectible
// stamps (City Boards, 2026-10-28: "place the stamp in the first page … reasonable in size, not too
// big, not too small"; Stamp with a friend, 2026-11-26) in the open space under the counts, pressed
// slightly askew like real stamps. Founder 2026-12-08: the one stamp was "too big" and all of them
// must fit, so they sit in a row, about a quarter of the page wide each, smaller when there are
// several. The owner taps one to change who sees it. Unless it's set to Everyone, it stays out of a
// shared picture of the page.
function OwnershipPage({ holder, homeCountry, countries, totalStamps, coverH, pageNo, watermark, collectibles = [], tiers = false, onOpenCollectible = null, founding = null, foundingProgress = null }) {
  // The Founding stamp (2026-12-16): alone, it sits bottom-right the way the mock had it; with collectibles
  // on the page it leads their row so everything still fits on page one.
  const withRow = founding && collectibles.length > 0;
  const Field = ({ label, value }) => (
    <div>
      <div className="uppercase" style={{ fontFamily: MONO, fontSize: fs(8.5), letterSpacing: ".1em", color: INK3 }}>{label}</div>
      <div style={{ fontFamily: SERIF, fontSize: fs(18), color: INK, lineHeight: 1.15, marginTop: 1 }}>{value}</div>
    </div>
  );
  return (
    <Paper coverH={coverH} pageNo={pageNo} watermark={watermark}>
      <div style={{ position: "relative", height: "100%", display: "flex", flexDirection: "column" }}>
        <div className="uppercase" style={{ fontFamily: MONO, fontSize: fs(9.5), letterSpacing: ".22em", color: STAMP }}>Globeskimmers</div>
        <h2 style={{ fontFamily: SERIF, fontSize: fs(29), color: INK, lineHeight: 1.06, marginTop: 6 }}>
          {holder ? `${holder}’s Virtual Passport` : "My Virtual Passport"}
        </h2>

        <div className="grid grid-cols-2 gap-x-3 gap-y-4" style={{ marginTop: 24 }}>
          {homeCountry ? <Field label="Home Country" value={homeCountry} /> : null}
          <Field label="Countries Explored" value={countries} />
          <Field label="Stamps Collected" value={totalStamps} />
        </div>

        <p style={{ fontFamily: SERIF, fontSize: fs(14), color: INK3, lineHeight: 1.5, marginTop: 20, maxWidth: "92%" }}>
          A personal collection of places explored with Globeskimmers.
        </p>

        {collectibles.length ? <CollectiblesOnPage items={collectibles} tiers={tiers} onOpen={onOpenCollectible} founding={withRow ? founding : null} /> : null}

        <div style={{ marginTop: "auto", paddingTop: 10 }}>
          {founding && !withRow ? <FoundingOnPage item={founding} tiers={tiers} /> : null}
          {!founding && foundingProgress?.eligible ? <FoundingLine p={foundingProgress} /> : null}
          <div className="uppercase" style={{ fontFamily: MONO, fontSize: fs(8), letterSpacing: ".12em", color: INK3, opacity: 0.8, paddingTop: 10 }}>
            Not a government document · A keepsake travel journal
          </div>
        </div>
      </div>
    </Paper>
  );
}

// The Founding stamp on its own: the words on the left, the stamp bottom-right (the 2026-12-16 mock).
function FoundingOnPage({ item, tiers }) {
  const tier = tiers ? item.visibility || null : null;
  const year = new Date(item.earned_at || Date.now()).getFullYear();
  return (
    <div style={{ display: "flex", alignItems: "flex-end", justifyContent: "space-between", gap: 12 }} data-html2canvas-ignore={tiers && item.visibility !== "public" ? "true" : undefined}>
      <div style={{ minWidth: 0, paddingBottom: 6 }}>
        <div style={{ fontFamily: SERIF, fontSize: fs(15), color: INK, lineHeight: 1.1 }}>Founding stamp</div>
        <div className="uppercase" style={{ marginTop: 3, fontFamily: MONO, fontSize: fs(7.5), letterSpacing: ".12em", color: INK3 }}>
          {tier ? `${PP_TIER_MARK[tier]} ` : ""}No. {item.milestone} · {FOUNDING_LINE.replace("The ", "")}
        </div>
      </div>
      <div style={{ flex: "0 0 auto", height: `calc(${PAGE_W} * 0.3)`, width: `calc(${PAGE_W} * 0.3)`, marginRight: 4 }}>
        <FoundingStamp number={item.milestone} year={year} size="100%" />
      </div>
    </div>
  );
}
// The Founding stamp in the collectibles row (same sizing as the small collectibles).
function FoundingInRow({ item, tiers }) {
  const tier = tiers ? item.visibility || null : null;
  const year = new Date(item.earned_at || Date.now()).getFullYear();
  const artH = `calc(${PAGE_W} * 0.24)`;
  return (
    <div style={{ flex: "0 1 46%", minWidth: 0, display: "flex", flexDirection: "column", alignItems: "center", textAlign: "center" }} data-html2canvas-ignore={tiers && item.visibility !== "public" ? "true" : undefined}>
      <div style={{ height: artH, width: artH }}><FoundingStamp number={item.milestone} year={year} size="100%" tilt={-4} /></div>
      <span style={{ display: "block", marginTop: 6, fontFamily: SERIF, fontSize: fs(13), color: INK, lineHeight: 1.1 }}>Founding stamp</span>
      <span style={{ display: "block", marginTop: 2, fontFamily: MONO, fontSize: fs(7.5), letterSpacing: ".12em", textTransform: "uppercase", color: INK3, whiteSpace: "nowrap" }}>
        {tier ? `${PP_TIER_MARK[tier]} ` : ""}No. {item.milestone} · First thousand
      </span>
    </div>
  );
}
// Before it is earned, one of the first thousand sees where they stand — a ledger line, not a promise.
function FoundingLine({ p }) {
  const need = p.need || 5;
  const left = p.places >= need ? "one verified stamp to go" : `${p.places} of ${need} places`;
  return (
    <div className="uppercase" style={{ fontFamily: MONO, fontSize: fs(7.5), letterSpacing: ".12em", color: INK3, paddingBottom: 2 }}>
      Founding stamp · {FOUNDING_LINE.replace("The ", "")} · {left}
    </div>
  );
}

// What each collectible was earned for — the small line under it, and its spoken label.
const CB_SOURCE_LINE = { city_boards: "City Boards", friend: "With a friend" };
const CB_SOURCE_FOR = { city_boards: "for sharing photos with City Boards", friend: "for stamping with a friend" };
const CB_TILT = [-3, 2.5, -2, 3];
// The page is min(94vw, 440px) wide (coverH = 1.6× that); the art is sized off that width, not the
// viewport height, so it keeps its share of the page on every phone.
const PAGE_W = "min(94vw, 440px)";

function CollectiblesOnPage({ items, tiers, onOpen, founding = null }) {
  const several = items.length + (founding ? 1 : 0) > 1;
  return (
    <div style={{ flex: 1, minHeight: 0, display: "flex", flexWrap: "wrap", alignItems: "flex-start", alignContent: "center", justifyContent: "center", gap: several ? "6px 14px" : 0, padding: "12px 0 4px" }}>
      {founding ? <FoundingInRow item={founding} tiers={tiers} /> : null}
      {items.map((item, i) => <CollectibleOnPage key={item.id || item.badge} item={item} idx={i} small={several} tiers={tiers} onOpen={onOpen} />)}
    </div>
  );
}

function CollectibleOnPage({ item, idx = 0, small = false, tiers, onOpen }) {
  const c = collectibleOf(item.badge);
  if (!c) return null;
  const tier = tiers ? item.visibility || null : null;
  const source = item.source === "friend" ? "friend" : "city_boards";
  const label = `${c.title}, collectible stamp ${CB_SOURCE_FOR[source]}${tier ? `, ${PP_TIER_WORD[tier]}` : ""}`;
  const artH = `calc(${PAGE_W} * ${small ? 0.24 : 0.3})`;   // ≈ 88px / 110px on a 390px phone, 106 / 132 at most
  const body = (
    <>
      <img src={c.art} alt="" draggable={false}
        style={{ display: "block", height: artH, width: "auto", maxWidth: "100%", objectFit: "contain", transform: `rotate(${CB_TILT[idx % CB_TILT.length]}deg)`, filter: "drop-shadow(0 4px 8px rgba(7,27,51,.26))" }} />
      <span style={{ display: "block", marginTop: 6, fontFamily: SERIF, fontSize: fs(small ? 13 : 15), color: INK, lineHeight: 1.1 }}>{c.title}</span>
      <span style={{ display: "block", marginTop: 2, fontFamily: MONO, fontSize: fs(7.5), letterSpacing: ".12em", textTransform: "uppercase", color: INK3, whiteSpace: "nowrap" }}>
        {tier ? `${PP_TIER_MARK[tier]} ` : ""}Collectible · {CB_SOURCE_LINE[source]}
      </span>
    </>
  );
  const box = { flex: small ? "0 1 46%" : "0 1 100%", minWidth: 0, display: "flex", flexDirection: "column", alignItems: "center", padding: 0, background: "transparent", border: 0, textAlign: "center" };
  // A picture of the page (Share) leaves it out unless the owner set it to Everyone.
  const skip = tiers && item.visibility !== "public" ? "true" : undefined;
  return onOpen
    ? <button type="button" onClick={() => onOpen(item)} aria-label={label} data-html2canvas-ignore={skip} style={{ ...box, cursor: "pointer" }}>{body}</button>
    : <div role="img" aria-label={label} data-html2canvas-ignore={skip} style={box}>{body}</div>;
}

// A page of stamps — can mix countries (each stamp carries its own place).
// In the booklet: two halves, top and bottom, each stamp compact and placed at
// its own spot in its half (from its id, so it never jumps); a lone stamp takes
// one half. share: the hidden copy a page share captures — the stamps at full
// share size, centred, the way pages were shared before (it may grow taller than
// a page; the share frame scales it to fit).
const SPOT = ["flex-start", "center", "flex-end"];
function StampPage({ pg, onOpenStamp, coverH, pageNo, watermark, pageW, share = false, tiers = false, running = null, onOpenPhoto = null }) {
  if (pg.stamps.length === 1 && isPhotoFirst(pg.stamps[0])) {
    return (
      <Paper coverH={coverH} pageNo={pageNo} watermark={watermark} running={running}>
        <div style={{ position: "relative", height: "100%", display: "flex", flexDirection: "column", alignItems: "center", paddingBottom: 18 }}>
          <PhotoFirstToken stamp={pg.stamps[0]} onOpen={() => onOpenStamp(pg.stamps[0].id)} pageW={pageW} onPhoto={onOpenPhoto ? (i) => onOpenPhoto(pg.stamps[0].id, i) : null} />
        </div>
      </Paper>
    );
  }
  if (share) {
    return (
      <Paper coverH={coverH} pageNo={pageNo} watermark={watermark} grow>
        <div style={{ position: "relative", minHeight: `calc(${coverH} - 38px)`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: pg.stamps.length <= 1 ? "center" : "space-around", gap: 18, paddingTop: 12, paddingBottom: 22 }}>
          {pg.stamps.map((s, j) => <StampToken key={s.id} stamp={s} idx={j} onOpen={() => {}} pageW={pageW} />)}
        </div>
      </Paper>
    );
  }
  const spot = (s) => { const h = hashStr(s.id || s.name); return { justifyContent: SPOT[h % 3], alignItems: SPOT[(h >>> 3) % 3] }; };
  // Two stamps: one region each, sized to what each needs. One stamp: the top
  // or the bottom half (from its id), or the whole page when it's taller.
  const fsScale = readFontScale();
  const need = (s) => compactH(s, pageW, fsScale) + SLOT_PAD;
  const lone = pg.stamps.length === 1 ? pg.stamps[0] : null;
  const halves = pg.full || (lone && need(lone) > halfH(pageW)) ? [pg.stamps[0]]
    : !lone ? pg.stamps.slice(0, 2)
    : hashStr(lone.id || lone.name) % 2 ? [null, lone] : [lone, null];
  const rows = halves.length === 1 ? "1fr" : !lone ? `${Math.round(need(halves[0]))}fr ${Math.round(need(halves[1]))}fr` : "1fr 1fr";
  return (
    <Paper coverH={coverH} pageNo={pageNo} watermark={watermark} running={running}>
      <div style={{ position: "relative", height: "100%", display: "grid", gridTemplateRows: rows, gap: HALF_PAD.gap, paddingTop: HALF_PAD.top, paddingBottom: HALF_PAD.bottom }}>
        {halves.map((s, j) => (
          <div key={s ? s.id : `empty-${j}`} style={{ display: "flex", minHeight: 0, padding: "2px 4px", ...(s ? spot(s) : {}), ...(pg.full ? { justifyContent: "center", alignItems: "center" } : {}) }}>
            {s && <StampToken stamp={s} idx={j} onOpen={() => onOpenStamp(s.id)} pageW={pageW} compact tierMark={tiers} onPhoto={onOpenPhoto ? (i) => onOpenPhoto(s.id, i) : null} />}
          </div>
        ))}
      </div>
    </Paper>
  );
}

// Share analytics (founder, 2026-09-28: per month, stamps vs shares per
// platform, and story vs post vs message). iOS reports the app picked in the
// share sheet (@capacitor/share → activityType: an iOS extension id, or on
// Android the chosen app's package name); the browser's Web Share reports
// nothing, so those land as "unknown". Pattern-matched so an exact id can
// drift without losing the platform. Android Messenger is com.facebook.orca.
const platformFromActivity = (a) => {
  const s = String(a || "").toLowerCase();
  if (!s) return null;
  if (s.includes("instagram")) return "instagram";
  if (s.includes("messenger") || s.includes("facebook.orca")) return "messenger";
  if (s.includes("facebook")) return "facebook";
  if (s.includes("whatsapp")) return "whatsapp";
  if (s.includes("musically") || s.includes("tiktok")) return "tiktok";
  if (s.includes("picaboo") || s.includes("snapchat")) return "snapchat";
  if (s.includes("tweetie") || s.includes("twitter")) return "x";
  if (s.includes("activity.message") || s.includes("apps.messaging") || s.includes("android.mms")) return "messages";
  if (s.includes("activity.mail") || s.includes("android.gm")) return "mail";
  if (s.includes("savetocameraroll") || s.includes("apps.photos")) return "saved";
  if (s.includes("copytopasteboard")) return "copied";
  return "other";
};
const shareMeta = (p) => ({
  format: p?.use || "story",           // story | post | message (what the admin table splits by)
  preset: p?.preset || null,
  mix: p?.use !== "story" ? (p?.mix || "page") : "page",
  photos_on_page: (p?.photos || []).length,
  target: p?.target || null,
});
const revokeSlides = (slides) => (slides || []).forEach((x) => { try { if (x?.url) URL.revokeObjectURL(x.url); } catch { /* ignore */ } });

// Blank ivory page — trailing fresh pages waiting for stamps.
function EmptyCollectionPage({ coverH, pageNo, watermark, first = false, running = null }) {
  return (
    <Paper coverH={coverH} pageNo={pageNo} watermark={watermark} running={running}>
      {first && (
        <div className="absolute inset-0 flex flex-col items-center justify-center text-center px-8" style={{ pointerEvents: "none" }}>
          <p style={{ fontFamily: SERIF, fontSize: fs(20), color: INK, lineHeight: 1.25 }}>Your first stamp lands here.</p>
          <p style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".14em", color: INK3, marginTop: 8, textTransform: "uppercase" }}>Earned by being there</p>
        </div>
      )}
    </Paper>
  );
}

export default function PassportBook({
  stamps, holder, homeCountry, countries, totalStamps, onOpenStamp,
  onOpenPhoto = null,     // (stampId, photoIndex): a memory photo tapped on a page opens full screen (2026-11-08)
  coverUrl = PASSPORT_COVER_URL,
  renderUnderPage = null, // (pageStamps) => node — the Blotter strip under an open page
  showTiers = false,      // the owner's view: corner marks + tier-aware picture shares
  visiting = false,       // someone else's passport: their name on the cover and atop each page
  swipeToOpen = true,     // false inside Home's Virtual Passport tab: a swipe on the closed cover changes tabs
  collectibles = null,    // the placed collectible stamps (City Boards, Stamp with a friend): all of them sit on the ownership page
  onOpenCollectible = null, // (item) => void — the owner's tap on it
  foundingProgress = null,  // the owner's standing toward the Founding stamp ({ eligible, places, verified, need }) — null for visitors
}) {
  // The cover art reads "My Virtual Passport" (founder, 2026-10-25: a friend's "looks like mine"),
  // so someone else's names them: "Mary’s Virtual Passport" on the cover and every page.
  const owner = visiting && holder ? String(holder).trim() : "";
  const bookName = owner ? `${owner}’s Virtual Passport` : "My Virtual Passport";
  const reduce = useReducedMotion();
  const [open, setOpen] = useState(false);
  const [[page, dir], setPage] = useState([0, 0]); // 0 = ownership, 1..N = stamp pages
  const firstRender = useRef(true);
  const [hintSeen, setHintSeen] = useState(() => {
    try { return !!localStorage.getItem("pp_book_opened"); } catch { return false; }
  });
  useEffect(() => { firstRender.current = false; }, []);

  // Page width drives every stamp size, so heights stay a constant fraction of
  // the page across phones — which lets us paginate to fit with NO scrolling.
  const [pageW, setPageW] = useState(() => {
    try { return Math.min(0.94 * window.innerWidth, 440); } catch { return 360; }
  });
  useEffect(() => {
    const onR = () => { try { setPageW(Math.min(0.94 * window.innerWidth, 440)); } catch { /* ignore */ } };
    window.addEventListener("resize", onR);
    window.addEventListener("orientationchange", onR);
    return () => { window.removeEventListener("resize", onR); window.removeEventListener("orientationchange", onR); };
  }, []);

  // Two stamps to a page (packBookPages above). The page width drives every
  // stamp size, so a half always fits its stamp — no scrolling, on any phone.
  const bookPages = useMemo(() => packBookPages(stamps, pageW, readFontScale()), [stamps, pageW]);

  const stampCount = bookPages.length;
  const MIN_TOTAL = 10; // a fresh passport ships as a 10-page booklet to flip through
  // ownership + every stamp page + always ≥1 trailing blank (auto-grows as stamps fill up)
  const total = Math.max(MIN_TOTAL, 1 + stampCount + 1);
  // Deleting a stamp (or rotating the phone, which repacks the pages) can shrink
  // `total` while the book is open — pull `page` back onto the last page so the
  // indicator never reads "11 / 10" and Next never re-enables past the end.
  useEffect(() => {
    if (page > total - 1) setPage([Math.max(0, total - 1), 0]);
  }, [page, total]);
  const openBook = useCallback(() => {
    setOpen(true);
    try { localStorage.setItem("pp_book_opened", "1"); } catch { /* ignore */ }
    setHintSeen(true);
  }, []);
  const closeBook = useCallback(() => { setOpen(false); setPage([0, 0]); }, []);
  const go = useCallback((delta) => {
    setPage(([p]) => {
      const next = Math.min(total - 1, Math.max(0, p + delta));
      return [next, next === p ? 0 : Math.sign(delta)];
    });
  }, [total]);

  // Swipe via raw touch (reliable in the iOS WebView, unlike framer drag).
  // Vertical scroll is preserved — we only act on a mostly-horizontal swipe.
  const touch = useRef(null);
  const zoomRef = useRef({ zoomed: false });   // ZoomStage: the open page's pinch state (2026-11-08)
  const onTouchStart = useCallback((e) => {
    // Two fingers, or a page already zoomed in: the pinch and the pan are the page's, not a turn.
    if ((e.touches && e.touches.length > 1) || zoomRef.current?.zoomed) { touch.current = null; return; }
    const t = e.changedTouches[0];
    touch.current = { x: t.clientX, y: t.clientY };
  }, []);
  const onTouchEnd = useCallback((e) => {
    if (!touch.current) return;
    if ((e.touches && e.touches.length > 0) || zoomRef.current?.zoomed) { touch.current = null; return; }
    const t = e.changedTouches[0];
    const dx = t.clientX - touch.current.x;
    const dy = t.clientY - touch.current.y;
    touch.current = null;
    if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy) * 1.2) return; // not a horizontal swipe
    if (!open) { if (dx < 0 && swipeToOpen) openBook(); return; }       // swipe left on cover → open
    if (dx < 0) go(1);                                                  // swipe left → next page
    else if (page === 0) closeBook();                                   // swipe right on page 1 → back to cover
    else go(-1);                                                        // swipe right → previous page
  }, [open, openBook, go, page, closeBook, swipeToOpen]);

  // Keyboard: Enter/Space open · ← → turn · Esc close.
  const onKey = useCallback((e) => {
    if (!open) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openBook(); } return; }
    if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
    else if (e.key === "Escape") { e.preventDefault(); closeBook(); }
  }, [open, openBook, go, closeBook]);

  // Responsive closed footprint. Cropped cover is 1:1.6; fill the width.
  const coverW = "min(94vw, 440px)";
  const coverH = "calc(min(94vw, 440px) * 1.6)";

  const dur = reduce ? 0.12 : 0.85;
  const pageDur = reduce ? 0.1 : 0.5;

  const pageVariants = {
    enter: (d) => reduce ? { opacity: 0 } : { x: d > 0 ? "42%" : "-42%", rotateY: d > 0 ? 16 : -16, opacity: 0 },
    center: { x: 0, rotateY: 0, opacity: 1 },
    exit: (d) => reduce ? { opacity: 0 } : { x: d > 0 ? "-42%" : "42%", rotateY: d > 0 ? -16 : 16, opacity: 0 },
  };

  const renderPage = (idx) => {
    const pageNo = idx + 1;
    const watermark = idx % 2 === 0 ? "🌍" : "✈️"; // alternate earth / airplane
    if (idx === 0) return <OwnershipPage holder={holder} homeCountry={homeCountry} countries={countries} totalStamps={totalStamps} coverH={coverH} pageNo={pageNo} watermark={watermark}
      collectibles={(collectibles || []).filter((c) => c.source !== "founding" && collectibleOf(c.badge))} founding={(collectibles || []).find((c) => c.source === "founding") || null}
      foundingProgress={foundingProgress} tiers={showTiers} onOpenCollectible={onOpenCollectible} />;
    const ci = idx - 1; // 0-based index into the collection (stamp pages, then blanks)
    const running = owner ? bookName : null;
    if (ci < stampCount) return <StampPage pg={bookPages[ci]} onOpenStamp={onOpenStamp} onOpenPhoto={onOpenPhoto} coverH={coverH} pageNo={pageNo} watermark={watermark} pageW={pageW} tiers={showTiers} running={running} />;
    return <EmptyCollectionPage coverH={coverH} pageNo={pageNo} watermark={watermark} first={ci === stampCount && stampCount === 0} running={running} />;
  };

  const pageLabel = owner ? `${bookName}, page ${page + 1} of ${total}` : `Page ${page + 1} of ${total}`;

  // Share the current page as a branded image. Two taps on purpose: the first
  // renders (html2canvas takes a moment, and WebKit only lets navigator.share
  // run inside a user gesture — calling it after the render is why the button
  // "did nothing" on the founder's phone, 2026-09-26); the preview's own Share
  // button then hands the file to the native sheet (Instagram, Facebook,
  // Snapchat, X, Messages — whatever is installed). A native build that carries
  // @capacitor/share + @capacitor/filesystem goes through the plugin (always
  // opens the sheet); otherwise the Web Share API; on the web a plain download.
  // Every failure says why — never silent.
  const activePageRef = useRef(null);
  // The hidden hero page: one chosen stamp at HERO_FRAC ("Updated B") that a
  // single-stamp share captures instead of the on-screen page. Kept in the DOM
  // (offscreen) so html2canvas can draw it with the booklet's exact fonts.
  const heroRef = useRef(null);
  const [heroStamp, setHeroStamp] = useState(null);
  // The hidden share page: the open page at share size (StampPage share). A page
  // share captures this, not the compact page on screen, so shared pages stay as
  // big as before (founder, 2026-10-05). A photo-first page shares as it shows.
  const sharePageRef = useRef(null);
  const [sharing, setSharing] = useState(false);
  // preview: { status: "rendering" } | { status: "ready", url, blob, dataUrl } | { status: "error", message }
  // The overlay appears the instant Share is tapped (founder, 2026-09-27: the
  // tap "did nothing" on the phone even with the new bundle), so a slow or
  // failed render is visible on screen, not only in a toast.
  const [preview, setPreview] = useState(null);
  // Which tiers this picture share may include ('public' | 'followers' | 'inner'); 🔒 never.
  const [shareTier, setShareTier] = useState(null);
  const shareOk = useCallback((st) => {
    const t = ppTierOf(st);
    if (t == null) return true;
    if (t === "me") return false;
    return PP_TIER_RANK[t] <= PP_TIER_RANK[shareTier || "public"];
  }, [shareTier]);
  const renderCurrentPage = useCallback(async () => {
    if (sharing) return;
    // The page element: the ref first, else the DOM marker (a forwarded ref
    // that misses would otherwise make the button a silent no-op).
    let el = sharePageRef.current || activePageRef.current || (typeof document !== "undefined" ? document.querySelector("[data-pp-active-page]") : null);
    if (!el) { setPreview({ status: "error", message: "The page isn't on screen yet — open the passport and try again." }); return; }
    // Two stamps too big to share together at full size would print smaller
    // (the share frame scales a tall page down). Open on the first stamp at full
    // size instead; the preview still offers the other stamp and the whole page.
    const pgNow = page >= 1 && page - 1 < bookPages.length ? bookPages[page - 1] : null;
    // The owner's page may hold mixed tiers (founder, 2026-10-15): a picture is forever,
    // so it is cleaned by default — the sheet asks which tiers may ride before any pixels
    // render, and 🔒 Only me never rides in a page picture.
    if (showTiers && pgNow && !shareTier) {
      const tiers = pgNow.stamps.map(ppTierOf);
      const n = (t) => tiers.filter((x) => x === t).length;
      const counts = { public: n("public") + tiers.filter((x) => x == null).length, followers: n("followers"), inner: n("inner"), me: n("me") };
      if (!counts.public && !counts.followers && !counts.inner) {
        setPreview({ status: "error", message: "Everything on this page is 🔒 Only me. To share a stamp, first change who can see it." });
        return;
      }
      if (counts.followers || counts.inner || counts.me) { setPreview({ status: "choose", counts }); return; }
    }
    const shareStamps = pgNow ? pgNow.stamps.filter(shareOk) : [];
    const heroFirst = el === sharePageRef.current && pgNow && shareStamps.length > 1 && el.offsetHeight > pageW * 1.6 + 4 ? shareStamps[0] : null;
    setSharing(true);
    setPreview({ status: "rendering" });
    try {
      if (heroFirst) {
        setHeroStamp(heroFirst);
        await new Promise((r) => setTimeout(r, 60)); // let the hero node paint
        el = heroRef.current || el;
      }
      const timeout = new Promise((_, rej) => setTimeout(() => rej(new Error("rendering took too long")), 25000));
      const pageCanvas = await Promise.race([
        // onclone drops the page's inset spine shadow from the copy that is
        // drawn: html2canvas 1.4 paints an inset box-shadow as a dark fill
        // over the whole page (measured 2026-09-28). The screen keeps it.
        html2canvas(el, {
          useCORS: true, backgroundColor: "#FBF6EC", scale: 2, logging: false, imageTimeout: 8000,
          onclone: (doc) => { doc.querySelectorAll("[data-pp-active-page] *, [data-pp-share-page] *").forEach((n) => { if (n.style && /inset/.test(n.style.boxShadow || "")) n.style.boxShadow = "none"; }); },
        }),
        timeout,
      ]);
      const img = await composeShare(pageCanvas, "story_meta");
      // The memory photos on THIS page, in page order — the carousel's slides 2+.
      const pg = page >= 1 && page - 1 < bookPages.length ? bookPages[page - 1] : null;
      const pgShare = pg ? pg.stamps.filter(shareOk) : [];
      const photos = pgShare.flatMap((st) => (st.photos || []).filter((ph) => ph && ph.photo_url).map((ph) => ({ src: ph.photo_url, stamp: st })));
      if (!heroFirst) setHeroStamp(null);
      // The growth link: every share carries the traveler's landing URL —
      // the research's one multiplier (installs-per-share). Fetched lazily,
      // never blocks the render.
      let shareUrl = null;
      try { const { data: sl } = await getShareLink(); shareUrl = sl?.url || null; } catch { /* the image still shares */ }
      setPreview({ status: "ready", target: "instagram", use: "story", preset: "story_meta", subject: heroFirst ? heroFirst.id : "page", shareUrl, pageStamps: pgShare, pageCanvas, photos, mix: photos.length > 0 ? "both" : "page", slides: null, slidesPreset: null, slidesBusy: false, slideFailed: 0, ...img });
      logEvent("passport_share_open", { photos_on_page: photos.length }, "Passport");
    } catch (e) {
      try { console.error("[passport share] render failed", e); } catch { /* ignore */ }
      setPreview({ status: "error", message: e?.message || String(e) });
    } finally { setSharing(false); }
  }, [sharing, page, bookPages, pageW, showTiers, shareTier, shareOk]);
  // The chooser's pick: allow that tier, let the filtered share node paint, then render.
  const proceedShare = useCallback(async (tier) => {
    setShareTier(tier);
    setPreview({ status: "rendering" });
    await new Promise((r) => setTimeout(r, 120));
    setSharing(false);
    renderShareNow.current?.();
  }, []);
  const renderShareNow = useRef(null);
  useEffect(() => { renderShareNow.current = renderCurrentPage; });

  // Re-render the preview around ONE stamp (subject) or back to the page.
  const chooseSubject = useCallback(async (stampOrNull) => {
    if (!preview || preview.status !== "ready") return;
    if (stampOrNull && ppTierOf(stampOrNull) === "me") { showToast("This stamp is Only me. To share it, first change who can see it.", "error"); return; }
    setHeroStamp(stampOrNull);
    setPreview((p) => ({ ...p, status: "rendering", subject: stampOrNull ? stampOrNull.id : "page" }));
    try {
      await new Promise((r) => setTimeout(r, 60)); // let the hero node paint
      const el = stampOrNull ? heroRef.current : (sharePageRef.current || activePageRef.current || document.querySelector("[data-pp-active-page]"));
      if (!el) throw new Error("nothing to render");
      const pageCanvas = await html2canvas(el, {
        useCORS: true, backgroundColor: "#FBF6EC", scale: 2, logging: false, imageTimeout: 8000,
        onclone: (doc) => { doc.querySelectorAll("*").forEach((n) => { if (n.style && /inset/.test(n.style.boxShadow || "")) n.style.boxShadow = "none"; }); },
      });
      const img = await composeShare(pageCanvas, preview.preset || "story_meta");
      setPreview((p) => (p && { ...p, status: "ready", pageCanvas, subject: stampOrNull ? stampOrNull.id : "page", ...img }));
    } catch (e) {
      setPreview((p) => (p && { ...p, status: "ready" }));
      showToast(e?.message || "Could not render that stamp", "error");
    }
  }, [preview]);
  const slidesJob = useRef(0);
  const closePreview = useCallback(() => {
    slidesJob.current += 1; // cancels a slide build in flight
    setShareTier(null);
    setPreview((p) => { if (p?.url) { try { URL.revokeObjectURL(p.url); } catch { /* ignore */ } } revokeSlides(p?.slides); return null; });
  }, []);
  // Build the photo slides ahead of the Share tap: iOS only opens the sheet
  // when share() runs inside the tap itself.
  const buildSlides = useCallback(async (photos, presetId, cap) => {
    const job = ++slidesJob.current;
    setPreview((p) => (p && p.status === "ready" ? { ...p, slidesBusy: true } : p));
    const out = []; let failed = 0;
    for (const ph of (photos || []).slice(0, Math.max(0, Math.min(MAX_PHOTO_SLIDES, cap)))) {
      try { out.push(await photoSlide(ph.src, ph.stamp, presetId)); } catch { failed += 1; }
    }
    if (job !== slidesJob.current) { revokeSlides(out); return; }
    setPreview((p) => {
      if (!p || p.status !== "ready") { revokeSlides(out); return p; }
      revokeSlides(p.slides);
      return { ...p, slides: out, slidesPreset: presetId, slideFailed: failed, slidesBusy: false };
    });
  }, []);
  // A share can carry several images only as a post or a message, and only
  // where the destination takes more than one.
  const carouselFor = (p) => !!p && p.use !== "story" && targetById(p.target).max > 1 && (p.photos || []).length > 0;
  const needSlides = (p) => carouselFor(p) && p.mix !== "page" && (!p.slides || p.slidesPreset !== p.preset) && !p.slidesBusy;
  // What a post carries (founder, 2026-09-28: "let the user choose between the
  // slide 1 design or slide 2"): "page" = the stamp page with its photo
  // thumbnails, "photos" = each memory photo full size with the I was here!
  // band, "both" = the carousel, page first.
  const chooseMix = useCallback((mix) => {
    if (!preview || preview.status !== "ready" || preview.mix === mix) return;
    const next = { ...preview, mix };
    setPreview((p) => ({ ...p, mix }));
    if (needSlides(next)) buildSlides(next.photos, next.preset, targetById(next.target).max - (mix === "photos" ? 0 : 1));
  }, [preview, buildSlides]);
  // Destination + use → a preset; re-frame the already-rendered page (no second
  // html2canvas). Photo slides are rebuilt when the shape changes: Instagram
  // needs every carousel image in one shape.
  const chooseTarget = useCallback(async (targetId, useWanted) => {
    if (!preview || preview.status !== "ready") return;
    const t = targetById(targetId);
    const use = t.uses[useWanted] ? useWanted : (t.uses[preview.use] ? preview.use : Object.keys(t.uses)[0]);
    const preset = t.uses[use];
    if (t.id === preview.target && use === preview.use) return;
    try {
      const img = preset === preview.preset ? null : await composeShare(preview.pageCanvas, preset);
      const next = { ...preview, target: t.id, use, preset, ...(img || {}) };
      setPreview((p) => {
        if (img && p?.url) { try { URL.revokeObjectURL(p.url); } catch { /* ignore */ } }
        return { ...p, target: t.id, use, preset, ...(img || {}) };
      });
      if (needSlides(next)) buildSlides(next.photos, preset, t.max - (next.mix === "photos" ? 0 : 1));
    } catch (e) { setPreview({ status: "error", message: e?.message || String(e) }); }
  }, [preview, buildSlides]);
  const shareRendered = useCallback(async () => {
    if (!preview || preview.status !== "ready") return;
    const mix = carouselFor(preview) ? (preview.mix || "page") : "page";
    if (mix !== "page" && preview.slidesBusy) return; // slides still being drawn
    const carousel = mix !== "page" && preview.slidesPreset === preview.preset ? (preview.slides || []) : [];
    // "My photos" posts the photo slides alone; if none could be drawn, the page goes instead.
    const includePage = mix !== "photos" || !carousel.length;
    const text = preview.shareUrl ? `My Virtual Passport on Globeskimmers 🛂 ${preview.shareUrl}` : "My Virtual Passport on Globeskimmers 🛂";
    try {
      if (Capacitor.isNativePlatform() && Capacitor.isPluginAvailable("Share") && Capacitor.isPluginAvailable("Filesystem")) {
        const { Filesystem, Directory } = await import("@capacitor/filesystem");
        const { Share } = await import("@capacitor/share");
        const uris = [];
        if (includePage) {
          const w = await Filesystem.writeFile({ path: `globeskimmers-passport-${preview.preset || "story_meta"}.png`, data: String(preview.dataUrl).split(",")[1], directory: Directory.Cache });
          uris.push(w.uri);
        }
        for (let i = 0; i < carousel.length; i++) {
          const ws = await Filesystem.writeFile({ path: `globeskimmers-passport-photo-${i + 1}.jpg`, data: String(carousel[i].dataUrl).split(",")[1], directory: Directory.Cache });
          uris.push(ws.uri);
        }
        const res = await Share.share({ title: "My Virtual Passport", text, url: preview.shareUrl || undefined, files: uris });
        logEvent("passport_share", { ...shareMeta(preview), images: uris.length, via: "app", activity: res?.activityType || null, platform: platformFromActivity(res?.activityType) || preview.target || "unknown" }, "Passport");
        closePreview(); return;
      }
      // Files are built synchronously from blobs already in memory, so share()
      // still runs inside the tap.
      const files = (includePage ? [new File([preview.blob], `globeskimmers-passport-${preview.preset || "story_meta"}.png`, { type: "image/png" })] : [])
        .concat(carousel.map((x, i) => new File([x.blob], `globeskimmers-passport-photo-${i + 1}.jpg`, { type: "image/jpeg" })));
      if (navigator.canShare && navigator.canShare({ files })) {
        await navigator.share({ files, title: "My Virtual Passport", text });
        logEvent("passport_share", { ...shareMeta(preview), images: files.length, via: "web", platform: preview.target || "unknown" }, "Passport");
        closePreview(); return;
      }
      if (files.length > 1 && navigator.canShare && navigator.canShare({ files: [files[0]] })) {
        await navigator.share({ files: [files[0]], title: "My Virtual Passport", text });
        logEvent("passport_share", { ...shareMeta(preview), images: 1, via: "web", partial: true, platform: preview.target || "unknown" }, "Passport");
        showToast(includePage ? "Your phone shared the stamp page only — add the photos from your camera roll" : "Your phone shared the first photo only — add the rest from your camera roll", "error");
        closePreview(); return;
      }
      if (!Capacitor.isNativePlatform()) {
        const a = document.createElement("a"); a.href = preview.url; a.download = "globeskimmers-passport.png";
        document.body.appendChild(a); a.click(); a.remove();
        logEvent("passport_share", { ...shareMeta(preview), images: 1, via: "download", platform: "saved" }, "Passport");
        showToast("Image saved", "success"); return;
      }
      showToast("This version of the app can't share images yet — update it from the store", "error");
    } catch (e) {
      // The traveler dismissed the sheet (web: AbortError; iOS plugin: "Share canceled").
      if (e?.name === "AbortError" || /cancel/i.test(String(e?.message || ""))) { logEvent("passport_share_cancel", shareMeta(preview), "Passport"); return; }
      showToast(`Couldn't share${e?.message ? ` — ${e.message}` : ""}`, "error");
    }
  }, [preview, closePreview]);
  const currentIsBlank = page > 0 && page - 1 >= stampCount;

  return (
    <div
      className="flex flex-col items-center outline-none"
      tabIndex={0}
      role="group"
      aria-label="Virtual Passport book"
      onKeyDown={onKey}
    >
      {/* Book stage */}
      {/* data-swipe-own (founder, 2026-10-26): a swipe inside the book's edges is the book's — the cover
          opens, pages turn — open or closed; outside the book, Home's tabs change. */}
      <div onTouchStart={onTouchStart} onTouchEnd={onTouchEnd} data-swipe-own="" style={{ perspective: 2000, width: coverW, height: coverH, position: "relative" }}>
        {/* contact shadow */}
        <div aria-hidden style={{ position: "absolute", left: "8%", right: "8%", bottom: -10, height: 24, background: "radial-gradient(ellipse at center, rgba(0,0,0,.34), rgba(0,0,0,0) 70%)", filter: "blur(3px)", zIndex: 0 }} />

        {/* × on the open book (founder, 2026-09-28): the Close button below can
            sit behind the floating tab bar on some phones. Outside the page
            element, so it never appears in a shared image. */}
        {open && (
          <button type="button" onClick={closeBook} aria-label="Close passport"
            className="absolute flex items-center justify-center rounded-full"
            style={{ top: 10, right: 10, zIndex: 5, width: 36, height: 36, background: "#fff", border: `1px solid ${PAPER_EDGE}`, boxShadow: "0 2px 8px rgba(0,0,0,.14)" }}>
            <X size={18} color={INK} strokeWidth={2.4} />
          </button>
        )}
        {/* Interior pages (revealed beneath the opening cover) */}
        {open && (
          <div style={{ position: "absolute", inset: 0, transformStyle: "preserve-3d" }}>
            <AnimatePresence custom={dir} initial={false}>
              <motion.div
                key={page}
                ref={activePageRef}
                data-pp-active-page=""
                custom={dir}
                variants={pageVariants}
                initial="enter"
                animate="center"
                exit="exit"
                transition={{ duration: pageDur, ease: [0.22, 0.61, 0.36, 1] }}
                style={{ position: "absolute", inset: 0, transformOrigin: "center" }}
              >
                <ZoomStage zoomRef={zoomRef} resetKey={page}>{renderPage(page)}</ZoomStage>
              </motion.div>
            </AnimatePresence>
          </div>
        )}

        {/* The hidden hero page: one stamp at Updated-B scale, captured when a
            single stamp is shared. Offscreen but in the DOM (html2canvas needs
            a laid-out node). Width matches the real page so composeShare's
            typography lands identically. */}
        {heroStamp && (
          <div ref={heroRef} aria-hidden style={{ position: "absolute", left: -10000, top: 0, width: pageW, height: pageW * 1.6, background: PAPER, border: `1px solid ${PAPER_EDGE}`, borderRadius: 16, padding: 18, display: "flex", alignItems: "center", justifyContent: "center", overflow: "hidden" }}>
            <StampToken stamp={heroStamp} idx={0} onOpen={() => {}} pageW={heroStamp.kind === "airport" ? pageW : pageW * (HERO_FRAC / ART_FRAC)} frameW={pageW} />
          </div>
        )}

        {open && page >= 1 && page - 1 < bookPages.length && !(bookPages[page - 1].stamps.length === 1 && isPhotoFirst(bookPages[page - 1].stamps[0])) && (
          <div ref={sharePageRef} data-pp-share-page="" aria-hidden style={{ position: "absolute", left: -10000, top: 0, width: pageW }}>
            {/* the picture that leaves the phone holds only the tiers the owner allowed */}
            <StampPage pg={{ ...bookPages[page - 1], stamps: bookPages[page - 1].stamps.filter(shareOk) }} onOpenStamp={() => {}} coverH={coverH} pageNo={page + 1} watermark={page % 2 === 0 ? "🌍" : "✈️"} pageW={pageW} share />
          </div>
        )}

        {/* Front cover — hinged at the left spine */}
        <AnimatePresence initial={false}>
          {!open && (
            <motion.button
              key="cover"
              onClick={openBook}
              aria-label={`Open ${bookName}`}
              initial={firstRender.current ? { rotateY: 0 } : { rotateY: -158, opacity: 0 }}
              animate={{ rotateY: 0, opacity: 1 }}
              exit={{ rotateY: reduce ? 0 : -158, opacity: reduce ? 0 : 1 }}
              transition={{ duration: dur, ease: [0.33, 0, 0.15, 1] }}
              style={{
                position: "absolute", inset: 0, zIndex: 2,
                transformOrigin: "left center", transformStyle: "preserve-3d",
                backfaceVisibility: "hidden", borderRadius: 16, overflow: "hidden",
                background: NAVY_DEEP, padding: 0, border: "none",
                boxShadow: "0 20px 44px -16px rgba(0,0,0,.55)",
              }}
            >
              <img src={coverUrl} alt={`Globeskimmers · ${bookName}`} style={{ width: "100%", height: "100%", objectFit: "cover", display: "block", pointerEvents: "none" }} />
              {owner && coverUrl === PASSPORT_COVER_URL ? <CoverName url={coverUrl} owner={owner} /> : null}
            </motion.button>
          )}
        </AnimatePresence>
      </div>

      {/* Live region for page changes */}
      <div aria-live="polite" className="sr-only" style={{ position: "absolute", width: 1, height: 1, overflow: "hidden", clip: "rect(0 0 0 0)" }}>
        {open ? pageLabel : "Passport closed"}
      </div>

      {/* The Blotter — reactions + guestbook live UNDER the page, never inside */}
      {open && page >= 1 && renderUnderPage && bookPages[page - 1] ? (
        <div style={{ width: pageW, maxWidth: "100%", margin: "10px auto 0" }}>
          {renderUnderPage(bookPages[page - 1].stamps)}
        </div>
      ) : null}

      {/* Controls (outside the book) */}
      {!open ? (
        !hintSeen && (
          <button onClick={openBook} className="mt-5" style={{ fontFamily: MONO, fontSize: fs(11), letterSpacing: ".08em", color: INK3, textTransform: "uppercase" }}>
            Tap to open ✦
          </button>
        )
      ) : (
        <div className="mt-5 flex flex-wrap items-center justify-center gap-2">
          <button
            onClick={() => go(-1)} disabled={page === 0}
            aria-label="Previous page"
            className="w-10 h-10 rounded-full flex items-center justify-center disabled:opacity-30"
            style={{ background: "#fff", border: `1px solid ${PAPER_EDGE}` }}
          >
            <ChevronLeft size={18} color={INK} strokeWidth={2.2} />
          </button>
          <span className="uppercase" style={{ fontFamily: MONO, fontSize: fs(10.5), letterSpacing: ".08em", color: INK3, minWidth: 64, textAlign: "center" }}>
            {`${page + 1} / ${total}`}
          </span>
          <button
            onClick={() => go(1)} disabled={page === total - 1}
            aria-label="Next page"
            className="w-10 h-10 rounded-full flex items-center justify-center disabled:opacity-30"
            style={{ background: "#fff", border: `1px solid ${PAPER_EDGE}` }}
          >
            <ChevronRight size={18} color={INK} strokeWidth={2.2} />
          </button>
          {!currentIsBlank && (
            <button
              onClick={renderCurrentPage} disabled={sharing}
              aria-label="Share this page"
              className="h-10 px-3 rounded-full flex items-center gap-1.5 disabled:opacity-50"
              style={{ background: "#fff", border: `1px solid ${PAPER_EDGE}`, color: INK, fontFamily: MONO, fontSize: fs(11), letterSpacing: ".04em" }}
            >
              <Share2 size={14} color={STAMP} strokeWidth={2.2} /> {sharing ? "Rendering…" : "Share"}
            </button>
          )}
          <button
            onClick={closeBook}
            aria-label="Close passport"
            className="h-10 px-3 rounded-full flex items-center gap-1.5"
            style={{ background: NAVY, color: "#fff", fontFamily: MONO, fontSize: fs(11), letterSpacing: ".04em" }}
          >
            <X size={14} color={GOLD} strokeWidth={2.4} /> Close
          </button>
          {!currentIsBlank && (
            <p className="w-full text-center" style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".04em", color: INK3, lineHeight: 1.5, marginTop: 2 }}>
              Shared pages print big: a story fills the whole screen, a post fills the frame.
            </p>
          )}
        </div>
      )}

      {/* Share preview — status on screen from the first tap: rendering → the
          branded image (then the sheet on a fresh tap) → or the exact error. */}
      {preview && (
        <div onClick={closePreview} className="fixed inset-0 z-[9999] flex flex-col items-center justify-center p-4" role="dialog" aria-modal="true" aria-label="Share this page"
          style={{ background: "rgba(12,10,8,0.88)", backdropFilter: "blur(4px)" }}>
          {preview.status === "ready" ? (
            <img src={(carouselFor(preview) && preview.mix === "photos" && preview.slidesPreset === preview.preset && preview.slides?.[0]?.url) || preview.url}
              alt={carouselFor(preview) && preview.mix === "photos" && preview.slides?.length ? "Your first memory photo, ready to share" : "Your passport page, ready to share"}
              onClick={(e) => e.stopPropagation()}
              style={{ maxWidth: "92vw", maxHeight: "62vh", objectFit: "contain", borderRadius: 12, boxShadow: "0 24px 60px -20px rgba(0,0,0,.6)" }} />
          ) : preview.status === "choose" ? (
            <div onClick={(e) => e.stopPropagation()} className="w-full max-w-[380px] rounded-[16px] px-5 py-5" style={{ background: PAPER, color: INK }}>
              <div style={{ fontFamily: SERIF, fontSize: fs(21), lineHeight: 1.2 }}>A shared picture can travel anywhere.</div>
              <div className="mt-1.5" style={{ fontFamily: MONO, fontSize: fs(10.5), color: INK3, lineHeight: 1.5 }}>
                This page holds {[preview.counts.public ? `${preview.counts.public} 🌍` : null, preview.counts.followers ? `${preview.counts.followers} ✓` : null, preview.counts.inner ? `${preview.counts.inner} 🤝` : null, preview.counts.me ? `${preview.counts.me} 🔒` : null].filter(Boolean).join(" · ")} stamps. What may the picture include?
              </div>
              <div className="flex flex-col gap-2 mt-3">
                <button type="button" onClick={() => proceedShare("public")} className="rounded-xl py-2.5 px-3 font-semibold text-left" style={{ background: "#fff", border: "1.5px solid #0E7C73", color: "#0E7C73", fontSize: fs(13.5) }}>
                  🌍 Public stamps only{preview.counts.public ? ` (${preview.counts.public})` : ""} — the page re-packs without the rest
                </button>
                {preview.counts.followers > 0 && (
                  <button type="button" onClick={() => proceedShare("followers")} className="rounded-xl py-2.5 px-3 font-semibold text-left" style={{ background: "#fff", border: `1px solid ${PAPER_EDGE}`, color: INK, fontSize: fs(13.5) }}>
                    👥 Include follower stamps too (+{preview.counts.followers})
                  </button>
                )}
                {preview.counts.inner > 0 && (
                  <button type="button" onClick={() => proceedShare("inner")} className="rounded-xl py-2.5 px-3 font-semibold text-left" style={{ background: "#fff", border: `1px solid ${PAPER_EDGE}`, color: INK, fontSize: fs(13.5) }}>
                    🤝 Include friends-only stamps too (+{preview.counts.inner + preview.counts.followers})
                  </button>
                )}
              </div>
              {preview.counts.me > 0 && (
                <div className="mt-3 rounded-xl px-3 py-2.5" style={{ background: "#F5E9E4", border: "1px solid #D8B4A6", color: "#6E3326", fontSize: fs(11.5), lineHeight: 1.5 }}>
                  🔒 {preview.counts.me} Only-me stamp{preview.counts.me === 1 ? "" : "s"} never ride{preview.counts.me === 1 ? "s" : ""} along in a page picture. To share one, first change who can see it.
                </div>
              )}
              <button type="button" onClick={closePreview} className="w-full rounded-xl py-2 mt-3" style={{ color: INK3, fontSize: fs(12.5) }}>Cancel</button>
            </div>
          ) : (
            <div onClick={(e) => e.stopPropagation()} className="w-full max-w-[380px] rounded-[16px] px-5 py-6 text-center" style={{ background: PAPER, color: INK }}>
              <div style={{ fontFamily: SERIF, fontSize: fs(22), lineHeight: 1.15 }}>{preview.status === "rendering" ? "Preparing your page…" : "Couldn't prepare this page"}</div>
              <div className="mt-2" style={{ fontFamily: MONO, fontSize: fs(11.5), color: INK3, lineHeight: 1.5, wordBreak: "break-word" }}>
                {preview.status === "rendering" ? "A few seconds — the stamps and photos are being drawn into one image." : preview.message}
              </div>
            </div>
          )}
          <div className="w-full max-w-[380px] mt-4 flex flex-col gap-2" onClick={(e) => e.stopPropagation()}>
            {preview.status === "ready" && (
              <div className="flex gap-1.5 overflow-x-auto pb-0.5" role="radiogroup" aria-label="Where to share" style={{ scrollbarWidth: "none" }}>
                {SHARE_TARGETS.map((t) => (
                  <button key={t.id} type="button" role="radio" aria-checked={preview.target === t.id} onClick={() => chooseTarget(t.id, preview.use)}
                    className="flex-none rounded-full px-3 py-1.5 font-semibold"
                    style={{ background: preview.target === t.id ? "#FBF6EC" : "rgba(255,255,255,0.1)", color: preview.target === t.id ? NAVY : "#fff", border: "1px solid rgba(255,255,255,0.25)", fontSize: fs(12.5) }}>
                    {t.label}
                  </button>
                ))}
              </div>
            )}
            {preview.status === "ready" && (
              <div className="flex gap-2" role="radiogroup" aria-label="Share as">
                {Object.keys(targetById(preview.target).uses).map((u) => (
                  <button key={u} type="button" role="radio" aria-checked={preview.use === u} onClick={() => chooseTarget(preview.target, u)}
                    className="flex-1 rounded-lg py-2 font-semibold"
                    style={{ background: preview.use === u ? "#FBF6EC" : "rgba(255,255,255,0.1)", color: preview.use === u ? NAVY : "#fff", border: "1px solid rgba(255,255,255,0.25)", fontFamily: MONO, fontSize: fs(11.5), letterSpacing: ".04em" }}>
                    {shareUseLabel(preview.target, u)}
                  </button>
                ))}
              </div>
            )}
            {preview.status === "ready" && (preview.pageStamps || []).length > 1 && (
              <div className="flex gap-1.5 overflow-x-auto" role="radiogroup" aria-label="What to render" style={{ scrollbarWidth: "none" }}>
                <button type="button" role="radio" aria-checked={preview.subject === "page"} onClick={() => chooseSubject(null)}
                  className="flex-none rounded-lg px-3 py-2 font-semibold"
                  style={{ background: preview.subject === "page" ? "#FBF6EC" : "rgba(255,255,255,0.1)", color: preview.subject === "page" ? NAVY : "#fff", border: "1px solid rgba(255,255,255,0.25)", fontSize: fs(12) }}>
                  Whole page
                </button>
                {(preview.pageStamps || []).map((st) => (
                  <button key={st.id} type="button" role="radio" aria-checked={preview.subject === st.id} onClick={() => chooseSubject(st)}
                    className="flex-none rounded-lg px-3 py-2 font-semibold max-w-[46%] truncate"
                    style={{ background: preview.subject === st.id ? "#FBF6EC" : "rgba(255,255,255,0.1)", color: preview.subject === st.id ? NAVY : "#fff", border: "1px solid rgba(255,255,255,0.25)", fontSize: fs(12) }}>
                    {st.name} · big
                  </button>
                ))}
              </div>
            )}
            {preview.status === "ready" && carouselFor(preview) && (
              <div className="rounded-xl p-3" style={{ background: "rgba(255,255,255,0.08)", border: "1px solid rgba(255,255,255,0.2)" }}>
                <div className="flex gap-1.5" role="radiogroup" aria-label="What to post">
                  {[["page", "Stamp page"], ["photos", "My photos"], ["both", "Both"]].map(([id, label]) => (
                    <button key={id} type="button" role="radio" aria-checked={preview.mix === id} onClick={() => chooseMix(id)}
                      className="flex-1 rounded-lg py-2 font-semibold"
                      style={{ background: preview.mix === id ? STAMP : "rgba(255,255,255,0.08)", color: "#fff", border: `1px solid ${preview.mix === id ? STAMP : "rgba(255,255,255,0.25)"}`, fontSize: fs(12.5) }}>
                      {label}
                    </button>
                  ))}
                </div>
                <p style={{ color: "rgba(255,252,247,0.78)", fontSize: fs(12), marginTop: 8, lineHeight: 1.4 }}>
                  {preview.mix === "page" ? "The stamp page, with your photos as the thumbnails on it."
                    : preview.mix === "photos" ? "Each memory photo full size, with I was here!, the place and the date."
                    : "A carousel: the stamp page first, then each photo full size."}
                </p>
                {preview.mix !== "page" && (
                  <div className="flex gap-1.5 mt-2.5 overflow-x-auto" style={{ scrollbarWidth: "none" }}>
                    {preview.mix === "both" && (
                      <img src={preview.url} alt="Slide 1: the stamp page" style={{ width: 44, height: 55, objectFit: "cover", borderRadius: 6, border: "1.5px solid #FBF6EC", flex: "none" }} />
                    )}
                    {preview.slidesBusy
                      ? <span style={{ fontFamily: MONO, fontSize: fs(11), color: "rgba(255,252,247,0.75)", alignSelf: "center", paddingLeft: 4 }}>Preparing your photos…</span>
                      : (preview.slides || []).map((x, i) => (
                          <img key={i} src={x.url} alt={`Memory photo ${i + 1}`} style={{ width: 44, height: 55, objectFit: "cover", borderRadius: 6, border: "1px solid rgba(255,255,255,0.3)", flex: "none" }} />
                        ))}
                  </div>
                )}
                {preview.mix !== "page" && preview.slideFailed > 0 && (
                  <p style={{ color: "#F3B2A5", fontSize: fs(12), marginTop: 6 }}>{preview.slideFailed} photo{preview.slideFailed === 1 ? "" : "s"} couldn&apos;t be added.</p>
                )}
              </div>
            )}
            {preview.status === "ready" && (() => {
              const mix = carouselFor(preview) ? (preview.mix || "page") : "page";
              const busy = mix !== "page" && preview.slidesBusy;
              const slides = mix !== "page" && preview.slidesPreset === preview.preset ? (preview.slides || []).length : 0;
              const n = (mix === "photos" && slides ? 0 : 1) + slides;
              const dest = `${targetById(preview.target).label} ${shareUseLabel(preview.target, preview.use)}`;
              return (
                <button onClick={shareRendered} disabled={busy} className="w-full rounded-xl py-3 font-bold flex items-center justify-center gap-2 disabled:opacity-60"
                  style={{ background: STAMP, color: "#fff", fontSize: fs(15), border: "none" }}>
                  <Share2 size={16} color="#fff" strokeWidth={2.2} />
                  {busy ? "Preparing your photos…" : n > 1 ? `Share to ${dest} · ${n} images` : `Share to ${dest}`}
                </button>
              );
            })()}
            <button onClick={closePreview} className="w-full rounded-xl py-2.5 font-semibold"
              style={{ background: "rgba(255,255,255,0.12)", color: "#fff", fontSize: fs(13.5), border: "1px solid rgba(255,255,255,0.25)" }}>
              Close
            </button>
            <p className="text-center" style={{ fontFamily: MONO, fontSize: fs(10.5), color: "rgba(255,252,247,0.6)", letterSpacing: ".04em" }}>
              Sized for {targetById(preview.target).label}. Your phone&apos;s share sheet opens next — pick {targetById(preview.target).label} there.
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
