// Mailbox: your mail in folder tabs (founder, 2026-10-25, decision sheet; it replaced one long page
// and the separate postcard box). The masthead (Postcard, Telegram), then three tabs in the Home
// tabs' airmail blue:
//   Postcards  new cards to me first (the feed), then every one I've read (the box), as compact
//              rows that open into the full card;
//   Telegrams  the same, sealed ones first — each still waits to be tapped open;
//   Sent       everything I sent (SentList).
// News (follow requests, what happened on my passport, my circle's new stamps) moved to Friends'
// news on the Profile (navigation redesign, 2026-10-31, step 6); /Mailbox?tab=news opens it there.
// The tab comes from ?tab=, else the one used last; a tapped notification (?tg= / ?pc=) opens its
// tab and brings that message into view, opened. /Postcards and /Sent now land here.
//
// It shows nothing untrue: nothing social until the age tier is known; the hold note for a
// 13-17 account; a skeleton while mail loads, 'Try again' when it fails (never an empty tab);
// rows from people you blocked never show. Every person here (a sender, a stamp, an activity
// line, a request) has a door to TravelerSheet: Report, Unfollow, Block. A 'confirm' account
// (a birthday still to complete) gets the note that lets it finish.
import React, { useEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { ChevronDown, ChevronRight, LayoutGrid, Lock, Mail, Mailbox as MailboxIcon, Sparkles, Users, Zap } from "lucide-react";
import { createPageUrl } from "@/utils";
import { useAuth } from "@/lib/AuthContext";
import useCircle from "@/lib/useCircle";
import { socialFeed, getHandle, getSocialProfile, setHandle, setAgeGate, splitDob, keepPostcard, deletePostcard, postcardBox, blotterReadMail } from "@/lib/passport";
import { BlotterStrip } from "@/components/passport/Blotter";
import { showToast } from "@/components/Toast";
import { AirmailChevron } from "@/components/redesign/ornaments";
import { HOME_TAB } from "@/components/redesign/Zone";
import { NEUTRAL, fs } from "@/components/redesign/constants";
import Envelope, { whenLabel } from "@/components/social/Envelope";
import TravelerSheet from "@/components/social/TravelerSheet";
import ConfirmBirthdayNote from "@/components/social/ConfirmBirthdayNote";
import { workerMessage } from "@/components/social/FollowByHandle";
import { claimLink, linkCodeOf } from "@/lib/messageLinks";
import PostcardCard from "@/components/social/PostcardCard";
import PostcardCompose from "@/components/passport/PostcardCompose";
import TelegramCard from "@/components/telegram/TelegramCard";
import TelegramCompose from "@/components/telegram/TelegramCompose";
import ReplyWays from "@/components/telegram/ReplyWays";
import { deleteTelegram } from "@/lib/telegram";
import TeenHoldNote from "@/components/social/TeenHoldNote";
import FriendsNewsBody from "@/components/social/FriendsNewsBody";
import { useUnread } from "@/lib/unreadStore";
import SentList from "@/components/mail/SentList";
import { sealLabel } from "@/components/mail/SealUntil";
import { TINK, TYPE } from "@/components/telegram/TelegramPaper";

const SERIF = "'Instrument Serif', Georgia, serif";
const MONO = "'JetBrains Mono', ui-monospace, Menlo, monospace";
const COLUMN = "max-w-md md:max-w-2xl mx-auto px-4";
const BLUE = NEUTRAL.airmailBlue;
const GAP = 20;

const lc = (v) => String(v ?? "").trim().replace(/^@+/, "").toLowerCase();
const clip = (t, n) => { const v = String(t || "").replace(/\s+/g, " ").trim(); return v.length > n ? `${v.slice(0, n - 1)}…` : v; };

/** @type {import('react').CSSProperties} */
const KICKER = { margin: 0, fontFamily: MONO, fontSize: fs(10), fontWeight: 500, letterSpacing: ".16em", lineHeight: 1.2, textTransform: "uppercase", color: BLUE };

// The masthead on the page, then the full-bleed chevron (Mailbox L28-41): the seal, then the ways
// to write. "+ Add friends" lives in YOUR CIRCLE on the Profile (2026-10-31).
function Masthead({ onPostcard = undefined, onTelegram = undefined, addressable = false }) {
  const write = { flex: "1 1 auto", display: "flex", alignItems: "center", justifyContent: "center", gap: 7, minHeight: 44, padding: "0 14px", borderRadius: 999, font: "inherit", fontSize: fs(13.5), fontWeight: 600, cursor: "pointer", whiteSpace: "nowrap" };
  return (
    <>
      <div aria-hidden="true" style={{ height: 8 }} />
      <header className={COLUMN} style={{ paddingTop: 10, paddingBottom: 12 }}>
        <div style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".2em", lineHeight: 1.2, textTransform: "uppercase", color: NEUTRAL.stamp }}>Globeskimmers · Mailbox</div>
        <h1 style={{ margin: "2px 0 0", fontFamily: SERIF, fontSize: fs(30), fontWeight: 400, lineHeight: 1.04, color: NEUTRAL.ink }}>
          Mail from your <em style={{ fontStyle: "italic", color: BLUE }}>friends</em>
        </h1>
        {/* The seal (founder, 2026-10-15): a mailbox is private — one line says so. */}
        <p style={{ display: "flex", alignItems: "center", gap: 6, margin: "6px 0 0", fontSize: fs(12.5), fontWeight: 500, lineHeight: 1.4, color: BLUE }}>
          <Lock size={13} strokeWidth={2} aria-hidden="true" focusable="false" style={{ flex: "none" }} />
          <span>Sealed — <b style={{ fontWeight: 750 }}>only you</b> can see your mailbox.</span>
        </p>
        {onPostcard ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: 8, marginTop: 12 }}>
            <button type="button" onClick={onPostcard}
              style={{ ...write, border: addressable ? 0 : `1px solid ${BLUE}`, background: addressable ? NEUTRAL.stamp : "transparent", color: addressable ? NEUTRAL.white : BLUE }}>
              <Mail size={16} strokeWidth={2} aria-hidden="true" focusable="false" /> Postcard
            </button>
            {/* Telegrams (2026-10-19): four words by wire, no photo. */}
            {onTelegram ? (
              <button type="button" onClick={onTelegram} style={{ ...write, border: "1px solid #2A2219", background: "#F2E4BC", color: "#2A2219" }}>
                <Zap size={16} strokeWidth={2} aria-hidden="true" focusable="false" /> Telegram
              </button>
            ) : null}
          </div>
        ) : null}
      </header>
      <AirmailChevron height={5} />
    </>
  );
}

// The three folder tabs, in the Home tabs' airmail blue on one baseline. Postcards and Telegrams
// carry how many are new.
const MAIL_TABS = ["postcards", "telegrams", "news", "sent"];
const TAB_KEY = "gs_mailbox_tab_v1";
function MailTabs({ tab, onTab, counts }) {
  const tabs = [
    { id: "postcards", label: "Postcards", n: counts.postcards },
    { id: "telegrams", label: "Telegrams", n: counts.telegrams },
    // News (2026-11-21, a friend's ask: one place for every notification): follow requests, what
    // happened on your pages, your circle's new stamps — the same lines as Friends' news.
    { id: "news", label: "News", dot: counts.news > 0 },
    { id: "sent", label: "Sent" },
  ];
  return (
    <div role="tablist" aria-label="Your mail" style={{ display: "flex", gap: 4, marginTop: 16, borderBottom: `2px solid ${BLUE}` }}>
      {tabs.map((t) => {
        const on = tab === t.id;
        return (
          <button key={t.id} type="button" role="tab" id={`mail-tab-${t.id}`} aria-selected={on} aria-controls={`mail-panel-${t.id}`} onClick={() => onTab(t.id)}
            style={{
              flex: "1 1 auto", minWidth: 0, minHeight: 42, display: "flex", alignItems: "center", justifyContent: "center", gap: 5, padding: "0 8px",
              borderRadius: "11px 11px 0 0", font: "inherit", fontSize: fs(13), fontWeight: on ? 700 : 600, cursor: "pointer", whiteSpace: "nowrap",
              ...(on ? HOME_TAB : { background: NEUTRAL.airmailHair, color: BLUE, border: "1px solid transparent", borderBottom: 0 }),
            }}>
            <span style={{ overflow: "hidden", textOverflow: "ellipsis" }}>{t.label}</span>
            {t.n ? <span aria-label={`${t.n} new`} style={{ flex: "none", minWidth: 18, height: 18, padding: "0 5px", boxSizing: "border-box", borderRadius: 999, background: NEUTRAL.stamp, color: NEUTRAL.white, fontSize: fs(10.5), fontWeight: 700, lineHeight: "18px", textAlign: "center" }}>{t.n}</span> : null}
            {t.dot ? <span aria-label="something new" style={{ flex: "none", width: 7, height: 7, borderRadius: 999, background: NEUTRAL.stamp }} /> : null}
          </button>
        );
      })}
    </div>
  );
}

// A message sealed until a day (founder, 2026-11-03): the envelope, who it's from and the day it
// opens — the words and the photo wait. Nothing on it opens early.
function SealedRow({ r }) {
  const tg = r.type === "telegram";
  const from = r.by?.name || (r.by?.handle ? `@${r.by.handle}` : "Someone");
  const day = sealLabel(r.opens_on) || whenLabel(r.sealed_until);
  return (
    <div role="group" aria-label={`Sealed ${tg ? "telegram" : "postcard"} from ${from}, opens ${day}`}
      style={{ display: "flex", alignItems: "center", gap: 12, minHeight: 72, boxSizing: "border-box", padding: "10px 12px", background: NEUTRAL.white, border: `1px dashed ${NEUTRAL.airmailBlue}`, borderRadius: 14 }}>
      <span aria-hidden="true" style={{ flex: "none", width: 56, height: 40, display: "grid", placeItems: "center", borderRadius: 4, background: tg ? "linear-gradient(180deg, #F6ECCF, #EFE1BC)" : NEUTRAL.ivory2, border: `1px solid ${NEUTRAL.airmailLine}` }}>
        <Lock size={18} strokeWidth={2} color={NEUTRAL.stamp} aria-hidden="true" focusable="false" />
      </span>
      <span style={{ flex: 1, minWidth: 0 }}>
        <span style={{ display: "block", fontSize: fs(14), lineHeight: 1.3, color: NEUTRAL.ink }}><b style={{ fontWeight: 650 }}>{from}</b> sealed a {tg ? "telegram" : "postcard"} for you</span>
        <span style={{ display: "block", marginTop: 2, fontFamily: MONO, fontSize: fs(10), letterSpacing: ".08em", textTransform: "uppercase", color: NEUTRAL.stamp }}>Opens {day}</span>
      </span>
    </div>
  );
}

// A message I've read, folded to one line (its front, who sent it, the start of it, when); a tap
// opens the full card, and "Fold it away" closes it again.
function ReadRow({ r, open, onToggle, children }) {
  const tg = r.type === "telegram";
  const from = r.by?.name || (r.by?.handle ? `@${r.by.handle}` : "Someone");
  const others = (tg ? r.group : r.also_to) || [];
  const when = whenLabel(r.created_at);
  const what = tg ? r.body : r.message || r.place;
  return (
    <div data-tg={tg ? r.id : undefined} data-pc={!tg ? r.id : undefined} style={{ borderRadius: 14 }}>
      {open ? (
        <div>
          <button type="button" onClick={onToggle} aria-expanded="true"
            style={{ display: "flex", alignItems: "center", gap: 4, minHeight: 36, margin: "0 0 4px", padding: "0 4px", border: 0, background: "transparent", font: "inherit", fontSize: fs(12.5), fontWeight: 600, color: BLUE, cursor: "pointer" }}>
            <ChevronDown size={16} strokeWidth={2} aria-hidden="true" focusable="false" style={{ transform: "rotate(180deg)" }} /> Fold it away
          </button>
          {children}
        </div>
      ) : (
        <button type="button" onClick={onToggle} aria-expanded="false" aria-label={`${tg ? "Telegram" : "Postcard"} from ${from}${what ? `: ${what}` : ""}, ${when}`}
          style={{ display: "flex", alignItems: "center", gap: 12, width: "100%", minHeight: 60, boxSizing: "border-box", padding: "8px 12px 8px 10px", background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}`, borderRadius: 14, textAlign: "left", font: "inherit", cursor: "pointer" }}>
          {tg ? (
            <span aria-hidden="true" style={{ flex: "none", width: 52, height: 38, padding: "4px 5px", boxSizing: "border-box", background: "linear-gradient(180deg, #F6ECCF, #EFE1BC)", boxShadow: "inset 0 0 0 1px rgba(120,85,25,.18)", overflow: "hidden", fontFamily: TYPE, fontSize: 8, lineHeight: 1.2, color: TINK, textTransform: "uppercase" }}>{r.body}</span>
          ) : (
            <span aria-hidden="true" style={{ flex: "none", width: 56, height: 38, borderRadius: 3, overflow: "hidden", background: NEUTRAL.airmailHair, border: `2px solid ${NEUTRAL.white}`, boxShadow: "0 2px 5px -2px rgba(22,17,13,.45)" }}>
              {r.photo ? <img src={r.photo} alt="" loading="lazy" decoding="async" onError={(e) => { e.currentTarget.style.visibility = "hidden"; }} style={{ display: "block", width: "100%", height: "100%", objectFit: "cover" }} /> : null}
            </span>
          )}
          <span style={{ flex: 1, minWidth: 0 }}>
            <span style={{ display: "block", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis", fontSize: fs(14), lineHeight: 1.3, color: NEUTRAL.ink }}>
              <b style={{ fontWeight: 650 }}>{from}</b>{what ? <span style={{ color: NEUTRAL.ink2 }}> · {tg ? String(what).toUpperCase() : what}</span> : null}
            </span>
            <span style={{ display: "block", marginTop: 2, fontFamily: MONO, fontSize: fs(10), letterSpacing: ".04em", color: NEUTRAL.ink3 }}>
              {when}{others.length ? ` · group, ${others.length + 1} people` : ""}{r.kept ? " · kept" : ""}{r.sealed_until ? ` · sealed until ${sealLabel(r.opens_on) || whenLabel(r.sealed_until)}` : tg && !r.received_at ? " · sealed" : ""}
            </span>
          </span>
          <ChevronRight size={18} strokeWidth={2} color={BLUE} aria-hidden="true" focusable="false" style={{ flexShrink: 0 }} />
        </button>
      )}
    </div>
  );
}

// Claim your @username, right here (it used to live two taps away). Today's flow: the age
// gate first when the worker asks (the OS age range, else the birthday), suggestions when the
// name is taken.
function ClaimCard({ onClaimed, style = undefined }) {
  const { refreshSocialTier } = useAuth();
  const [draft, setDraft] = useState("");
  const [sugs, setSugs] = useState([]);
  const [needYear, setNeedYear] = useState(false);
  const [year, setYear] = useState("");
  const [busy, setBusy] = useState(false);

  const claim = async () => {
    const want = draft.trim().toLowerCase();
    if (!want || busy) return;
    setBusy(true);
    if (needYear) {
      const dob = splitDob(year);
      if (!dob) { setBusy(false); showToast("Enter your full birthday", "error"); return; }
      const { error: yErr } = await setAgeGate(dob.year, dob.md);
      if (yErr && yErr !== "age_required") { setBusy(false); showToast(yErr, "error"); return; }
      setNeedYear(false);
      refreshSocialTier(); // a teen sees the hold, an under-13 the freeze, right away
    }
    const { handle: h, suggestions, error } = await setHandle(want);
    setBusy(false);
    if (error === "age_required") {
      setNeedYear(true); showToast("One thing first — your birthday", "success"); return;
    }
    setSugs(error ? (suggestions || []) : []);
    if (error) { showToast(workerMessage(error, "That username didn’t work. Try another."), "error"); return; }
    setDraft("");
    showToast(`You’re @${h} — friends can find you now`, "success");
    onClaimed(h);
  };

  const field = { flex: 1, minWidth: 0, display: "flex", alignItems: "center", gap: 4, minHeight: 44, padding: "0 12px", borderRadius: 12, background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}` };
  const ready = draft.length >= 3 && (!needYear || !!splitDob(year));
  return (
    <section aria-label="Claim your @username" style={{ padding: 16, background: NEUTRAL.cream, border: `1px solid ${NEUTRAL.creamRule}`, borderRadius: 16, ...style }}>
      <h2 style={{ margin: 0, fontSize: fs(14), fontWeight: 700, lineHeight: 1.3, color: NEUTRAL.ink }}>Claim your @username</h2>
      <p style={{ margin: "2px 0 0", fontSize: fs(13), lineHeight: 1.4, color: NEUTRAL.ink2 }}>It’s how friends find you, follow you, and send you postcards.</p>
      <div style={{ display: "flex", gap: 8, marginTop: 10 }}>
        <label style={field}>
          <span aria-hidden="true" style={{ fontWeight: 700, color: NEUTRAL.ink3 }}>@</span>
          <span className="sr-only">Choose your username</span>
          <input value={draft} onChange={(e) => setDraft(e.target.value.toLowerCase().replace(/[^a-z0-9_]/g, "").slice(0, 20))}
            placeholder="yourname" autoCapitalize="none" autoCorrect="off" spellCheck={false}
            onKeyDown={(e) => { if (e.key === "Enter") claim(); }}
            style={{ flex: 1, minWidth: 0, height: 42, border: 0, background: "transparent", outline: "none", font: "inherit", fontSize: fs(14), color: NEUTRAL.ink }} />
        </label>
        <button type="button" onClick={claim} aria-disabled={!ready || busy || undefined} aria-busy={busy || undefined}
          style={{ flex: "none", minHeight: 44, padding: "0 16px", borderRadius: 12, border: 0, background: BLUE, font: "inherit", fontSize: fs(13.5), fontWeight: 600, color: NEUTRAL.white, opacity: ready && !busy ? 1 : 0.55, cursor: ready && !busy ? "pointer" : "default" }}>
          {busy ? "One moment…" : "Claim"}
        </button>
      </div>
      {needYear ? (
        <div style={{ marginTop: 10 }}>
          <label htmlFor="gs-mb-birth-year" style={{ display: "block", fontSize: fs(12.5), fontWeight: 600, color: NEUTRAL.ink }}>One thing first — your birthday</label>
          <p style={{ margin: "1px 0 0", fontSize: fs(11.5), color: NEUTRAL.ink3 }}>Asked once, never shown.</p>
          <input id="gs-mb-birth-year" type="date" value={year} onChange={(e) => setYear(e.target.value)} autoComplete="bday"
            min="1900-01-01" max={new Date().toISOString().slice(0, 10)}
            style={{ marginTop: 6, width: 190, maxWidth: "100%", height: 44, boxSizing: "border-box", padding: "0 12px", borderRadius: 12, background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}`, fontSize: fs(14), outline: "none" }} />
        </div>
      ) : null}
      {sugs.length ? (
        <div style={{ display: "flex", flexWrap: "wrap", alignItems: "center", gap: 8, marginTop: 10 }}>
          <span style={{ fontSize: fs(11.5), color: NEUTRAL.ink3 }}>Free right now:</span>
          {sugs.map((sug) => (
            <button key={sug} type="button" onClick={() => { setDraft(sug); setSugs([]); }}
              style={{ minHeight: 44, padding: "0 12px", borderRadius: 999, background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}`, font: "inherit", fontSize: fs(12.5), fontWeight: 600, color: NEUTRAL.ink, cursor: "pointer" }}>
              @{sug}
            </button>
          ))}
        </div>
      ) : null}
    </section>
  );
}

// 'Your circle · 18' with up to five faces (your inner circle first, then the newest),
// opening the Circle screen (Mailbox L211-221). Hidden while nobody is on either side.
function MailboxBody() {
  const navigate = useNavigate();
  const location = useLocation();
  const { profile } = useAuth();
  const circle = useCircle();
  const unread = useUnread();                    // the News tab's dot: requests + unread news lines
  const [feed, setFeed] = useState(null);        // { rows, held, error } once read
  const [box, setBox] = useState(null);          // every card and telegram to me: { rows, next, held, error, partial }
  const [older, setOlder] = useState("idle");    // reading an older page of the box: 'idle' | 'busy' | 'failed'
  const [me, setMe] = useState({ loaded: false, handle: null });

  // The tab: ?tab=, else the tab of a tapped notification (?tg= / ?pc=), else the one used last.
  const params = new URLSearchParams(location.search);
  const tabParam = params.get("tab");
  const wantedTg = params.get("tg");
  const wantedPc = params.get("pc");
  // The old News tab (links and notifications from before 2026-10-31) opens Friends' news on the Profile.
  const [tab, setTabState] = useState(() => {
    if (MAIL_TABS.includes(tabParam)) return tabParam;
    if (wantedTg) return "telegrams";
    if (wantedPc) return "postcards";
    try { const v = localStorage.getItem(TAB_KEY); return MAIL_TABS.includes(v) ? v : "postcards"; } catch { return "postcards"; }
  });
  const setTab = (t) => {
    setTabState(t);
    try { localStorage.setItem(TAB_KEY, t); } catch { /* storage off */ }
    if (tabParam || wantedTg || wantedPc) navigate(createPageUrl("Mailbox"), { replace: true });
  };
  // Mail I've read opens on a tap; a tapped notification's message opens by itself.
  const [openIds, setOpenIds] = useState(() => new Set([wantedTg, wantedPc].filter(Boolean)));
  const toggleOpen = (id) => setOpenIds((s) => { const n = new Set(s); n.has(id) ? n.delete(id) : n.add(id); return n; });

  const [compose, setCompose] = useState(false);
  // Reply and Delete on a postcard or telegram addressed to me (2026-10-19). A postcard's Reply
  // asks which way (ReplyWays: a postcard back or a telegram back) once telegrams are open; a
  // telegram's Reply is a telegram back.
  const wires = Array.isArray(feed?.features) && feed.features.includes("telegrams");
  const nameFor = (by) => by?.name || (by?.handle ? `@${by.handle}` : null);
  const [replyTo, setReplyTo] = useState(null);     // the postcard composer, as a reply
  const [wireTo, setWireTo] = useState(null);       // the telegram composer: {} new, { reply_to, … } a reply
  const [replyPick, setReplyPick] = useState(null); // a postcard row: which way to answer it
  // all (2026-10-25): a group telegram's or group postcard's "Reply to all"; the others ride along so
  // the composer can offer either way.
  const othersOf = (row) => (Array.isArray(row?.group) ? row.group : Array.isArray(row?.also_to) ? row.also_to : []).filter(Boolean);
  const replyFor = (row, all = false) => (wires ? setReplyPick({ ...row, all: !!all }) : setReplyTo({ postcard_id: row.id, name: nameFor(row.by), group: othersOf(row), all: !!all }));
  const wireBack = (row, all = false) => setWireTo({ reply_to: row.id, name: row.by?.name || null, handle: row.by?.handle || null, group: othersOf(row), all: !!all });
  const removeCard = async (row) => {
    const tg = row.kind === "telegram";
    const r = tg ? await deleteTelegram(row.id) : await deletePostcard(row.id);
    if (!r.ok) { showToast(workerMessage(r.error, "Couldn’t delete it. Try again."), "error"); return false; }
    const type = tg ? "telegram" : "postcard";
    setFeed((f) => (f && Array.isArray(f.rows) ? { ...f, rows: f.rows.filter((x) => !(x?.type === type && x.id === row.id)) } : f));
    setBox((b) => (b && Array.isArray(b.rows) ? { ...b, rows: b.rows.filter((x) => x.id !== row.id) } : b));
    showToast(tg ? "Telegram deleted" : "Postcard deleted", "success");
    load();
    return true;
  };
  const [traveler, setTraveler] = useState(null); // { person, report, pc } in the TravelerSheet
  // pc: a postcard or telegram sent to me ({ id, by, reply, kind }), so the sheet also offers
  // Delete, and Reply when the place it opened from has no Reply button of its own (a row).
  const openTraveler = (person, report = null, pc = null) => setTraveler({ person: person || {}, report, pc });
  const mine = (row, reply = false, kind = "postcard") => (row && row.to_me === true && row.id ? { id: row.id, by: row.by, reply, kind } : null);
  const bringIntoView = (kind, id) => {
    const el = id ? document.querySelector(`[data-${kind}="${String(id).replace(/[^a-f0-9-]/gi, "")}"]`) : null;
    if (!el) return false;
    el.scrollIntoView({ block: "center", behavior: "smooth" });
    el.animate?.([{ boxShadow: `0 0 0 3px ${BLUE}` }, { boxShadow: "0 0 0 0 rgba(0,0,0,0)" }], { duration: 1800, easing: "ease-out" });
    return true;
  };
  // A tapped notification (/Mailbox?tg=<id>, ?pc=<id>) brings its message into view once mail is in.
  useEffect(() => {
    const id = wantedTg || wantedPc;
    if (!id || !feed?.rows || !box) return undefined;
    const t = setTimeout(() => { bringIntoView(wantedTg ? "tg" : "pc", id); }, 300);
    return () => clearTimeout(t);
  }, [wantedTg, wantedPc, feed, box]);   // eslint-disable-line react-hooks/exhaustive-deps
  const [myName, setMyName] = useState(null);   // for a postcard's address line

  useEffect(() => {
    let gone = false;
    getSocialProfile().then((sp) => { if (!gone) setMyName(sp.profile?.display_name || null); });
    return () => { gone = true; };
  }, []);

  const loadBox = async () => {
    const r = await postcardBox();
    setBox(r);
    setOlder("idle");
  };
  // The stickers and comments on the postcards here (founder, 2026-10-30: on private postcards too):
  // one read per box, read again after a press or a comment. Only the people on a card see its thread.
  const [book, setBook] = useState(null);
  const readBook = () => blotterReadMail((box?.rows || []).filter((r) => (r.type === "postcard" || r.photo) && r.id).map((r) => r.group_id || r.id)).then(setBook);
  useEffect(() => { if (box?.rows?.length) readBook(); }, [box]);
  const load = async () => {
    loadBox();
    const [f, h] = await Promise.all([socialFeed(), getHandle()]);
    setFeed(f);
    setMe({ loaded: true, handle: h.handle || null });
    // The feed read showed the new postcards (read_at): the envelope's dot reads again (gs:mail).
    try { window.dispatchEvent(new Event("gs:mail")); } catch { /* no window */ }
  };
  useEffect(() => { load(); }, []);
  const retry = () => { setFeed(null); setBox(null); load(); };
  const readOlder = async () => {
    if (older === "busy" || !box?.next) return;
    setOlder("busy");
    const r = await postcardBox(box.next);
    if (r.error || r.held) { setOlder("failed"); return; }
    setOlder("idle");
    setBox((b) => {
      const seen = new Set((b.rows || []).map((x) => x.id));
      return { ...b, rows: [...(b.rows || []), ...(r.rows || []).filter((x) => !seen.has(x.id))], next: r.next };
    });
  };
  // With no tab asked for, the first mail decides: new telegrams and no new postcards open
  // Telegrams (and the other way round).
  const autoTab = useRef(!tabParam && !wantedTg && !wantedPc);
  useEffect(() => {
    if (!autoTab.current || !feed || feed.error || feed.held) return;
    autoTab.current = false;
    const r = feed.rows || [];
    const pcNew = r.some((x) => x.type === "postcard" && x.to_me);
    const tgNew = r.some((x) => x.type === "telegram");
    if (tab === "postcards" && !pcNew && tgNew) setTabState("telegrams");
    else if (tab === "telegrams" && !tgNew && pcNew) setTabState("postcards");
  }, [feed]);   // eslint-disable-line react-hooks/exhaustive-deps

  // A texted postcard or telegram (2026-10-24): /Mailbox?claim=<code> from the link's page (the
  // globeskimmers:// link), or the code typed under "Have a code from a text?". The worker
  // delivers the reader's own copy, and the mail reloads with it.
  const [codeOpen, setCodeOpen] = useState(false);
  const [codeText, setCodeText] = useState("");
  const [claiming, setClaiming] = useState(false);
  const claim = async (raw) => {
    const code = linkCodeOf(raw);
    if (code.length !== 8) { showToast("That code doesn’t look right — it’s 8 letters and numbers", "error"); return; }
    if (claiming) return;
    setClaiming(true);
    const { data, error } = await claimLink(code);
    setClaiming(false);
    if (error === "age_required") { showToast("Set your birth year in Settings first (one time)", "error"); return; }
    if (data?.code === "handle_required") { showToast("Pick your @username first — the Seal sits on it", "error"); navigate(createPageUrl("Profile")); return; }
    if (error) { showToast(workerMessage(error, "Couldn’t open it. Try again."), "error"); return; }
    setCodeOpen(false);
    setCodeText("");
    if (data?.kind === "seal") {   // a Seal set aside by the founder (2026-12-01): it sits on the @username now
      const ink = data.seal === "silver" ? "Silver Seal" : "Seal";
      showToast(data?.already ? "You already claimed this Seal" : data?.kept ? "You already carry a Seal, so it stays as it is" : `Your ${ink} is on @${data.handle || "your username"} ✦${data.seal === "silver" ? " Welcome aboard the First Flight" : ""}`, "success");
      navigate(createPageUrl("Profile"));
      return;
    }
    if (data?.kind === "invite") {   // Stamp with a friend (2026-11-26)
      showToast(data?.already ? "You already opened this invite" : "You’re in 🏅 Stamp your first place and you both earn the Stamp-with-a-friend collectible", "success");
      navigate(createPageUrl("Passport"));
      return;
    }
    const tg = data?.kind === "telegram";
    setTab(tg ? "telegrams" : "postcards");
    showToast(data?.already ? "You opened this one already — it’s in your Mailbox" : `Your ${tg ? "telegram" : "postcard"} is here, under New`, "success");
    load();
  };
  const claimParam = params.get("claim");
  useEffect(() => {
    if (!claimParam) return;
    navigate(createPageUrl("Mailbox"), { replace: true });
    claim(claimParam);
  }, [claimParam]);   // eslint-disable-line react-hooks/exhaustive-deps

  const blocked = circle.blockedHandles || new Set();
  const rows = feed && !feed.error ? (feed.rows || []).filter((r) => !blocked.has(lc(r?.by?.handle))) : [];
  const counts = circle.counts || {};
  const addressable = (circle.acc || []).some((r) => r.handle) || (counts.followYou || 0) > 0;

  // Keep a card sent to everyone in your postcard box, or let it go: the pill flips at once
  // and flips back when the worker says no; let go from the box, it leaves the box.
  const keep = async (row) => {
    if (!row?.id) return;
    const want = !row.kept;
    const flip = (v) => {
      setFeed((f) => (f && Array.isArray(f.rows) ? { ...f, rows: f.rows.map((r) => (r?.type === "postcard" && r.id === row.id ? { ...r, kept: v } : r)) } : f));
      setBox((b) => (b && Array.isArray(b.rows) ? { ...b, rows: v ? b.rows.map((r) => (r.id === row.id ? { ...r, kept: true } : r)) : b.rows.filter((r) => r.id !== row.id) } : b));
    };
    flip(want);
    const res = await keepPostcard(row.id, want);
    if (!res.ok) { flip(!want); showToast(workerMessage(res.error, "That didn’t go through. Try again."), "error"); return; }
    showToast(want ? "Kept under Postcards" : "Removed from your postcards", "success");
    if (want) loadBox();
  };

  // "+ Follow" on mail from someone new (2026-10-25): FollowSender shows the outcome on the card.
  const followSender = async (row) => {
    const h = lc(row?.by?.handle);
    if (!h) return { ok: false };
    const res = await circle.follow({ user_id: row.by.user_id, handle: h });
    if (!res.ok) { showToast(workerMessage(res.error, "Couldn’t follow them. Try again."), "error"); return { ok: false }; }
    const pending = res.data?.status === "pending";
    showToast(pending ? `Asked to follow @${h} — they approve first` : `Following @${h}`, "success");
    return { ok: true, status: pending ? "pending" : "accepted" };
  };

  const answer = (op) => async (row) => {
    const res = op === "accept" ? await circle.accept(row) : await circle.decline(row);
    if (!res.ok) showToast(workerMessage(res.error, "That didn’t go through. Try again."), "error");
    else if (op === "accept") showToast(row?.handle ? `@${lc(row.handle)} follows you now` : "They follow you now", "success");
    return res;
  };

  // Mail to me (the feed's new postcards and telegrams); the circle's stamps and broadcast cards
  // are Friends' news now (2026-10-31).
  const mailRows = rows.filter((r) => r.type === "telegram" || (r.type === "postcard" && r.to_me));
  const circleRows = rows.filter((r) => !(r.type === "telegram" || (r.type === "postcard" && r.to_me)));
  const meName = myName || profile?.first_name || null;
  // What I've read: everything in the box that isn't new in the feed.
  const fresh = new Set(mailRows.map((r) => r.id));
  const boxRows = box && !box.error && !box.held ? (box.rows || []).filter((r) => !blocked.has(lc(r?.by?.handle)) && !fresh.has(r.id)) : [];
  const newPc = mailRows.filter((r) => r.type === "postcard");
  const newTg = mailRows.filter((r) => r.type === "telegram");
  const readPc = boxRows.filter((r) => r.type !== "telegram");
  const readTg = boxRows.filter((r) => r.type === "telegram");
  // A message still sealed until its day (2026-11-03) is in the list but counts the morning it opens.
  const tabCounts = { postcards: newPc.filter((r) => !r.sealed_until).length, telegrams: newTg.filter((r) => !r.received_at && !r.sealed_until).length, news: unread.news + unread.requests };

  const isNew = (r) => (r.type === "postcard" || r.type === "telegram") && r.from_new;
  // One message or stamp, in full. `fresh`: from someone you don't follow.
  const card = (r, i, fromNew) => {
    // Sealed until a day (2026-11-03): the envelope only, until that morning.
    if (r.sealed_until) return <SealedRow key={`seal-${r.id || i}`} r={r} />;
    if (r.type === "telegram") {
      return (
        <div key={`tg-${r.id}`} data-tg={r.id} style={{ borderRadius: 4 }}>
          <TelegramCard row={r} me={me.handle} meName={meName} onReply={wireBack} onFollow={followSender} onDelete={(row) => removeCard({ id: row.id, by: row.by, kind: "telegram" })}
            onReport={(row) => openTraveler(row.by, { kind: "telegram", ref: `tg:${row.id}`, note: clip(`Telegram${fromNew ? " from someone new" : ""}, ${whenLabel(row.created_at)}: "${row.body || ""}"`, 480) }, mine(row, false, "telegram"))} />
        </div>
      );
    }
    if (r.type === "postcard" || r.photo) {
      return (
        <div key={`pc-${r.id || r.created_at}-${i}`} data-pc={r.id || undefined} style={{ borderRadius: 14 }}>
          <PostcardCard row={r} onReply={replyFor} me={me.handle} meName={meName} onKeep={keep} onFollow={followSender} onDelete={(row) => removeCard({ id: row.id, by: row.by, kind: "postcard" })}
            onReport={(row) => openTraveler({ ...row.by, postcard_id: row.id || null }, { kind: "postcard", ...(row.id ? { ref: `pc:${row.id}` } : {}), note: clip(fromNew ? `Postcard from someone new${row.place ? ` from ${row.place}` : ""}, ${whenLabel(row.created_at)}` : `Postcard${row.place ? ` from ${row.place}` : ""}, ${whenLabel(row.created_at)}${row.message ? `: "${row.message}"` : ""}`, 480) }, mine(row))} />
          {/* The card's thread (2026-10-30): stickers and comments, for the sender and the addressees only. */}
          {r.id ? <div style={{ marginTop: 8 }}><BlotterStrip mailId={r.group_id || r.id} blotter={book} ownerView={false} onChanged={readBook} /></div> : null}
        </div>
      );
    }
    return (
      <Envelope key={`st-${r.created_at}-${i}`} row={r} variant="full" me={me.handle}
        onReport={(row) => openTraveler(row.by, { kind: "stamp", note: clip(`Stamp in my Mailbox, ${whenLabel(row.created_at)}: ${row.name}${row.city ? `, ${row.city}` : ""}`, 480) })} />
    );
  };

  const skeleton = (label) => (
    <>
      <span className="sr-only" role="status">{label}</span>
      {[0, 1].map((i) => (
        <div key={i} aria-hidden="true" className="animate-pulse motion-reduce:animate-none"
          style={{ height: 112, marginTop: i ? 12 : 0, borderRadius: 14, background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}` }} />
      ))}
    </>
  );
  const failed = (
    <div style={{ padding: 16, background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}`, borderRadius: 16 }}>
      <p style={{ margin: 0, fontSize: fs(14), lineHeight: 1.4, color: NEUTRAL.ink2 }}>Couldn’t load your mailbox.</p>
      <button type="button" onClick={retry}
        style={{ marginTop: 10, minHeight: 44, padding: "0 16px", borderRadius: 14, background: "transparent", border: `1px solid ${BLUE}`, font: "inherit", fontSize: fs(14), fontWeight: 600, color: BLUE, cursor: "pointer" }}>
        Try again
      </button>
    </div>
  );
  const empty = (title, line, action = null) => (
    <div style={{ padding: "24px 20px", background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}`, borderRadius: 18, textAlign: "center" }}>
      <MailboxIcon size={36} strokeWidth={1.6} color={BLUE} aria-hidden="true" focusable="false" style={{ display: "block", margin: "0 auto" }} />
      <p style={{ margin: "10px 0 0", fontFamily: SERIF, fontSize: fs(20), lineHeight: 1.2, color: NEUTRAL.ink }}>{title}</p>
      <p style={{ margin: "6px auto 0", maxWidth: "34ch", fontSize: fs(13), lineHeight: 1.5, color: NEUTRAL.ink2 }}>{line}</p>
      {action}
    </div>
  );
  const outline = { marginTop: 14, minHeight: 44, padding: "0 18px", borderRadius: 999, border: `1px solid ${BLUE}`, background: NEUTRAL.white, font: "inherit", fontSize: fs(14), fontWeight: 600, color: BLUE, cursor: "pointer" };

  // A mail tab: new first (full), then what I've read (folded rows that open), then older pages.
  const mailTab = (kind) => {
    const tg = kind === "telegrams";
    const fresh2 = tg ? newTg : newPc;
    const read = tg ? readTg : readPc;
    if (!feed) return skeleton(tg ? "Loading your telegrams" : "Loading your postcards");
    if (feed.held) return <TeenHoldNote />;
    if (feed.error) return failed;
    const boxReady = !!box && !box.error;
    if (!fresh2.length && boxReady && !read.length && !box.next) {
      return tg
        ? empty(<>No telegrams <em style={{ fontStyle: "italic", color: BLUE }}>yet</em></>, "Telegrams sent to you arrive here sealed. Tap one to open it.", wires ? <button type="button" onClick={() => setWireTo({})} style={outline}>Send a telegram</button> : null)
        : empty(<>No postcards <em style={{ fontStyle: "italic", color: BLUE }}>yet</em></>, "Postcards sent to you land here and stay until you delete them.", <button type="button" onClick={() => setCompose(true)} style={outline}>Send a postcard</button>);
    }
    return (
      <>
        {fresh2.length ? (
          <section aria-label={tg ? "New telegrams" : "New postcards"}>
            <h2 style={KICKER}>{tg ? "New" : "New"} · {fresh2.length}</h2>
            {fresh2.some(isNew) ? (
              <p style={{ margin: "4px 0 0", fontSize: fs(12), lineHeight: 1.45, color: NEUTRAL.ink3 }}>Some are from people you don’t follow. The ••• reports or blocks the sender.</p>
            ) : null}
            <div style={{ display: "flex", flexDirection: "column", gap: 12, marginTop: 8 }}>
              {fresh2.map((r, i) => card(r, i, !!r.from_new))}
            </div>
          </section>
        ) : (
          <p style={{ margin: 0, fontSize: fs(13), lineHeight: 1.5, color: NEUTRAL.ink2 }}>Nothing new. {tg ? "Telegrams you’ve opened are below." : "Postcards you’ve read are below."}</p>
        )}
        <section aria-label={tg ? "Telegrams you’ve opened" : "Postcards you’ve read"} style={{ marginTop: GAP }}>
          {!box ? skeleton("Loading what you’ve read") : box.error ? (
            <p style={{ margin: 0, fontSize: fs(13), color: NEUTRAL.ink2 }}>Couldn’t load the older ones. <button type="button" onClick={loadBox} style={{ border: 0, background: "transparent", padding: 0, font: "inherit", fontWeight: 600, color: BLUE, textDecoration: "underline", cursor: "pointer" }}>Try again</button></p>
          ) : read.length ? (
            <>
              <h2 style={KICKER}>{tg ? "Opened" : "Read"}{!box.next && !box.partial ? ` · ${read.length}` : ""}</h2>
              <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 8 }}>
                {read.map((r, i) => (
                  <ReadRow key={r.id || `r-${i}`} r={r} open={openIds.has(r.id)} onToggle={() => toggleOpen(r.id)}>
                    {card(r, i, false)}
                  </ReadRow>
                ))}
              </div>
            </>
          ) : null}
          {box?.next ? (
            <div style={{ marginTop: 12, textAlign: "center" }}>
              <button type="button" onClick={readOlder} aria-busy={older === "busy" || undefined} style={{ ...outline, marginTop: 0 }}>
                {older === "busy" ? "One moment…" : older === "failed" ? "Couldn’t load older ones. Try again" : `Show older ${tg ? "telegrams" : "postcards"}`}
              </button>
            </div>
          ) : null}
        </section>
      </>
    );
  };

  return (
    <div>
      <Masthead onPostcard={() => setCompose(true)} onTelegram={wires ? () => setWireTo({}) : undefined} addressable={addressable} />
      <div className={COLUMN}>
        {/* Friends is the bar's tab now (founder decision 6B, 2026-11-20): your circle, the City Boards and
            Friends' news sit here, one tap from the mail. */}
        <div role="group" aria-label="Your people" style={{ display: "flex", gap: 8, marginTop: 16, overflowX: "auto", scrollbarWidth: "none" }}>
          {[["Circle", Users, "Your circle"], ["Boards", LayoutGrid, "City Boards"], ["FriendsNews", Sparkles, "Friends’ news"]].map(([route, Icon, label]) => (
            <button key={route} type="button" onClick={() => navigate(createPageUrl(route))}
              style={{ flex: "none", display: "inline-flex", alignItems: "center", gap: 8, minHeight: 40, padding: "0 14px", borderRadius: 999, background: "#fff", border: `1px solid rgba(43,76,140,.25)`, color: BLUE, font: "inherit", fontSize: 13.5, fontWeight: 650, cursor: "pointer" }}>
              <Icon size={16} strokeWidth={2.1} aria-hidden="true" focusable="false" />{label}
            </button>
          ))}
        </div>
        {me.loaded && !me.handle ? <ClaimCard onClaimed={(h) => setMe({ loaded: true, handle: h })} style={{ marginTop: 16 }} /> : null}
        <MailTabs tab={tab} onTab={setTab} counts={tabCounts} />
        <div role="tabpanel" id={`mail-panel-${tab}`} aria-labelledby={`mail-tab-${tab}`} style={{ paddingTop: 16 }}>
          {tab === "sent" ? <SentList /> : tab === "news" ? <FriendsNewsBody /> : mailTab(tab)}
        </div>

        {/* A friend texted a postcard or telegram (2026-10-24): the link's code opens it here. */}
        {tab === "postcards" || tab === "telegrams" ? (
          codeOpen ? (
            <form onSubmit={(e) => { e.preventDefault(); claim(codeText); }}
              style={{ marginTop: GAP, padding: "12px 14px", borderRadius: 14, background: NEUTRAL.white, border: `1px solid ${NEUTRAL.airmailLine}` }}>
              <label htmlFor="gs-claim-code" style={{ display: "block", fontFamily: MONO, fontSize: fs(10), letterSpacing: ".16em", textTransform: "uppercase", color: BLUE }}>The link or code from the text</label>
              <div style={{ display: "flex", gap: 8, marginTop: 8 }}>
                <input id="gs-claim-code" value={codeText} onChange={(e) => setCodeText(e.target.value.slice(0, 80))} placeholder="K7Q2 M9PA"
                  autoCapitalize="characters" autoCorrect="off" autoComplete="off" spellCheck={false} enterKeyHint="go"
                  style={{ flex: 1, minWidth: 0, minHeight: 44, padding: "0 12px", borderRadius: 12, border: `1px solid ${NEUTRAL.airmailLine}`, background: NEUTRAL.white, fontFamily: MONO, fontSize: fs(16), letterSpacing: ".1em", color: NEUTRAL.ink }} />
                <button type="submit" aria-busy={claiming || undefined}
                  style={{ flex: "none", minHeight: 44, padding: "0 18px", borderRadius: 12, border: 0, background: NEUTRAL.stamp, color: NEUTRAL.white, font: "inherit", fontSize: fs(14), fontWeight: 600 }}>
                  {claiming ? "Opening…" : "Open"}
                </button>
              </div>
              <p style={{ margin: "6px 0 0", fontSize: fs(11.5), lineHeight: 1.4, color: NEUTRAL.ink3 }}>Paste the whole link, or type the 8 letters and numbers at its end (globeskimmers.io/m/K7Q2M9PA).</p>
            </form>
          ) : (
            <button type="button" onClick={() => setCodeOpen(true)}
              style={{ display: "block", margin: `${GAP}px auto 0`, minHeight: 40, padding: "0 4px", border: 0, background: "transparent", font: "inherit", fontSize: fs(12.5), fontWeight: 600, color: BLUE, textDecoration: "underline", textUnderlineOffset: 3, cursor: "pointer" }}>
              Have a code from a text? Open it
            </button>
          )
        ) : null}
      </div>

      {traveler ? (
        <TravelerSheet person={traveler.person} report={traveler.report}
          postcard={traveler.pc ? { what: traveler.pc.kind, onReply: traveler.pc.reply ? () => (traveler.pc.kind === "telegram" ? wireBack(traveler.pc) : replyFor(traveler.pc)) : undefined, onDelete: () => removeCard(traveler.pc) } : null}
          onClose={() => setTraveler(null)} onChanged={() => { setTraveler(null); circle.retry(); load(); }} />
      ) : null}
      <PostcardCompose open={compose} onClose={() => setCompose(false)} onSent={load}
        blocked={circle.blocked} />
      {wireTo ? (
        <TelegramCompose open replyTo={wireTo.reply_to ? wireTo : null} onClose={() => setWireTo(null)} onSent={() => { setWireTo(null); load(); }}
          blocked={circle.blocked} meName={meName} meHandle={me.handle} />
      ) : null}
      {replyPick ? (
        <ReplyWays name={nameFor(replyPick.by)} onClose={() => setReplyPick(null)}
          onPostcard={() => setReplyTo({ postcard_id: replyPick.id, name: nameFor(replyPick.by), group: othersOf(replyPick), all: !!replyPick.all })} onTelegram={() => wireBack(replyPick, !!replyPick.all)} />
      ) : null}
      {replyTo ? (
        <PostcardCompose open replyTo={replyTo} onClose={() => setReplyTo(null)} onSent={() => { setReplyTo(null); load(); }}
          blocked={circle.blocked} />
      ) : null}
    </div>
  );
}

export default function MailboxPage() {
  const { socialTier, socialTierReady } = useAuth();
  // Nothing social until the age tier is known; a 13-17 account keeps the masthead and the
  // chevron with the hold note, and the circle isn't read for them.
  if (!socialTierReady || socialTier === "blocked") return <Masthead />;
  if (socialTier === "confirm") {
    return (
      <div>
        <Masthead />
        <div className={COLUMN}><div style={{ marginTop: 16 }}><ConfirmBirthdayNote /></div></div>
      </div>
    );
  }
  if (socialTier === "teen") {
    return (
      <div>
        <Masthead />
        <div className={COLUMN}><div style={{ marginTop: 16 }}><TeenHoldNote /></div></div>
      </div>
    );
  }
  return <MailboxBody />;
}
