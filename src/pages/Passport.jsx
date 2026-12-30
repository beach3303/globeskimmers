import React, { useState, useEffect, useCallback, useRef, useMemo } from "react";
import { useNavigate } from "react-router-dom";
import { createPageUrl } from "@/utils";
import { ChevronLeft, ChevronRight, Loader2, Plus, Trash2, Calendar, RefreshCw, X, UserPlus, Mail, Camera } from "lucide-react";
import { IVORY, IVORY_2, TEAL_DEEP, SHADOW_CARD_SOFT, NEUTRAL } from "@/components/redesign/constants";
import { useIsTablet } from "@/lib/useIsTablet";
import { useAuth } from "@/lib/AuthContext";
import { cityBoardUrl, hasBoard } from "@/lib/boardLinks";
import { showToast } from "@/components/Toast";
import { PassportPrivacyChip, PassportAudienceSheet } from "@/components/privacy/PassportPrivacy";
import { usePassportAudience, audWord } from "@/lib/audience";
import { addStamp, metersBetween, proofToast, listPassport, STAMP_EARLIEST, photoOptions, uploadStampPhoto, setStampDate, deleteStamp, deleteStampPhoto, createTagInvite, getTagByToken, claimTag, blockTagger, reportShared, listTags, respondTag, getShareLink, getPublicPassport, getAdminPassport, getAgeInfo, setAgeGate, setBirthday, listCitySets, blotterRead, socialFollow, photoPlace, sortStamps, mintShareLink, listShareLinks, revokeShareLink, setBookletOrder } from "@/lib/passport";
import { placeSearch } from "@/lib/placeSearch";
import { stampArtUrl } from "@/lib/stampArt";
import { TAGGING_ENABLED } from "@/lib/flags";
import { respectPlaceFor, needsRespectNote, isPlainArt } from "@/lib/respectPlaces";
import RespectPlaceSheet from "@/components/passport/RespectPlaceSheet";
import { setStampArt } from "@/lib/passport";
import { STAMP_INK_STRENGTH } from "@/lib/stampDesign";
import TypographicStamp from "@/components/passport/TypographicStamp";
import AirportStamp from "@/components/passport/AirportStamp";
import LandStamp from "@/components/passport/LandStamp";
import LocalFavoriteStamp, { isLocalFavorite, localFavoriteLine } from "@/components/passport/LocalFavoriteStamp";
import { useLocation, isLiveFix } from "@/components/location/LocationContext";
import { useDistanceUnit } from "@/components/location/distanceUnit";
import PassportBook, { packBookPages, readFontScale, fitsTogether } from "@/components/passport/PassportBook";
import CrossingsWaiting from "@/components/passport/CrossingsWaiting";
import BlotterStrip from "@/components/passport/Blotter";
import { isAdminEmail } from "@/lib/admins";
import { localISODate } from "@/lib/localDate";
import { stampRadiusFor } from "@/lib/stampRadius";
import { getStampFix } from "@/lib/geolocation";
import { resizePhoto } from "@/lib/resizePhoto";
import { isPlain, renderLook } from "@/lib/photoLook";
import PhotoEditor from "@/components/passport/PhotoEditor";
import StampEarnedSheet from "@/components/passport/StampEarnedSheet";
import CollectibleReward from "@/components/passport/CollectibleReward";
import { listCollectibles } from "@/lib/collectibles";
import { readPhotoExif } from "@/lib/photoExif";
import { uploadStampClip } from "@/lib/clips";
import { takeSharedPhotos, SHARED_PHOTOS_EVENT } from "@/lib/sharedPhotos";
import PhotoLightbox from "@/components/finder/PhotoLightbox";
import NearbyStampPrompt, { NEARBY_KEY, nearbySensingOn } from "@/components/passport/NearbyStampPrompt";
import StampActions from "@/components/passport/StampActions";
import PlacePage from "@/components/passport/PlacePage";
import StampsNearYou from "@/components/home/StampsNearYou";
import { countryCode } from "@/lib/countries";
import { distanceUnit } from "@/lib/units";
import { Wrench } from "lucide-react";
import { useFlag } from "@/lib/remoteFlags";
import { canPickNative, pickPhotosNative } from "@/lib/pickPhotosNative";
import FirstStampsTour, { firstTourSeen, markFirstTourSeen } from "@/components/onboarding/FirstStampsTour";
import PhotoSorter from "@/components/passport/PhotoSorter";
import ContributeAlbum, { SharedContributeSheet } from "@/components/passport/ContributeAlbum";
import BoardPostcards from "@/components/passport/BoardPostcards";
import CityCardsPage from "@/components/citycards/CityCardsPage";
import { BookplateStats } from "@/components/profile/Bookplate";
import PhotoPackets from "@/components/passport/PhotoPackets";
import HeldHandleClaim from "@/components/passport/HeldHandleClaim";
import PhotoFooter from "@/components/passport/PhotoFooter";
import TravelerSheet from "@/components/social/TravelerSheet";
import { blockTarget, blockReady } from "@/lib/blocks";


// ============================================================================
// Passport — the personal, private travel journal. Stamps you EARN by being
// somewhere (or by proving it with a photo), kept for life, with your own
// photos. Memory-journal first: photos + captions lead; stats/map are quiet.
// See docs/PASSPORT_MEANING_MODEL.md. Data via src/lib/passport.js → Worker.
// ============================================================================
const SERIF = '"Instrument Serif", "Iowan Old Style", Georgia, serif';
const SANS = '"Inter Tight", ui-sans-serif, system-ui, -apple-system, sans-serif';
const MONO = '"JetBrains Mono", ui-monospace, Menlo, monospace';
const INK = "#16110D", INK2 = "#3A3128", INK3 = "#736657", RULE = "rgba(22,17,13,.12)";
const STAMP = "#B0472F"; // warm passport-ink red (the stamp color)
const fs = (px) => `calc(${px}px * var(--fs, 1))`;

const KIND = {
  country: { icon: "🌍", label: "Country" },
  city: { icon: "🏙️", label: "City" },
  airport: { icon: "✈️", label: "Airport" },
  icon: { icon: "🗽", label: "National Icon" },
  wonder: { icon: "🏔️", label: "Natural Wonder" },
  attraction: { icon: "📍", label: "Attraction" },
};

const fmtDate = (iso) => {
  if (!iso) return null;
  try { return new Date(iso + "T00:00:00").toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" }); }
  catch { return iso; }
};

function VerifiedBadge({ verified }) {
  // Three proofs earn the ✓ (founder, 2026-09-28): the phone at the place,
  // a photo whose own location tag puts you there, or the place recognised in
  // your photo. A photo with no proof is a memory; self-added shows no badge.
  if (verified === "gps") return <Chip bg="#E7F3EA" color="#266A3B">✓ Verified visit</Chip>;
  if (verified === "photo_loc") return <Chip bg="#E7F3EA" color="#266A3B">✓ Verified · photo location</Chip>;
  if (verified === "photo_ai") return <Chip bg="#E7F3EA" color="#266A3B">✓ Verified · photo</Chip>;
  if (verified === "photo") return <Chip bg={IVORY_2} color={INK3}>📸 With photo</Chip>;
  return null;
}
function Chip({ children, bg, color }) {
  return <span style={{ background: bg, color, fontSize: fs(10.5), fontFamily: SANS, fontWeight: 600 }} className="px-2 py-0.5 rounded-full leading-tight inline-block">{children}</span>;
}
// A Local favorite always says who vouched for it (founder, 2026-10-12), in
// the words the booklet prints under the stamp: how many people who've been
// there had recommended the place when this stamp was earned.
function LocalFavoriteChip({ stamp }) {
  const line = localFavoriteLine(stamp);
  return <Chip bg="#E8F4F2" color="#0A5F58">Local favorite · {line.charAt(0).toLowerCase() + line.slice(1)}</Chip>;
}

// Trip note — private unless the owner shared it; visitors only ever receive shared ones.
function TripNote({ stamp, readOnly }) {
  if (!stamp.note) return null;
  return (
    <div className="w-full mt-2.5 rounded-xl px-3 py-2" style={{ background: IVORY_2, border: `1px solid ${RULE}` }}>
      {!readOnly && (
        <div style={{ fontFamily: MONO, fontSize: fs(9.5), letterSpacing: ".06em", color: INK3, textTransform: "uppercase" }}>
          {stamp.kind === "airport" || stamp.entity_type === "border" ? "✈️ Trip note" : "📝 Memory"} · {stamp.note_public ? "🌍 Shared" : "🔒 Private"}
        </div>
      )}
      <div style={{ fontFamily: SERIF, fontStyle: "italic", fontSize: fs(15), color: INK, lineHeight: 1.3, marginTop: readOnly ? 0 : 2, whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}>
        {stamp.note}
      </div>
    </div>
  );
}

function StampCard({ stamp, onChanged, onEnlarge, fromName, homeCity, readOnly }) {
  const isHome = stamp.kind === "city" && homeCity && String(stamp.city || "").toLowerCase() === String(homeCity).toLowerCase();
  const k = KIND[stamp.kind] || KIND.attraction;
  // A Local favorite (founder, 2026-10-12) prints its own teal stamp: never
  // the icon art, never the typographic stamp.
  const localFav = isLocalFavorite(stamp);
  // Bespoke landmark stamp art (falls back to the category emoji if none exists).
  // Country stamps use the flag, not bespoke art.
  const artUrl = localFav || stamp.kind === "country" || isPlainArt(stamp) ? null : stampArtUrl(stamp.name, { entityId: stamp.entity_id, country: stamp.country, city: stamp.city, region: stamp.region });
  const [artFailed, setArtFailed] = useState(false);
  const showArt = !!artUrl && !artFailed;
  // Country stamps keep the flag; every other kind falls back to a typographic
  // stamp instead of the category emoji, so no stamp ever looks unfinished.
  const showTypo = stamp.kind !== "country" && !showArt && !localFav;
  const fileRef = useRef(null);
  const [busy, setBusy] = useState(false);
  const [showDate, setShowDate] = useState(false);
  const [confirmDel, setConfirmDel] = useState(false);
  const [dateVal, setDateVal] = useState(stamp.visited_on || "");
  const [tagBusy, setTagBusy] = useState(false);
  // Tag a friend (founder bug, 2026-10-10): the old flow ONLY minted a share
  // link, so an in-app tag never had a recipient and the friend's Mailbox
  // "tagged you" card never fired. Now: pick a friend by @username (the tag
  // lands in their Mailbox to Allow/Decline), with the share link kept as the
  // fallback for friends not on the app yet.
  const [tagOpen, setTagOpen] = useState(false);
  const [friends, setFriends] = useState(null); // null = not loaded yet
  const openTagPicker = async () => {
    if (tagOpen) { setTagOpen(false); return; }
    setTagOpen(true);
    if (friends === null) {
      const { data } = await socialFollow("list");
      const mine = []; const seen = new Set();
      for (const f of [...(data?.following || []), ...(data?.followers || [])]) {
        if (f.handle && f.status === "accepted" && !seen.has(f.user_id)) { seen.add(f.user_id); mine.push(f); }
      }
      setFriends(mine);
    }
  };
  const tagFriend = async (h) => {
    setTagBusy(true);
    const { data, error } = await createTagInvite({ stamp_id: stamp.id, from_name: fromName, to_handle: h });
    setTagBusy(false);
    if (error) { showToast(error, "error"); return; }
    setTagOpen(false);
    showToast(`Tagged @${data?.to_handle || h} — it's waiting in their Mailbox 🛂`, "success");
  };
  // Share-link fallback — honest about delivery: the friend only gets it if
  // the share sheet actually sends it (a dismissed sheet is NOT a sent invite).
  const shareInvite = async () => {
    setTagBusy(true);
    const { data, error } = await createTagInvite({ stamp_id: stamp.id, from_name: fromName });
    setTagBusy(false);
    if (error || !data?.url) { showToast(error || "Couldn't create invite", "error"); return; }
    const text = `I tagged you at ${stamp.name} on Globeskimmers 🛂 — add it to your Virtual Passport:`;
    try {
      if (navigator.share) { await navigator.share({ title: "Globeskimmers", text, url: data.url }); showToast("Invite shared 📨", "success"); }
      else if (navigator.clipboard) { await navigator.clipboard.writeText(`${text} ${data.url}`); showToast("Invite link copied — paste it to them", "success"); }
      else showToast("Invite link created — it only reaches them if you send it", "error");
    } catch { showToast("Invite not sent", "error"); } // share sheet dismissed
  };
  const place = [stamp.city, stamp.region, stamp.country].filter(Boolean).join(", ");
  const photos = stamp.photos || [];

  // The photo passes through our looks first (PhotoEditor, 2026-10-19), then uploads.
  const [edit, setEdit] = useState(null);
  const onPick = async (e) => {
    const file = e.target.files?.[0];
    e.target.value = "";
    if (!file) return;
    try {
      const exif = await readPhotoExif(file);   // before resizing strips it
      setEdit({ image: await resizePhoto(file), exif });
    } catch (err) { showToast(err?.message || "Couldn't read that photo", "error"); }
  };
  const sendPhoto = async ({ image, exif }) => {
    setBusy(true);
    try {
      const { data, error } = await uploadStampPhoto({ stamp_id: stamp.id, image, visited_on: stamp.visited_on || undefined, exif });
      if (error) showToast(error, "error"); else { showToast(proofToast(data?.proof) || "Photo added 📸", "success"); onChanged(); }
    } catch (err) { showToast(err?.message || "Upload failed", "error"); }
    finally { setBusy(false); }
  };
  const editor = (
    <PhotoEditor open={!!edit} image={edit?.image || null}
      onDone={(u) => { const it = edit; setEdit(null); if (it) sendPhoto({ ...it, image: u }); }}
      onClose={() => { const it = edit; setEdit(null); if (it) sendPhoto(it); }} />
  );
  const saveDate = async () => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(dateVal)) { setShowDate(false); return; }
    if (dateVal < STAMP_EARLIEST) { showToast("Stamps go back to January 1, 2020", "error"); return; }
    setBusy(true);
    const { error } = await setStampDate(stamp.id, dateVal);
    setBusy(false); setShowDate(false);
    if (error) showToast(error, "error"); else { showToast("Date updated", "success"); onChanged(); }
  };
  const removeStamp = async () => {
    setBusy(true);
    const { error } = await deleteStamp(stamp.id);
    setBusy(false); setConfirmDel(false);
    if (error) showToast(error, "error"); else { showToast("Stamp removed", "success"); onChanged(); }
  };
  const removePhoto = async (photoId) => {
    const { error } = await deleteStampPhoto(photoId);
    if (error) showToast(error, "error"); else { showToast("Photo removed", "success"); onChanged(); }
  };

  // Border crossings render the land stamp (state welcome sign / checkpoint).
  if (stamp.kind === "state" || (stamp.kind === "country" && stamp.entity_type === "border" && stamp.meta?.direction)) {
    return (
      <div className="bg-white rounded-[20px] p-3 flex flex-col items-center" style={{ boxShadow: SHADOW_CARD_SOFT, border: `1px solid ${RULE}` }}>
        {stamp.kind === "state"
          ? <LandStamp template="state" name={stamp.region || stamp.name} date={stamp.visited_on} direction={stamp.meta?.direction || null} ink={stamp.meta?.ink || null} post={stamp.meta?.post || null} width={264} />
          : <LandStamp template="country" name={String(stamp.name || "").split(" · ")[0]} countryCode={String(stamp.entity_id || "").split(":")[0]} date={stamp.visited_on} direction={stamp.meta?.direction || null} ink={stamp.meta?.ink || null} post={stamp.meta?.post || null} width={264} />}
        <div className="flex items-center gap-2 mt-1.5">
          <VerifiedBadge verified={stamp.verified} />
          {!readOnly && (
            <button onClick={() => setConfirmDel(true)} className="rounded-lg px-2.5 py-1" style={{ background: IVORY_2, color: INK2, fontSize: fs(11.5) }} aria-label="Remove this stamp">Remove</button>
          )}
        </div>
        {confirmDel && !readOnly && (
          <span className="inline-flex items-center gap-1.5 mt-1.5">
            <button onClick={removeStamp} disabled={busy} className="rounded-lg px-2.5 py-1 font-semibold" style={{ background: "#B0472F", color: "#fff", fontSize: fs(11.5) }}>Yes, remove</button>
            <button onClick={() => setConfirmDel(false)} className="rounded-lg px-2.5 py-1" style={{ background: IVORY_2, color: INK2, fontSize: fs(11.5) }}>Keep</button>
          </span>
        )}
      </div>
    );
  }

  // Airport arrival stamps render the authentic in-app stamp; memory photos welcome.
  if (stamp.kind === "airport") {
    return (
      <div className="bg-white rounded-[20px] p-3 flex flex-col items-center" style={{ boxShadow: SHADOW_CARD_SOFT, border: `1px solid ${RULE}` }}>
        <AirportStamp ink={stamp.meta?.ink || null} iata={String(stamp.entity_id || "").split(":")[0]} city={stamp.city} country={stamp.country} countryCode={stamp.country} date={stamp.visited_on} width={264}  direction={stamp.meta?.direction || null} />
        <div className="flex items-center gap-2 mt-1.5">
          <VerifiedBadge verified={stamp.verified} />
          {!readOnly && (confirmDel ? (
            <span className="inline-flex items-center gap-1.5">
              <button onClick={removeStamp} disabled={busy} className="rounded-lg px-2.5 py-1 font-semibold" style={{ background: "#B0472F", color: "#fff", fontSize: fs(11.5) }}>Remove</button>
              <button onClick={() => setConfirmDel(false)} className="rounded-lg px-2.5 py-1" style={{ background: IVORY_2, color: INK2, fontSize: fs(11.5) }}>Keep</button>
            </span>
          ) : (
            <button onClick={() => setConfirmDel(true)} className="rounded-lg px-2 py-1" style={{ background: IVORY_2, color: INK3, fontSize: fs(11.5) }} title="Remove">🗑</button>
          ))}
        </div>

        <TripNote stamp={stamp} readOnly={readOnly} />

        {/* Memory photos — thumbnails you can enlarge (same as iconic stamps) */}
        {photos.length > 0 && (
          <div className="flex gap-2 mt-3 flex-wrap justify-center">
            {photos.map((p) => (
              <div key={p.id} className="relative shrink-0">
                <img src={p.photo_url} alt="" loading="lazy" onClick={() => onEnlarge(p.photo_url, stamp)}
                  className="cursor-pointer active:scale-95 transition-transform"
                  style={{ width: 84, height: 84, objectFit: "cover", borderRadius: 12, border: `1px solid ${RULE}` }} />
                {!readOnly && (
                  <button onClick={() => removePhoto(p.id)} className="absolute -top-1.5 -right-1.5 w-6 h-6 rounded-full flex items-center justify-center" style={{ background: "rgba(0,0,0,0.72)", border: "1.5px solid #fff", boxShadow: "0 1px 4px rgba(0,0,0,.4)" }}>
                    <X size={13} color="#fff" strokeWidth={2.75} />
                  </button>
                )}
              </div>
            ))}
          </div>
        )}
        {!readOnly && (<>
          <button onClick={() => fileRef.current?.click()} disabled={busy}
            className="mt-3 w-full flex items-center justify-center gap-2 rounded-xl py-2.5"
            style={{ background: IVORY_2, color: INK2, border: `1px dashed ${RULE}`, fontSize: fs(13), fontWeight: 600 }}>
            {busy ? <Loader2 size={15} className="animate-spin" /> : <Plus size={15} strokeWidth={2.4} />}
            {photos.length ? "Add another photo" : "Add a memory photo"}
          </button>
          <input ref={fileRef} type="file" accept="image/*" className="hidden" onChange={onPick} />
          {editor}
        </>)}
      </div>
    );
  }

  return (
    <div className="bg-white rounded-[20px] p-4" style={{ boxShadow: SHADOW_CARD_SOFT, border: `1px solid ${RULE}` }}>
      {localFav && (
        <div className="flex justify-center mb-3">
          <LocalFavoriteStamp name={stamp.name} city={stamp.city} country={stamp.country} date={stamp.visited_on} width={150} strength={STAMP_INK_STRENGTH} />
        </div>
      )}
      {showTypo && (
        <div className="flex justify-center mb-3">
          <TypographicStamp
            name={stamp.name} city={stamp.city} region={stamp.region}
            country={stamp.country} date={stamp.visited_on}
            entityId={stamp.entity_id || stamp.id} width={138} overprint strength={STAMP_INK_STRENGTH} film={stamp.meta?.film || null}
            ink={/^#[0-9a-f]{6}$/i.test(String(stamp.meta?.ink || "")) ? stamp.meta.ink : undefined}
          />
        </div>
      )}
      {showArt && (
        <div className="flex justify-center mb-3">
          <img src={artUrl} alt={stamp.name} onError={() => setArtFailed(true)} onClick={() => onEnlarge(artUrl, stamp)}
            className="cursor-pointer active:scale-95 transition-transform"
            style={{ width: 138, height: 138, objectFit: "contain" }} />
        </div>
      )}
      <div className="flex items-start justify-between gap-2">
        <div className="flex items-start gap-2.5 min-w-0">
          {!showArt && !showTypo && !localFav && <div className="shrink-0 rounded-xl flex items-center justify-center" style={{ width: 42, height: 42, background: IVORY_2, fontSize: 22 }}>{k.icon}</div>}
          <div className="min-w-0">
            <p className="truncate" style={{ fontFamily: SERIF, fontSize: fs(19), color: INK, lineHeight: 1.15 }}>{stamp.name}</p>
            {place && <p className="truncate" style={{ color: INK3, fontSize: fs(12), fontFamily: MONO }}>{place}</p>}
          </div>
        </div>
        {!readOnly && (
          <button onClick={() => setConfirmDel(true)} disabled={busy} className="shrink-0 w-8 h-8 rounded-full flex items-center justify-center hover:bg-black/5" title="Delete stamp" aria-label="Delete stamp">
            <Trash2 size={15} color="#C2392F" strokeWidth={2} />
          </button>
        )}
      </div>

      {/* Movie scene stamp: the film behind the place */}
      {stamp.meta?.film?.title && (
        <div className="mt-3 rounded-xl px-3 py-2.5" style={{ background: IVORY_2 }}>
          <p style={{ fontFamily: SERIF, fontSize: fs(16), color: INK, lineHeight: 1.2 }}>The scene from <i>{stamp.meta.film.title}</i>{stamp.meta.film.year ? ` (${stamp.meta.film.year})` : ""}</p>
          {stamp.meta.film.scene && <p style={{ color: INK2, fontSize: fs(12.5), lineHeight: 1.4, marginTop: 3 }}>{stamp.meta.film.scene}</p>}
          {Array.isArray(stamp.meta.film.cast) && stamp.meta.film.cast.length > 0 && (
            <p style={{ fontFamily: MONO, color: INK3, fontSize: fs(11), lineHeight: 1.45, marginTop: 4 }}>
              {stamp.meta.film.cast.map((c) => (c.role ? `${c.actor} as ${c.role}` : c.actor)).join(" · ")}
            </p>
          )}
        </div>
      )}

      {/* In-app delete confirm (no native dialog — reliable in the iOS WebView) */}
      {confirmDel && (
        <div className="mt-3 rounded-xl p-3" style={{ background: "#FBE0DC", border: "1px solid #F1B8B0" }}>
          <p style={{ color: "#A82C24", fontSize: fs(13), fontWeight: 600, lineHeight: 1.4 }}>Delete this stamp? Its photos are removed too.</p>
          <div className="flex gap-2 mt-2">
            <button onClick={() => setConfirmDel(false)} disabled={busy} className="flex-1 rounded-lg py-2 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13) }}>Cancel</button>
            <button onClick={removeStamp} disabled={busy} className="flex-1 rounded-lg py-2 font-semibold" style={{ background: "#C2392F", color: "#fff", fontSize: fs(13) }}>{busy ? "Removing…" : "Delete"}</button>
          </div>
        </div>
      )}

      <div className="flex items-center gap-2 flex-wrap mt-2.5">
        {isHome && <Chip bg="#F3E2C7" color={STAMP}>🏠 Home</Chip>}
        {localFav && <LocalFavoriteChip stamp={stamp} />}
        <VerifiedBadge verified={stamp.verified} />
        {readOnly ? (
          stamp.visited_on && <span className="inline-flex items-center gap-1" style={{ color: INK3, fontSize: fs(12) }}><Calendar size={12} color={INK3} /> {fmtDate(stamp.visited_on)}</span>
        ) : (
          <button onClick={() => setShowDate((s) => !s)} className="inline-flex items-center gap-1" style={{ color: INK2, fontSize: fs(12) }}>
            <Calendar size={12} color={INK3} /> {stamp.visited_on ? fmtDate(stamp.visited_on) : "Add date"}
          </button>
        )}
      </div>

      {!readOnly && showDate && (
        <div className="flex items-center gap-2 mt-2">
          <input type="date" value={dateVal} onChange={(e) => setDateVal(e.target.value)} min={STAMP_EARLIEST} max={localISODate()}
            className="rounded-lg px-2 py-1" style={{ border: `1px solid ${RULE}`, fontSize: fs(13), color: INK }} />
          <button onClick={saveDate} disabled={busy} className="rounded-lg px-3 py-1 font-semibold" style={{ background: TEAL_DEEP, color: "#fff", fontSize: fs(12.5) }}>Save</button>
        </div>
      )}

      <TripNote stamp={stamp} readOnly={readOnly} />

      {/* Memory photos */}
      {photos.length > 0 && (
        <div className="flex gap-2 mt-3 overflow-x-auto" style={{ scrollbarWidth: "none" }}>
          {photos.map((p) => (
            <div key={p.id} className="relative shrink-0">
              <img src={p.photo_url} alt="" loading="lazy" onClick={() => onEnlarge(p.photo_url, stamp)}
                className="cursor-pointer active:scale-95 transition-transform"
                style={{ width: 84, height: 84, objectFit: "cover", borderRadius: 12, border: `1px solid ${RULE}` }} />
              {!readOnly && (
                <button onClick={() => removePhoto(p.id)} className="absolute -top-1.5 -right-1.5 w-6 h-6 rounded-full flex items-center justify-center" style={{ background: "rgba(0,0,0,0.72)", border: "1.5px solid #fff", boxShadow: "0 1px 4px rgba(0,0,0,.4)" }}>
                  <X size={13} color="#fff" strokeWidth={2.75} />
                </button>
              )}
            </div>
          ))}
        </div>
      )}

      {/* Add photo + tag — owner-only (hidden in a friend's read-only view) */}
      {!readOnly && (<>
      <button onClick={() => fileRef.current?.click()} disabled={busy}
        className="mt-3 w-full flex items-center justify-center gap-2 rounded-xl py-2.5"
        style={{ background: IVORY_2, color: INK2, border: `1px dashed ${RULE}`, fontSize: fs(13), fontWeight: 600 }}>
        {busy ? <Loader2 size={15} className="animate-spin" /> : <Plus size={15} strokeWidth={2.4} />}
        {photos.length ? "Add another photo" : "Add a memory photo"}
      </button>
      <input ref={fileRef} type="file" accept="image/*" className="hidden" onChange={onPick} />
          {editor}

      {/* Tag who you were with — pick a friend (@username → their Mailbox,
          Allow/Decline on their own Virtual Passport), or share a link for
          friends not on the app yet. Hidden while TAGGING_ENABLED is false
          (founder, 2026-10-10: parked until thousands of users). */}
      {TAGGING_ENABLED && (<>
      <button onClick={openTagPicker} disabled={tagBusy} className="mt-2 w-full flex items-center justify-center gap-2 rounded-xl py-2.5"
        style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13), fontWeight: 600 }}>
        <UserPlus size={15} strokeWidth={2.2} /> {tagBusy ? "Tagging…" : "Tag who you were with"}
      </button>
      {tagOpen && (
        <div className="mt-2 rounded-xl p-3" style={{ background: IVORY_2, border: `1px solid ${RULE}` }}>
          {friends === null ? (
            <div className="flex items-center gap-2" style={{ color: INK2, fontSize: fs(12.5) }}>
              <Loader2 size={14} className="animate-spin" /> Loading your friends…
            </div>
          ) : (<>
            {friends.length > 0 ? (
              <div className="flex flex-wrap gap-2">
                {friends.slice(0, 12).map((f) => (
                  <button key={f.user_id} onClick={() => tagFriend(f.handle)} disabled={tagBusy}
                    className="rounded-full px-3 py-1.5"
                    style={{ background: "#fff", color: TEAL_DEEP, border: `1px solid ${TEAL_DEEP}`, fontSize: fs(12), fontWeight: 600 }}>
                    @{f.handle}
                  </button>
                ))}
              </div>
            ) : (
              <p style={{ color: INK2, fontSize: fs(12.5), margin: 0 }}>None of your friends has a @username yet — share an invite link instead.</p>
            )}
            <button onClick={shareInvite} disabled={tagBusy} className="mt-2 w-full rounded-lg py-2"
              style={{ background: "#fff", color: INK2, border: `1px dashed ${RULE}`, fontSize: fs(12.5), fontWeight: 600 }}>
              Share an invite link instead
            </button>
          </>)}
        </div>
      )}
      </>)}
      </>)}
    </div>
  );
}

// "Tagged you" inbox card — someone tagged you at a place; Allow → the stamp is
// minted on your passport, Decline → nothing.
function TagInbox({ tag, onDone, onProve }) {
  const [busy, setBusy] = useState(false);
  const k = KIND[tag.kind] || KIND.attraction;
  const place = [tag.city, tag.country].filter(Boolean).join(", ");
  const who = tag.from_name || "A traveler";
  const respond = async (action) => {
    setBusy(true);
    const { data, error } = await respondTag(tag.id, action);
    setBusy(false);
    if (error) { showToast(error, "error"); return; }
    if (action === "accept" && data?.needs_proof) {
      showToast("Noted — you were there together. Add a photo from that day to earn the stamp", "success");
      onProve?.(data.place || null);
    } else showToast(action === "accept" ? "You already have this stamp 🛂" : "Declined", "success");
    onDone();
  };
  return (
    <div className="rounded-[18px] p-3.5" style={{ boxShadow: SHADOW_CARD_SOFT, border: "1px solid #EAD9AE", background: "#FFFBF0" }}>
      <div className="flex items-start gap-2.5">
        <div className="shrink-0 rounded-xl flex items-center justify-center" style={{ width: 40, height: 40, background: IVORY_2, fontSize: 20 }}>{k.icon}</div>
        <div className="min-w-0 flex-1">
          <p style={{ color: INK, fontSize: fs(13.5), lineHeight: 1.4 }}><b>{who}</b> tagged you at <b>{tag.name}</b>{place ? ` · ${place}` : ""}</p>
          <p style={{ color: INK3, fontSize: fs(11.5), marginTop: 1 }}>Add this stamp to your Virtual Passport?</p>
        </div>
      </div>
      <div className="flex gap-2 mt-2.5">
        <button onClick={() => respond("decline")} disabled={busy} className="flex-1 rounded-lg py-2 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13) }}>Decline</button>
        <button onClick={() => respond("accept")} disabled={busy} className="flex-1 rounded-lg py-2 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(13) }}>{busy ? "…" : "Allow ✓"}</button>
      </div>
    </div>
  );
}

// Sample stamps for the in-app "See a sample passport" preview (never saved to
// the server; view-only). Shows a range: airport arrivals + iconic stamps, GPS ✓
// vs self-declared, with/without memory photos, across three country pages.
const SAMPLE_STAMPS = [
  { id: "sample-fr-cdg", kind: "airport", tier: "page", entity_type: "airport", entity_id: "CDG", name: "Paris (CDG)", city: "Paris", country: "FR", visited_on: "2026-06-14", verified: "gps", photos: [] },
  { id: "sample-fr-eiffel", kind: "attraction", tier: "mark", name: "Eiffel Tower", city: "Paris", region: "Île-de-France", country: "France", visited_on: "2026-06-14", verified: "gps", photos: [{ id: "sp-fr1", photo_url: "https://picsum.photos/seed/gs-paris-1/220/220" }, { id: "sp-fr2", photo_url: "https://picsum.photos/seed/gs-paris-2/220/220" }, { id: "sp-fr3", photo_url: "https://picsum.photos/seed/gs-paris-3/220/220" }, { id: "sp-fr4", photo_url: "https://picsum.photos/seed/gs-paris-4/220/220" }] },
  { id: "sample-fr-arc", kind: "attraction", tier: "mark", name: "Arc de Triomphe", city: "Paris", country: "France", visited_on: "2026-06-15", verified: "self", photos: [] },
  { id: "sample-us-jfk", kind: "airport", tier: "page", entity_type: "airport", entity_id: "JFK", name: "New York (JFK)", city: "New York", country: "US", visited_on: "2026-03-02", verified: "gps", photos: [] },
  { id: "sample-us-liberty", kind: "attraction", tier: "mark", name: "Statue of Liberty", city: "New York", region: "New York", country: "United States", visited_on: "2026-03-02", verified: "gps", photos: [{ id: "sp-us1", photo_url: "https://picsum.photos/seed/gs-ny-1/220/220" }, { id: "sp-us2", photo_url: "https://picsum.photos/seed/gs-ny-2/220/220" }] },
  { id: "sample-us-gc", kind: "attraction", tier: "mark", name: "Grand Canyon West Rim", city: "Peach Springs", region: "Arizona", country: "United States", visited_on: "2026-03-05", verified: "gps", photos: [] },
  { id: "sample-jp-hnd", kind: "airport", tier: "page", entity_type: "airport", entity_id: "HND", name: "Tokyo (HND)", city: "Tokyo", country: "JP", visited_on: "2025-11-20", verified: "gps", photos: [] },
  { id: "sample-jp-fuji", kind: "attraction", tier: "mark", name: "Mount Fuji", city: "Fujinomiya", country: "Japan", visited_on: "2025-11-21", verified: "self", photos: [{ id: "sp-jp1", photo_url: "https://picsum.photos/seed/gs-fuji-1/220/220" }, { id: "sp-jp2", photo_url: "https://picsum.photos/seed/gs-fuji-2/220/220" }, { id: "sp-jp3", photo_url: "https://picsum.photos/seed/gs-fuji-3/220/220" }] },
  { id: "sample-jp-fushimi", kind: "attraction", tier: "mark", name: "Fushimi Inari Shrine", city: "Kyoto", country: "Japan", visited_on: "2025-11-22", verified: "gps", photos: [] },
  // City / place visits (borderless fat-ink stamp)
  { id: "sample-kc", kind: "city", tier: "page", name: "Cracker Barrel", city: "Kansas City", region: "Missouri", country: "United States", visited_on: "2026-05-10", verified: "self", photos: [{ id: "sp-kc1", photo_url: "https://picsum.photos/seed/gs-kc-1/220/220" }] },
  { id: "sample-med", kind: "city", tier: "page", name: "Medellín", city: "Medellín", country: "Colombia", visited_on: "2026-04-02", verified: "self", photos: [] },
];
const SAMPLE_STATS = { countries: 3, verified: 6 };

// "Stamp a place" — a user-initiated (never prompted) stamp for a city or spot
// you visited. Free OSM place search + free-text; date + memory photos. Creates
// a kind:'city' stamp rendered as a borderless fat-ink line.
// How far back a visit can be stamped (founder, 2026-10-14: "all the way back from Jan 1,
// 2026"). The worker holds the same line.
// Five years back (founder, 2026-10-16); the worker holds the same floor (PP_EARLIEST).
const longDay = (d) => new Date(`${d}T00:00:00`).toLocaleDateString("en-US", { month: "long", day: "numeric", year: "numeric" });

// ── Arrange (founder, 2026-10-15): drag stamps into your own order ──────────
// A vertical list of every stamp; hold the handle and drag a row where you want it.
// Saving writes the whole arrangement as one array; the booklet then packs pages
// from it, for you and for everyone you share with.
function ArrangeSheet({ stamps, onClose, onSaved }) {
  const [ids, setIds] = useState(() => stamps.map((s) => s.id));
  const [busy, setBusy] = useState(false);
  const [dragId, setDragId] = useState(null);
  const rowsRef = useRef(null);
  const byId = useMemo(() => Object.fromEntries(stamps.map((s) => [s.id, s])), [stamps]);
  const ROW = 56;
  const onPointerDown = (id) => (e) => {
    e.preventDefault();
    try { e.currentTarget.setPointerCapture(e.pointerId); } catch { /* fine */ }
    setDragId(id);
  };
  const onPointerMove = (e) => {
    if (!dragId || !rowsRef.current) return;
    const rect = rowsRef.current.getBoundingClientRect();
    const target = Math.max(0, Math.min(ids.length - 1, Math.floor((e.clientY - rect.top + rowsRef.current.scrollTop) / ROW)));
    const from = ids.indexOf(dragId);
    if (from === -1 || from === target) return;
    const next = [...ids];
    next.splice(from, 1);
    next.splice(target, 0, dragId);
    setIds(next);
  };
  const save = async () => {
    setBusy(true);
    const { error } = await setBookletOrder({ custom_order: ids });
    setBusy(false);
    if (error) { showToast(error, "error"); return; }
    showToast("Your arrangement is saved", "success");
    onSaved(ids);
  };
  const day = (s) => (s.visited_on ? new Date(s.visited_on + "T00:00:00").toLocaleDateString(undefined, { month: "short", day: "numeric", year: "2-digit" }) : "");
  return (
    <div className="fixed inset-0 z-[9998] flex items-end justify-center" role="dialog" aria-modal="true" aria-label="Arrange your stamps">
      <button aria-label="Close" onClick={onClose} className="absolute inset-0" style={{ background: "rgba(22,17,13,.5)" }} />
      <div className="relative w-full max-w-md rounded-t-3xl px-4 pt-4 pb-6 flex flex-col" style={{ background: IVORY, maxHeight: "86vh" }}>
        <p style={{ fontFamily: SERIF, fontSize: fs(20), color: INK }}>Arrange your stamps</p>
        <p style={{ color: INK3, fontSize: fs(12), lineHeight: 1.4, marginTop: 2 }}>Hold ≡ and drag a stamp where you want it. Top of the list = first page.</p>
        <div ref={rowsRef} onPointerMove={onPointerMove} onPointerUp={() => setDragId(null)} onPointerCancel={() => setDragId(null)}
          className="mt-3 overflow-y-auto rounded-xl" style={{ border: `1px solid ${RULE}`, background: "#fff", flex: 1, touchAction: dragId ? "none" : "pan-y" }}>
          {ids.map((id) => {
            const st = byId[id];
            if (!st) return null;
            return (
              <div key={id} className="flex items-center gap-2.5 px-3" style={{ height: 56, borderTop: "1px solid rgba(22,17,13,.07)", background: dragId === id ? "#EBF3EE" : "transparent" }}>
                <button type="button" aria-label={`Move ${st.name}`} onPointerDown={onPointerDown(id)}
                  className="flex-none text-center" style={{ width: 34, fontSize: fs(17), color: INK3, cursor: "grab", touchAction: "none" }}>≡</button>
                <div className="min-w-0 flex-1">
                  <div className="truncate" style={{ fontSize: fs(13.5), fontWeight: 600, color: INK }}>{st.name}</div>
                  <div className="truncate" style={{ fontFamily: MONO, fontSize: fs(9.5), color: INK3 }}>{[st.city, st.country].filter(Boolean).join(", ")}{day(st) ? ` · ${day(st)}` : ""}</div>
                </div>
              </div>
            );
          })}
        </div>
        <div className="flex gap-2 mt-3">
          <button onClick={onClose} disabled={busy} className="flex-1 rounded-xl py-2.5 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(14) }}>Cancel</button>
          <button onClick={save} disabled={busy} className="flex-1 rounded-xl py-2.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(14) }}>{busy ? "Saving…" : "Save arrangement"}</button>
        </div>
      </div>
    </div>
  );
}

function StampPlaceModal({ onClose, onDone, preset = null, sharedPhotos = null, placeHint = null, queue = null, onSkip = null, look = null }) {
  // No preset → start from where GPS says you are (founder, 2026-10-05:
  // "provide them the city where they currently are"). The city field is
  // filled, not locked — the GPS check at submit is what verifies the stamp.
  // The sensed point is only ever kept to about a city block (3 decimals,
  // the founder's own rough-zone size, 2026-10-10): with no spot picked it
  // becomes the stamp's location — never the exact spot — while staying close
  // enough for the 400 m photo-location proof and Verify I'm here.
  // "Where you are" is a live GPS reading from this app run — never the place
  // you are browsing or an old restored fix (founder, 2026-10-11).
  const { currentGpsLocation, activeLocation, getCurrentLocation } = useLocation();
  const units = useDistanceUnit(activeLocation);
  const rough = (v) => (Number.isFinite(+v) ? Math.round(+v * 1000) / 1000 : null);
  const live = isLiveFix(currentGpsLocation, 60 * 60 * 1000) ? currentGpsLocation : null;
  const sensed = !preset && live?.address?.city ? {
    city: live.address.city,
    country: live.address.country || "",
    lat: rough(live.coordinates?.latitude), lng: rough(live.coordinates?.longitude),
  } : null;
  const [cityQ, setCityQ] = useState(preset?.city || sensed?.city || "");
  const [city, setCity] = useState(preset?.city || sensed?.city || "");
  const [country, setCountry] = useState(preset?.country || sensed?.country || "");
  const [cc, setCc] = useState("");
  const [region, setRegion] = useState(null);
  const [coords, setCoords] = useState(
    Number.isFinite(+preset?.lat) && Number.isFinite(+preset?.lng) ? { lat: +preset.lat, lng: +preset.lng }
    : Number.isFinite(+sensed?.lat) && Number.isFinite(+sensed?.lng) ? { lat: +sensed.lat, lng: +sensed.lng } : null);
  const [venue, setVenue] = useState(preset?.name && preset.name !== preset.city ? preset.name : "");
  // The venue's OWN point and type, for the on-the-spot GPS check — `coords`
  // keeps the city centre when the city was picked first.
  const [venueSpot, setVenueSpot] = useState(Number.isFinite(+preset?.lat) && Number.isFinite(+preset?.lng) ? { lat: +preset.lat, lng: +preset.lng, category: null } : null);
  // The place's own name in its own alphabet ("東京都" beside "Tokyo"), when a search or the
  // photo's location gave one (founder, 2026-10-14).
  const [cityLocal, setCityLocal] = useState(null);
  const [venueLocal, setVenueLocal] = useState(null);
  const [dateVal, setDateVal] = useState(preset?.visited_on || localISODate());
  // The date fills in from the photos (founder, 2026-10-14): the earliest day a picked photo
  // was taken, until the date is set by hand. A photo with no date (a screenshot, one saved
  // from a chat) or a future one (a camera clock off) leaves it as it was.
  const [dateFromPhoto, setDateFromPhoto] = useState(false);
  const dateByHand = useRef(!!preset?.visited_on);
  const fromPhoto = useRef(false);
  // Where the photo was taken: { loading, at } while the worker answers, then { at, options }.
  // The stamp then sits where the photo was taken, to about a city block (3 decimals): close
  // enough for its location to prove the visit, never the exact spot. A preset place (a tag
  // to prove) or one typed in is already known, so a photo only dates and proves it.
  const [located, setLocated] = useState(null);
  const [choice, setChoice] = useState(null);
  const [searchOpen, setSearchOpen] = useState(false);
  const [photoNote, setPhotoNote] = useState(null);
  const [results, setResults] = useState(null);
  const [searchFor, setSearchFor] = useState(null);
  const [searching, setSearching] = useState(false);
  const [photos, setPhotos] = useState([]);
  const [busy, setBusy] = useState(false);
  // What Stamping… is doing right now ("Sending photo 2 of 3…"), under the buttons.
  const [busyMsg, setBusyMsg] = useState(null);
  const fileRef = useRef(null);

  // "Stamp where I am" with no reading yet (founder, 2026-12-28: her brother in Japan opened this and "there
  // were nothing popping out"): ask the phone once on open, so the city it is in can be offered at the top.
  const [sensing, setSensing] = useState(false);
  useEffect(() => {
    if (preset || sharedPhotos?.length || sensed || typeof getCurrentLocation !== "function") return undefined;
    let off = false;
    setSensing(true);
    Promise.resolve().then(() => getCurrentLocation()).catch(() => null).finally(() => { if (!off) setSensing(false); });
    return () => { off = true; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  // When the reading arrives and nothing was typed, the form takes it.
  useEffect(() => {
    if (!sensed?.city || city || cityQ) return;
    setCity(sensed.city); setCityQ(sensed.city); setCountry(sensed.country || "");
    if (Number.isFinite(+sensed.lat) && Number.isFinite(+sensed.lng)) setCoords({ lat: +sensed.lat, lng: +sensed.lng });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [sensed?.city, sensed?.lat, sensed?.lng]);
  // The city itself, stamped where the phone is (founder, 2026-12-28: "I like that we allow people to stamp
  // where they are"). No spot and no photo: one fresh reading, in or near the city the phone was sensed in,
  // is the proof. Once a day per city (the stamp's id carries the date; three days later is a new stamp);
  // the worker draws its ink, never the one this city or the last stamp had.
  const CITY_HERE_M = 25000;
  const stampHere = async () => {
    if (!sensed?.city || busy) return;
    setBusy(true); setBusyMsg("Checking your GPS…");
    const fix = await getStampFix().catch(() => null);
    const near = fix && Number.isFinite(+sensed.lat) && Number.isFinite(+sensed.lng)
      && metersBetween(fix.lat, fix.lng, +sensed.lat, +sensed.lng) <= CITY_HERE_M + Math.min(fix.acc ?? 0, 100);
    if (!near) {
      setBusy(false); setBusyMsg(null);
      showToast(fix ? "Your phone has moved since we found this city. Close this and tap Stamp where I am again." : "We couldn’t read your location. Turn on location for GlobeSkimmers and try again.", "error");
      return;
    }
    const sl = (t) => String(t || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
    const day = localISODate();
    setBusyMsg("Placing your stamp…");
    const { data, error } = await addStamp({
      kind: "city", entity_type: "visit", entity_id: `visit:${sl(sensed.city)}::${day}`,
      name: sensed.city, city: sensed.city, region: null, country: sensed.country || null,
      lat: +sensed.lat, lng: +sensed.lng, visited_on: day, local_hour: new Date().getHours(), verified: "gps",
    });
    setBusy(false); setBusyMsg(null);
    if (error || !data?.id) { showToast(error || "Could not add stamp", "error"); return; }
    showToast(data.updated ? `${sensed.city} is already in your passport for today` : `✓ I was here: ${sensed.city} 🛂`, "success");
    onDone({ ...data, kind: "city", entity_type: "visit", entity_id: `visit:${sl(sensed.city)}::${day}`, meta: data.ink ? { ink: data.ink } : undefined,
      name: sensed.city, city: sensed.city, country: sensed.country || null, visited_on: day });
  };

  const runSearch = async (which) => {
    const q = which === "city" ? cityQ : venue;
    if (!q || q.trim().length < 2) return;
    setSearching(true); setSearchFor(which); setResults(null);
    // A city can be anywhere you've been, so its search doesn't lean toward where you are
    // (from Lisbon, "Paris" listed a farm in Portugal first). A spot leans toward the city.
    const res = await placeSearch(q, which === "city" ? null : coords);
    setResults(res); setSearching(false);
  };
  const pick = (r) => {
    setChoice(null); setRegion(null);
    if (searchFor === "city") { setCity(r.city || r.name); setCityQ(r.city || r.name); setCityLocal(r.local || null); setCountry(r.country || ""); setCc(r.cc || ""); setCoords({ lat: r.lat, lng: r.lng }); }
    else {
      setVenue(r.name); setVenueLocal(r.local || null);
      const at = Number.isFinite(+r.lat) && Number.isFinite(+r.lng) ? { lat: +r.lat, lng: +r.lng } : null;
      if (at) setVenueSpot({ ...at, category: r.category || r.type || null });
      // A spot over 50 km from the city in the box brings its own city and country: a past
      // trip picked with today's city still filled in stamped the Eiffel Tower in Lisboa.
      const far = !!at && !!coords && metersBetween(coords.lat, coords.lng, at.lat, at.lng) > 50000;
      if (!city || far) { setCity(r.city || ""); setCityQ(r.city || ""); setCityLocal(null); }
      if (!country || far) setCountry(r.country || "");
      if (!cc || far) setCc(r.cc || "");
      if (at && (!coords || far)) setCoords(at);
    }
    setResults(null); setSearchFor(null);
  };
  const choose = (o, at) => {
    setChoice(o.key); setSearchOpen(false); setResults(null); setSearchFor(null);
    setCoords(at);
    setVenue(o.kind === "place" ? o.name : ""); setVenueLocal(o.kind === "place" ? o.local : null);
    setVenueSpot(o.kind === "place" ? { ...at, category: null } : null);
    setCity(o.city); setCityQ(o.city); setCityLocal(o.kind === "city" ? o.local : null);
    setCountry(o.country); setCc(o.cc); setRegion(o.region);
  };
  // One photo does the sensing (founder, 2026-10-14 evening: "it should only be one photo"):
  // the FIRST, and only while no place is set. Later photos are memories and extra proof,
  // never a new lookup. And the sensing takes a visible beat (founder: "I think you need time
  // after I upload it to sense it"): "Reading your photo…" holds at least SENSE_MS before the
  // answer appears, plus however long the lookup really takes.
  const SENSE_MS = 1300;
  const senseSeq = useRef(0);
  const onPickPhotos = (e) => {
    const f = [...(e.target.files || [])];
    e.target.value = "";
    addPhotos(f);
  };
  // The phone's own picker keeps the location tag (2026-11-21); one photo first (it senses the
  // place), several once the place is set. The web input stays the fallback.
  const pickPhotos = async () => {
    if (!canPickNative()) { fileRef.current?.click(); return; }
    const got = await pickPhotosNative(photos.length > 0 ? 10 : 1);
    if (got && got.files.length) addPhotos(got.files);
  };
  const addPhotos = (f) => {
    if (!f.length) return;
    const senseThis = photos.length === 0 && !preset && !located &&
      !venue.trim() && !((city || cityQ).trim() && (city || cityQ).trim() !== (sensed?.city || ""));
    setPhotos((p) => [...p, ...f].slice(0, 4));
    const seq = ++senseSeq.current;
    const live = () => senseSeq.current === seq; // the photo wasn't removed meanwhile
    if (senseThis) { setPhotoNote(null); setLocated({ loading: true, at: null }); }
    const t0 = Date.now();
    const settle = () => new Promise((r) => setTimeout(r, Math.max(0, (senseThis ? SENSE_MS : 0) - (Date.now() - t0))));
    Promise.all(f.map((x) => (x.gsExif ? Promise.resolve(x.gsExif) : readPhotoExif(x).catch(() => null)))).then(async (all) => {
      if (!senseThis) setPhotoNote(null);
      const today = localISODate();
      const days = all.map((x) => String(x?.taken_at || "").slice(0, 10)).filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d) && d <= today).sort();
      const inRange = days.filter((d) => d >= STAMP_EARLIEST);
      // Photos from before stamps reach back can't date or prove a visit.
      if (days.length && !inRange.length) {
        await settle();
        if (!live()) return;
        if (senseThis) setLocated(null);
        setPhotoNote(`This photo is from ${longDay(days[0])}. Stamps go back to ${longDay(STAMP_EARLIEST)}.`);
        return;
      }
      if (inRange.length && !dateByHand.current) {
        setDateVal((cur) => (fromPhoto.current && cur < inRange[0] ? cur : inRange[0]));
        fromPhoto.current = true;
        setDateFromPhoto(true);
      }
      if (!senseThis) return;
      const tagged = all.find((x) => Number.isFinite(x?.lat) && Number.isFinite(x?.lng) && !(x.lat === 0 && x.lng === 0));
      if (!tagged) {
        await settle();
        if (live()) { setLocated(null); setPhotoNote("This photo has no location. Search for the place below, and we’ll look for it in the picture."); }
        return;
      }
      const at = { lat: Math.round(tagged.lat * 1000) / 1000, lng: Math.round(tagged.lng * 1000) / 1000 };
      if (live()) setLocated({ loading: true, at });
      // A slow connection gets told (founder: "they should know that it's taking two or
      // three seconds"): past 4 s the card says it's still looking; past 10 s it stops and
      // offers the search instead of holding the form (the network call alone would wait 25 s).
      const slowTimer = setTimeout(() => { if (live()) setLocated((l) => (l?.loading ? { ...l, slow: true } : l)); }, 4000);
      // The photo sorter already looked this photo up (PhotoSorter): its answer, once.
      const hint = hintRef.current;
      hintRef.current = null;
      const data = await Promise.race([hint ? Promise.resolve(hint) : photoPlace(at.lat, at.lng), new Promise((r) => setTimeout(() => r("slow"), 10000))]);
      clearTimeout(slowTimer);
      await settle();
      if (!live()) return;
      if (data === "slow") { setLocated(null); setPhotoNote("The lookup is slow right now — search for the place below. Your photo still proves the visit."); return; }
      const options = photoOptions(data);
      if (!options.length) { setLocated(null); setPhotoNote("We couldn’t name where this photo was taken. Search for the place below."); return; }
      setLocated({ at, options });
      choose(options[0], at);
    });
  };
  // Photos from the photo sorter (Upload photos, or shared from the phone's gallery) arrive
  // already picked, and the first one senses the place as a picked one would. A place with more
  // than 4 keeps the first 4 here, the page's print; the rest join the stamp's album.
  const hintRef = useRef(placeHint);
  const extraRef = useRef([]);
  const sharedTaken = useRef(false);
  useEffect(() => {
    if (sharedTaken.current || !sharedPhotos?.length) return;
    sharedTaken.current = true;
    extraRef.current = sharedPhotos.slice(4);
    addPhotos(sharedPhotos.slice(0, 4));
  }, [sharedPhotos]);
  const submit = async () => {
    const cityName = (city || cityQ).trim();
    // The sensed spot and country belong to where you are: they anchor the
    // stamp only while the city still names that place (accents, case and a
    // ", Country" tail don't count as a change). A city typed in elsewhere
    // keeps no anchor, so a photo taken here can't prove it.
    const sameCity = (x, y) => { const n = (t) => String(t || "").normalize("NFD").replace(/[̀-ͯ]/g, "").split(",")[0].trim().toLowerCase(); return !!n(x) && n(x) === n(y); };
    const sensedOnly = !!sensed && !!coords && coords.lat === sensed.lat && coords.lng === sensed.lng;
    const dropSensed = sensedOnly && !sameCity(cityName, sensed.city);
    if (!cityName) { showToast("Add a city first", "error"); return; }
    if (!/^\d{4}-\d{2}-\d{2}$/.test(dateVal) || dateVal < STAMP_EARLIEST) { showToast("Stamps go back to January 1, 2020", "error"); return; }
    if (dateVal > localISODate()) { showToast("That date hasn’t happened yet", "error"); return; }
    setBusy(true); setBusyMsg(null);
    // No stamp without proof (founder, 2026-10-03): being there now (GPS at the
    // picked venue, today), or a photo taken there. Nothing is created unproven.
    const sl = (s) => String(s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
    const entity_id = `visit:${sl(cityName)}:${sl(venue)}:${dateVal}`;
    // Verify on the spot (founder, 2026-09-28: the Georgia Aquarium stamp got no
    // ✓ — this form never checked GPS). Only for a visit dated today, with a
    // picked venue: one fix, within that venue's stamp radius → 'gps' (the
    // worker still cross-checks the country and travel speed). A backfilled
    // past trip stays self-declared; a photo is its memory.
    let verified = "self";
    const spot = venueSpot || null;
    if (spot && dateVal === localISODate()) {
      // The native GPS, best of 2–3 readings (founder, 2026-10-10). Visits have
      // no map on the worker, so the phone measures, with the same accuracy
      // allowance the worker gives (capped at 100 m).
      setBusyMsg("Checking your GPS…");
      const fix = await getStampFix().catch(() => null);
      if (fix && metersBetween(fix.lat, fix.lng, spot.lat, spot.lng) <= stampRadiusFor({ name: venue, category: spot.category }) + Math.min(fix.acc ?? 0, 100)) verified = "gps";
    }
    if (verified !== "gps" && photos.length === 0) {
      setBusy(false);
      showToast("Stamps need proof — add a photo you took there (with its location on), or stamp it while you're there", "error");
      return;
    }
    // Each photo's own location tag and time, read before resizing strips them. Photos all
    // dated before stamps reach back prove nothing, so nothing is created.
    const sending = [...photos, ...extraRef.current];
    // A clip's poster carries the clip's own location and date (gsExif, 2026-11-03); a photo is read.
    const exifs = await Promise.all(sending.map((f) => (f.gsExif ? Promise.resolve(f.gsExif) : readPhotoExif(f).catch(() => null))));
    const photoDays = exifs.map((x) => String(x?.taken_at || "").slice(0, 10)).filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d));
    if (verified !== "gps" && photoDays.length === sending.length && photoDays.every((d) => d < STAMP_EARLIEST)) {
      setBusy(false);
      showToast("Those photos are from before 2020. Stamps go back to January 1, 2020.", "error");
      return;
    }
    setBusyMsg("Placing your stamp…");
    const { data, error } = await addStamp({
      kind: "city", entity_type: "visit", entity_id,
      name: venue.trim() || cityName, city: cityName, region: region || null,
      country: (dropSensed && country === sensed.country ? null : country) || null, cc: cc || undefined,
      lat: spot?.lat ?? (dropSensed ? null : coords?.lat) ?? null, lng: spot?.lng ?? (dropSensed ? null : coords?.lng) ?? null,
      visited_on: dateVal, local_hour: new Date().getHours(), verified,
      local_name: (venue.trim() ? venueLocal : cityLocal) || undefined,
      // Photos attached → the photo path too, so a GPS claim the worker
      // distrusts (a VPN, a travel eSIM) still gets its photos tried as proof.
      ...(verified !== "gps" || photos.length ? { await_proof: true } : {}),
    });
    if (error || !data?.id) { setBusy(false); showToast(error || "Could not add stamp", "error"); return; }
    if (data.private) showToast("This may be a sensitive place ❤️ — the stamp starts private. Share it from the stamp anytime.", "success");
    let proof = null;
    for (let i = 0; i < sending.length; i++) {
      // Say which photo is traveling (founder, 2026-10-14: "how much time do you need to
      // send the photo?" — this is where the photo really goes, 1–3 s each, so narrate it).
      setBusyMsg(sending.length > 1 ? `Sending photo ${i + 1} of ${sending.length}…` : "Sending your photo — checking it proves the visit…");
      try {
        let up;
        if (sending[i].gsClip) {
          // A clip (2026-11-03): its poster is the proof photo, then the clip itself follows.
          up = await uploadStampClip({ stamp_id: data.id, file: sending[i].gsClip.file, exif: exifs[i], filter: sending[i].gsClip.filter, marks: sending[i].gsClip.marks, visited_on: dateVal });
        } else {
          const plain = await resizePhoto(sending[i]);
          const image = look && !isPlain(look) ? await renderLook(plain, look) : plain;   // Upload photos' chosen look
          up = await uploadStampPhoto({ stamp_id: data.id, image, visited_on: dateVal, exif: exifs[i] });
        }
        if (up?.data?.proof && !proof) proof = up.data.proof;
      } catch { /* skip a bad photo */ }
    }
    // A photo-path stamp that no photo proved is removed — unless it was an
    // existing (grandfathered) stamp being re-stamped, which stays as it was.
    if (data.verified !== "gps" && !proof && data.created) {
      await deleteStamp(data.id).catch(() => {});
      setBusy(false);
      showToast("We couldn't confirm this place from those photos — use one you took there, with its location on", "error");
      return;
    }
    setBusy(false); showToast(data.verified === "gps" ? "✓ Verified — place stamped 🛂" : (proofToast(proof) || "Place stamped 🛂"), "success");
    // The stamp as made, for the stamp-earned sheet (2026-10-19): the worker's row plus what the form knew.
    onDone({ ...data, kind: "city", entity_type: "visit", entity_id, meta: data.ink ? { ink: data.ink } : undefined,
      name: venue.trim() || cityName, city: cityName, country: country || null, visited_on: dateVal });
  };

  const inputStyle = { width: "100%", border: `1px solid ${RULE}`, borderRadius: 12, padding: "10px 12px", fontSize: fs(14), color: INK, fontFamily: SANS, background: "#fff" };
  const labelStyle = { fontFamily: MONO, fontSize: fs(10), letterSpacing: ".08em", textTransform: "uppercase", color: INK3, display: "block", marginTop: 14 };
  // While the photo is being read, the form holds its breath: no search fields, no "+".
  const showFields = searchOpen || (!located?.options && !located?.loading);
  return (
    <div onClick={onClose} className="fixed inset-0 z-[9998] flex items-start justify-center p-4 overflow-y-auto" style={{ background: "rgba(22,17,13,.55)", backdropFilter: "blur(3px)" }}>
      <div onClick={(e) => e.stopPropagation()} className="w-full bg-white" style={{ maxWidth: 400, marginTop: 28, marginBottom: 40, borderRadius: 22, padding: 20, boxShadow: SHADOW_CARD_SOFT }}>
        {queue && (
          <div className="flex items-center justify-between" style={{ marginBottom: 2 }}>
            <span style={{ fontFamily: MONO, fontSize: fs(10.5), letterSpacing: ".08em", textTransform: "uppercase", color: INK3 }}>Place {queue.at} of {queue.of}</span>
            {onSkip && <button type="button" onClick={onSkip} disabled={busy} style={{ fontSize: fs(13), fontWeight: 600, color: INK2 }}>{queue.at < queue.of ? "Skip" : "Skip this one"}</button>}
          </div>
        )}
        <p style={{ fontFamily: SERIF, fontSize: fs(24), color: INK }}>Stamp a place</p>
        <p style={{ color: INK3, fontSize: fs(12.5), lineHeight: 1.4, marginTop: 2 }}>A quick ink stamp for a city or spot you visited — with your own photos.</p>

        {/* Where you are, first (founder, 2026-12-28): the city the phone is in, one tap, proven by its location. */}
        {!preset && !queue && photos.length === 0 && sensed?.city ? (
          <div className="rounded-2xl mt-4" style={{ padding: 14, border: `1.5px solid ${TEAL_DEEP}`, background: "#F1F8F6" }}>
            <span style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".08em", textTransform: "uppercase", color: TEAL_DEEP, display: "block" }}>You are in</span>
            <span style={{ display: "block", fontFamily: SERIF, fontSize: fs(22), color: INK, lineHeight: 1.15, marginTop: 2 }}>{sensed.city}{sensed.country ? `, ${sensed.country}` : ""}</span>
            <span style={{ display: "block", fontSize: fs(12), color: INK2, marginTop: 4, lineHeight: 1.35 }}>Your phone’s location is the proof. A plain ink stamp with today’s date: “I was here!”</span>
            <button type="button" onClick={stampHere} disabled={busy} className="w-full rounded-xl font-semibold" style={{ marginTop: 10, minHeight: 46, background: TEAL_DEEP, color: "#fff", fontSize: fs(15), opacity: busy ? 0.6 : 1 }}>
              {busy ? "Stamping…" : `Stamp ${sensed.city}`}
            </button>
          </div>
        ) : !preset && !queue && photos.length === 0 && sensing ? (
          <p role="status" style={{ color: INK3, fontSize: fs(12.5), marginTop: 12 }}>Finding where you are…</p>
        ) : null}
        {!preset && !queue && photos.length === 0 && sensed?.city ? (
          <p style={{ ...labelStyle, marginTop: 18 }}>Or a place from a trip</p>
        ) : null}

        {/* Photo first (founder, 2026-10-14): a photo from the trip says where and when. */}
        {photos.length === 0 ? (
          <button type="button" onClick={pickPhotos} className="w-full text-left flex items-center gap-3 rounded-2xl mt-4"
            style={{ padding: 14, border: `1.5px dashed ${RULE}`, background: IVORY_2 }}>
            <span aria-hidden="true" style={{ width: 44, height: 44, borderRadius: 12, background: "#fff", display: "grid", placeItems: "center", flexShrink: 0 }}><Camera size={20} color={STAMP} /></span>
            <span>
              <span style={{ display: "block", fontSize: fs(15), fontWeight: 700, color: INK }}>Add a photo from the trip</span>
              <span style={{ display: "block", fontSize: fs(12), color: INK3, marginTop: 2, lineHeight: 1.35 }}>One photo is enough — we’ll find where and when it was taken, and it proves your visit.</span>
            </span>
          </button>
        ) : (
          <>
            <label style={labelStyle}>{photos.length === 1 ? "Your photo" : "Your photos (up to 4)"}</label>
            <div className="flex gap-2 mt-1 flex-wrap items-center">
              {photos.map((f, i) => (
                <div key={i} className="relative">
                  <img src={URL.createObjectURL(f)} alt="" style={{ width: 56, height: 56, objectFit: "cover", borderRadius: 10, border: `1px solid ${RULE}` }} />
                  <button onClick={() => {
                    const next = photos.filter((_, j) => j !== i);
                    setPhotos(next);
                    // The last photo gone → the sensing starts over with the next one.
                    if (!next.length) { senseSeq.current += 1; setLocated(null); setChoice(null); setPhotoNote(null); }
                  }} aria-label="Remove photo" className="absolute -top-1.5 -right-1.5 w-5 h-5 rounded-full flex items-center justify-center" style={{ background: "rgba(0,0,0,.7)" }}><X size={11} color="#fff" strokeWidth={2.5} /></button>
                </div>
              ))}
              {photos.length < 4 && !located?.loading && (
                <button onClick={pickPhotos} aria-label="Add another photo" className="rounded-xl flex items-center justify-center" style={{ width: 56, height: 56, border: `1px dashed ${RULE}`, background: IVORY_2 }}><Plus size={18} color={INK3} /></button>
              )}
            </div>
            {extraRef.current.length > 0 && (
              <p style={{ color: INK3, fontSize: fs(12), marginTop: 6 }}>+{extraRef.current.length} more from here go in the stamp’s album.</p>
            )}
          </>
        )}
        {/* The first pick takes ONE photo (the sensing photo); more can join after. */}
        <input ref={fileRef} type="file" accept="image/*" multiple={photos.length > 0} className="hidden" onChange={onPickPhotos} />
        {photoNote ? <p style={{ color: INK2, fontSize: fs(12.5), lineHeight: 1.4, marginTop: 8 }}>{photoNote}</p> : null}
        {located?.loading ? (
          <div role="status" className="flex items-center gap-2.5 rounded-xl" style={{ marginTop: 10, padding: "10px 12px", background: IVORY_2, border: `1px solid ${RULE}` }}>
            <Loader2 size={16} color={STAMP} strokeWidth={2.2} className="animate-spin" aria-hidden="true" />
            <span style={{ fontSize: fs(13), color: INK2, lineHeight: 1.35 }}>
              {located.slow ? "Still looking — a slow connection can take a few extra seconds…" : "Reading your photo — finding where and when it was taken…"}
            </span>
          </div>
        ) : null}

        {located?.options && !searchOpen ? (
          <>
            <label style={labelStyle}>Where was this?</label>
            <div role="radiogroup" aria-label="Where was this photo taken?" className="mt-1 rounded-xl overflow-hidden" style={{ border: `1px solid ${RULE}` }}>
              {located.options.map((o, i) => {
                const on = choice === o.key;
                const away = o.kind === "place" && Number.isFinite(o.meters) ? ` · ${units.formatDistance(o.meters / 1609.34)} away` : "";
                // A baby stamp beside a choice that has a drawn one (founder, 2026-12-30: "a very very baby mini stamp
                // next to the name of the place"). The drawing is looked up by the place's own row, or by the city's
                // name; a choice with no drawing shows none (the image hides itself when there is no file).
                let mini = null;
                try { mini = stampArtUrl(o.name, { entityId: o.kind === "place" ? o.key.slice(2) : undefined, country: o.country, city: o.city, region: o.region }); } catch { mini = null; }
                return (
                  <button key={o.key} type="button" role="radio" aria-checked={on} onClick={() => choose(o, located.at)}
                    className="w-full text-left flex items-center gap-3" style={{ padding: "10px 12px", borderTop: i ? `1px solid ${RULE}` : "none", background: on ? IVORY_2 : "#fff" }}>
                    <span aria-hidden="true" style={{ width: 18, height: 18, borderRadius: 999, border: `2px solid ${on ? STAMP : RULE}`, display: "grid", placeItems: "center", flexShrink: 0 }}>
                      {on ? <span style={{ width: 8, height: 8, borderRadius: 999, background: STAMP }} /> : null}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span style={{ display: "block", fontSize: fs(14), color: INK, fontWeight: 600 }}>
                        {o.name}{o.local ? <span style={{ fontWeight: 400, color: INK2, marginLeft: 6 }}>{o.local}</span> : null}
                      </span>
                      <span className="truncate" style={{ display: "block", fontSize: fs(11.5), color: INK3 }}>{o.sub}{away}</span>
                    </span>
                    {mini ? <img src={mini} alt="" aria-hidden="true" loading="lazy" onError={(e) => { e.currentTarget.style.display = "none"; }}
                      style={{ width: 44, height: 44, objectFit: "contain", flexShrink: 0, transform: "rotate(-5deg)" }} /> : null}
                  </button>
                );
              })}
            </div>
            <button type="button" onClick={() => setSearchOpen(true)} style={{ marginTop: 6, padding: "6px 0", fontSize: fs(12.5), fontWeight: 600, color: TEAL_DEEP, background: "none", border: 0 }}>Somewhere else? Search instead</button>
          </>
        ) : null}

        {showFields ? (
          <>
            {photos.length === 0 ? <p style={{ ...labelStyle, marginTop: 18 }}>Or search for the place</p> : null}
            <label style={labelStyle}>City</label>
            <div className="flex gap-2 mt-1">
              <input value={cityQ} onChange={(e) => { setCityQ(e.target.value); setCity(e.target.value); setCityLocal(null); setRegion(null); setChoice(null); }} placeholder="e.g. Medellín, Colombia" style={inputStyle} />
              <button onClick={() => runSearch("city")} disabled={searching} className="shrink-0 rounded-xl px-3 font-semibold" style={{ background: IVORY_2, color: INK2, fontSize: fs(12.5) }}>Search</button>
            </div>

            <label style={labelStyle}>Spot / place (optional)</label>
            <div className="flex gap-2 mt-1">
              <input value={venue} onChange={(e) => { setVenue(e.target.value); setVenueLocal(null); setChoice(null); }} placeholder="e.g. Cracker Barrel" style={inputStyle} />
              <button onClick={() => runSearch("venue")} disabled={searching} className="shrink-0 rounded-xl px-3 font-semibold" style={{ background: IVORY_2, color: INK2, fontSize: fs(12.5) }}>Search</button>
            </div>

            {searching && <p style={{ color: INK3, fontSize: fs(12), marginTop: 8 }}>Searching…</p>}
            {results && (
              <div className="mt-2 rounded-xl overflow-hidden" style={{ border: `1px solid ${RULE}` }}>
                {results.length === 0 ? (
                  <p style={{ color: INK3, fontSize: fs(12.5), padding: 10 }}>No matches — just type it above and tap Stamp it.</p>
                ) : results.map((r, i) => {
                  // The baby stamp beside a result that has a drawn stamp (founder, 2026-12-30), as in the photo's
                  // choices above; a result with no drawing shows none.
                  let mini = null;
                  try { mini = stampArtUrl(r.name, { country: r.country, city: r.city, region: r.region }); } catch { mini = null; }
                  return (
                    <button key={i} onClick={() => pick(r)} className="w-full text-left flex items-center gap-3" style={{ padding: "9px 12px", borderTop: i ? `1px solid ${RULE}` : "none", background: "#fff" }}>
                      <span className="min-w-0 flex-1">
                        <span style={{ display: "block", fontSize: fs(13.5), color: INK, fontFamily: SANS, fontWeight: 600 }}>
                          {r.name}{r.local ? <span style={{ fontWeight: 400, color: INK2, marginLeft: 6 }}>{r.local}</span> : null}
                        </span>
                        <span className="truncate" style={{ display: "block", fontSize: fs(11), color: INK3 }}>{r.display}</span>
                      </span>
                      {mini ? <img src={mini} alt="" aria-hidden="true" loading="lazy" onError={(e) => { e.currentTarget.style.display = "none"; }}
                        style={{ width: 40, height: 40, objectFit: "contain", flexShrink: 0, transform: "rotate(-5deg)" }} /> : null}
                    </button>
                  );
                })}
              </div>
            )}
          </>
        ) : null}

        <label style={labelStyle}>Date</label>
        <input type="date" value={dateVal} min={STAMP_EARLIEST} max={localISODate()} style={{ ...inputStyle, marginTop: 4 }}
          onChange={(e) => { dateByHand.current = true; fromPhoto.current = false; setDateFromPhoto(false); setDateVal(e.target.value); }} />
        {dateFromPhoto ? <p style={{ color: INK3, fontSize: fs(12), lineHeight: 1.4, margin: "4px 0 0" }}>From your photo. Change it if that’s not the day you went.</p> : null}
        {photos.length === 0 ? (
          <p style={{ color: INK3, fontSize: fs(11.5), lineHeight: 1.45, marginTop: 8 }}>
            Stamping today, at a spot? Search for it above: your GPS is the proof. Stamps go back to January 1, 2020.
          </p>
        ) : null}

        <div className="flex gap-2 mt-5">
          <button onClick={onClose} disabled={busy} className="flex-1 rounded-xl py-2.5 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(14) }}>Cancel</button>
          <button onClick={submit} disabled={busy || !!located?.loading} className="flex-1 rounded-xl py-2.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(14), opacity: located?.loading ? 0.6 : 1 }}>{busy ? "Stamping…" : "Stamp it"}</button>
        </div>
        {busy && busyMsg ? <p role="status" style={{ color: INK2, fontSize: fs(12), textAlign: "center", marginTop: 8 }}>{busyMsg}</p> : null}
        <p style={{ color: INK3, fontSize: fs(10), textAlign: "center", marginTop: 10 }}>Place names © OpenStreetMap contributors</p>
      </div>
    </div>
  );
}

// Error boundary — never white-screen the passport; show what went wrong.
class PassportBoundary extends React.Component {
  constructor(p) { super(p); this.state = { err: null }; }
  static getDerivedStateFromError(err) { return { err }; }
  componentDidCatch(err, info) { try { console.error("Passport crash:", err, info); } catch { /* ignore */ } }
  render() {
    if (this.state.err) {
      const dev = (() => { try { return !!import.meta.env.DEV; } catch { return false; } })();
      return (
        <div style={{ minHeight: "100vh", background: IVORY, padding: 24, fontFamily: SERIF, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", textAlign: "center" }}>
          <div style={{ fontSize: 44 }}>🛂</div>
          <p style={{ fontSize: 22, color: STAMP, marginTop: 8 }}>Your passport didn’t open</p>
          <p style={{ fontSize: 15, color: INK3, marginTop: 8, maxWidth: 320, lineHeight: 1.5 }}>Something hiccuped while loading your stamps. Your collection is safe — give it another try.</p>
          <div className="flex gap-3" style={{ marginTop: 18 }}>
            <button onClick={() => this.setState({ err: null })} className="rounded-xl px-5 py-2 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: 14 }}>Try again</button>
            <button onClick={() => { try { window.location.assign(createPageUrl("Home")); } catch { /* ignore */ } }} className="rounded-xl px-5 py-2 font-semibold" style={{ background: "transparent", color: INK, border: `1.5px solid ${INK3}`, fontSize: 14 }}>Back to Home</button>
          </div>
          {dev && (
            <div style={{ marginTop: 22, textAlign: "left", maxWidth: 520, fontFamily: MONO }}>
              <p style={{ fontSize: 13, color: INK, fontWeight: 700, whiteSpace: "pre-wrap", lineHeight: 1.4 }}>{String(this.state.err?.name || "Error")}: {String(this.state.err?.message || "(no message)")}</p>
              <p style={{ fontSize: 10.5, color: INK3, marginTop: 8, whiteSpace: "pre-wrap", lineHeight: 1.5 }}>{String(this.state.err?.stack || "")}</p>
            </div>
          )}
        </div>
      );
    }
    return this.props.children;
  }
}

// embedded (2026-10-25): inside Home's Virtual Passport tab — no Back button. A swipe inside the book is
// the book's (2026-10-26); outside it, Home's tabs change.
export default function PassportPage({ embedded = false } = {}) { return <PassportBoundary><PassportInner embedded={embedded} /></PassportBoundary>; }

function PassportInner({ embedded = false }) {
  const navigate = useNavigate();
  const isTablet = useIsTablet();
  const colWrap = isTablet ? "max-w-[820px]" : "max-w-md";
  const { isAuthenticated, profile, user, socialTier, socialTierReady } = useAuth();
  // City boards are for adults whose age is known, as everywhere else.
  const boardsOk = socialTierReady && String(socialTier || "") !== "blocked";   // minors read boards (2026-10-16)
  const isDev = isAdminEmail(user?.email); // sample-passport preview is admin-only
  const [loading, setLoading] = useState(true);
  const [stamps, setStamps] = useState([]);
  const [stats, setStats] = useState({});
  const [tags, setTags] = useState([]);
  const [lightbox, setLightbox] = useState(null); // { photos:[{src}], index, title, credit } — the shared PhotoLightbox (swipe, ×)
  const [booklet, setBooklet] = useState(null); // { order, seed, custom, default_tier } — the page order (tiers, 2026-10-15)

  const [claim, setClaim] = useState(null); // { token, tag } from a shared invite link

  // "See a sample passport" preview — sample stamps, view-only, never saved.
  const [preview, setPreview] = useState(false);
  // Collectible stamps placed in this passport (City Boards, 2026-10-28), and the owner's open one.
  const [collectibles, setCollectibles] = useState([]);
  const [founding, setFounding] = useState(null);   // the owner's standing toward the Founding stamp (2026-12-16)
  const [colOpen, setColOpen] = useState(null);
  // Stamp with a friend (2026-11-26): the collectible earned when a friend you invited makes a first
  // stamp, or when you were that friend. Shown once, the first time the passport opens after it lands.
  const [friendReward, setFriendReward] = useState(null);
  useEffect(() => {
    let gone = false;
    (async () => {
      try {
        const r = await listCollectibles();
        if (gone || r.error || r.unavailable) return;
        const mine = (r.items || []).find((i) => i.source === "friend");
        if (!mine) return;
        let seen = [];
        try { seen = JSON.parse(localStorage.getItem("gs_cb_seen") || "[]"); } catch { seen = []; }
        if (seen.includes(mine.id)) return;
        try { localStorage.setItem("gs_cb_seen", JSON.stringify([...seen, mine.id].slice(-20))); } catch { /* shown anyway */ }
        setFriendReward(mine);
      } catch { /* the passport itself is the news */ }
    })();
    return () => { gone = true; };
  }, []);

  // Read-only friend view: a shared link (globeskimmers://passport/view?u=slug)
  // drops the slug in sessionStorage; web can pass ?view_slug=. When set, we load
  // that PUBLIC passport read-only (no owner actions).
  const [viewSlug] = useState(() => {
    try { return sessionStorage.getItem("pp_view_slug") || new URLSearchParams(window.location.search).get("view_slug") || null; }
    catch { return null; }
  });
  // The admin view (2026-11-08): /Passport?view_uid=<id>&admin=1 from a member's Traveler page opens
  // their book at the owner's level; the worker answers private to anyone who is not an admin.
  const [viewUid] = useState(() => {
    try { const p = new URLSearchParams(window.location.search); return p.get("admin") === "1" ? p.get("view_uid") : null; } catch { return null; }
  });
  const [adminView, setAdminView] = useState(false);
  const [adminSlug, setAdminSlug] = useState(null);
  const readOnly = !!viewSlug || !!viewUid;
  const [viewHolder, setViewHolder] = useState(null);
  // Who owns the viewed passport, when the worker says (owner_id; today's
  // /passport/public sends only the holder's first name).
  const [viewOwner, setViewOwner] = useState(null);
  // Consume the slug once so it doesn't leak into the user's OWN passport later.
  useEffect(() => { try { sessionStorage.removeItem("pp_view_slug"); } catch { /* ignore */ } }, []);

  const load = useCallback(async () => {
    setLoading(true);
    if (viewSlug || viewUid) {
      const { data } = viewUid ? await getAdminPassport(viewUid) : await getPublicPassport(viewSlug);
      if (data && !data.private) { setStamps(data.stamps || []); setStats(data.stats || {}); setBooklet(data.booklet || null); setViewHolder(data.holder || "A traveler"); setCollectibles(data.collectibles || []); }
      else { setStamps([]); setStats({}); setViewHolder(null); setCollectibles([]); }
      setViewOwner(data?.owner_id || data?.user_id || null);
      setAdminView(data?.admin_view === true); setAdminSlug(data?.slug || null);
      setTags([]); setLoading(false); return;
    }
    const [pp, tg] = await Promise.all([listPassport(), listTags()]);
    setStamps(pp.stamps); setStats(pp.stats); setBooklet(pp.booklet || null); setCollectibles(pp.collectibles || []); setFounding(pp.founding || null); setTags(tg.tags || []); setLoading(false);
    // It inks itself the moment it is due; this open is that moment.
    if (pp.founding?.fresh) showToast(`Your Founding stamp just inked itself onto page one — No. ${pp.founding.number}. The first thousand innovators only.`, "success", 6000);
  }, [viewSlug, viewUid]);
  useEffect(() => { load(); }, [load]);

  // A shared invite link (globeskimmers://passport/claim?token=…) drops the token
  // in sessionStorage (see Layout deep-link handler); web can pass ?claim_token=.
  useEffect(() => {
    if (readOnly) return;
    let token = null;
    try { token = sessionStorage.getItem("pp_claim_token"); } catch { /* ignore */ }
    if (!token) { try { token = new URLSearchParams(window.location.search).get("claim_token"); } catch { /* ignore */ } }
    if (!token) return;
    getTagByToken(token).then(({ tag }) => {
      if (tag && tag.status === "pending") setClaim({ token, tag });
      else { try { sessionStorage.removeItem("pp_claim_token"); } catch { /* ignore */ } }
    });
  }, []);


  // Shareable booklet (privacy toggle + link).
  const [shareOpen, setShareOpen] = useState(false);
  const [share, setShare] = useState(null); // { slug, is_public, url }
  const [shareBusy, setShareBusy] = useState(false);
  const [explainArrivals, setExplainArrivals] = useState(() => { try { return !localStorage.getItem("pp_arrival_explained"); } catch { return false; } });
  const openShare = async () => { setShareOpen(true); if (!share) { const { data } = await getShareLink(); if (data) setShare(data); } };
  // Who can see the passport, changed right here (founder, 2026-10-26): one chip, one sheet — the
  // same four words as Settings → Privacy. The passport's setting is the ceiling over every stamp.
  const [audOpen, setAudOpen] = useState(false);
  const [audience] = usePassportAudience(!readOnly);
  // Read share state on mount so the privacy badge reflects the real status (default private).
  useEffect(() => { if (readOnly) return; (async () => { const { data } = await getShareLink(); if (data) setShare(data); })(); }, [readOnly]);

  // The Blotter (2026-09-30) — reaction stamps + guestbook AROUND each page.
  // One read per booklet; the strip under the open page aggregates its stamps.
  const blSlug = readOnly ? (viewSlug || adminSlug) : (share?.slug || null);
  const [blotter, setBlotter] = useState(null);
  const refreshBlotter = useCallback(async () => {
    if (!blSlug) return;
    setBlotter(await blotterRead(blSlug));
  }, [blSlug]);
  useEffect(() => { if (!preview && blSlug) refreshBlotter(); }, [blSlug, preview, refreshBlotter]);
  // The ask-first link (founder, 2026-10-15): minted with what it may show and how long
  // it works; the live ones listed with Turn off.
  const [linkLevel, setLinkLevel] = useState("public");
  const [linkHours, setLinkHours] = useState(168);
  const [myLinks, setMyLinks] = useState([]);
  useEffect(() => {
    if (!shareOpen || readOnly) return;
    let gone = false;
    listShareLinks().then(({ links }) => { if (!gone) setMyLinks(links); });
    return () => { gone = true; };
  }, [shareOpen, readOnly]);
  const shareNow = async () => {
    setShareBusy(true);
    const { data, error } = await mintShareLink(linkLevel, linkHours || undefined);
    setShareBusy(false);
    if (error || !data?.url) { showToast(error || "Couldn't make the link — try again", "error"); return; }
    setMyLinks((l) => [{ token: data.token, level: data.level, expires_at: data.expires_at, url: data.url }, ...l]);
    try {
      if (navigator.share) await navigator.share({ title: "Globeskimmers", text: "Check out my Virtual Passport on Globeskimmers 🛂", url: data.url });
      else if (navigator.clipboard) { await navigator.clipboard.writeText(data.url); showToast("Link copied", "success"); }
    } catch { /* dismissed */ }
  };
  // The page order (founder, 2026-10-15): newest / oldest-first / shuffle / the hand.
  const [arranging, setArranging] = useState(false);
  const [orderBusy, setOrderBusy] = useState(false);
  const [arrangeOpen, setArrangeOpen] = useState(false);   // the "Arrange pages" control (2026-10-19)
  const applyOrder = async (body) => {
    if (orderBusy) return;
    setOrderBusy(true);
    const { profile: upd, error } = await setBookletOrder(body);
    setOrderBusy(false);
    if (error) { showToast(error, "error"); return; }
    setBooklet((b) => ({ ...(b || {}), order: upd?.booklet_order || b?.order || "newest", seed: upd?.shuffle_seed ?? b?.seed ?? null, custom: upd?.custom_order ?? b?.custom ?? null }));
    if (body.reshuffle) showToast("Pages shuffled — they'll stay this way until you shuffle again", "success");
  };
  const turnOffLink = async (token) => {
    const { ok, error } = await revokeShareLink(token);
    if (!ok) { showToast(error || "Couldn't turn it off — try again", "error"); return; }
    setMyLinks((l) => l.filter((x) => x.token !== token));
    showToast("Link turned off — it stops working right now", "success");
  };

  // Places of respect (founder, 2026-10-04): the first time one sits in the
  // passport unanswered, show its message (a memorial also asks illustrated
  // or text only). Dismissing stays quiet for the rest of the session.
  const [memorialAsk, setMemorialAsk] = useState(null);
  const memorialLater = useRef(new Set());
  useEffect(() => {
    if (readOnly || preview || !isAuthenticated || loading || memorialAsk) return;
    const s = stamps.find((x) => needsRespectNote(x) && !memorialLater.current.has(x.id));
    if (s) setMemorialAsk(s);
  }, [loading, readOnly, preview, isAuthenticated, stamps, memorialAsk]);
  const chooseMemorialArt = async (art) => {
    const s = memorialAsk;
    if (!s) return;
    const { error } = await setStampArt(s.id, art);
    if (error) { showToast(error, "error"); return; }
    setStamps((prev) => prev.map((x) => (x.id === s.id ? { ...x, meta: { ...(x.meta || {}), art } } : x)));
    setMemorialAsk(null);
    if (respectPlaceFor(s)?.kind === "memorial") showToast(art === "plain" ? "Your stamp shows as text only" : "Your stamp keeps its illustration", "success");
  };
  const laterMemorial = () => {
    if (memorialAsk) memorialLater.current.add(memorialAsk.id);
    setMemorialAsk(null);
  };

  // City sets — the collection joy ("7 of 10 Atlanta icons"), no streaks.
  const [citySets, setCitySets] = useState([]);
  useEffect(() => {
    if (readOnly || preview || !isAuthenticated || loading) return;
    let gone = false;
    (async () => { const { sets } = await listCitySets(); if (!gone) setCitySets(sets); })();
    return () => { gone = true; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [loading, readOnly, preview, isAuthenticated]);

  // The birthday ask (founder 2026-10-02): a warm, dismissible card — never a
  // wall. Appears once the passport holds 2+ stamps, snoozes 45 days on
  // "Later", and disappears for good once saved. No stamp (founder,
  // 2026-10-03): the birthday is private data — the year feeds the age gate
  // (minor detection, teen rails) and both feed demographics; never shown.
  const [bdayAsk, setBdayAsk] = useState(false);
  const [bdayYearNeeded, setBdayYearNeeded] = useState(false);
  const [bdayM, setBdayM] = useState(""); const [bdayD, setBdayD] = useState(""); const [bdayY, setBdayY] = useState("");
  const [bdayBusy, setBdayBusy] = useState(false);
  useEffect(() => {
    if (readOnly || preview || !isAuthenticated || loading || stamps.length < 2) return;
    try { const t = Number(localStorage.getItem("pp_bday_ask_snooze") || 0); if (Date.now() - t < 45 * 864e5) return; } catch { /* fine */ }
    let gone = false;
    (async () => {
      const { set, birth_md, error } = await getAgeInfo();
      if (gone || error) return;
      if (!birth_md || !set) { setBdayYearNeeded(!set); setBdayAsk(true); }
    })();
    return () => { gone = true; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [loading, readOnly, preview, isAuthenticated]);
  const saveBdayAsk = async () => {
    if (!bdayM || !bdayD || (bdayYearNeeded && bdayY.length !== 4)) return;
    setBdayBusy(true);
    // The gate wants the FULL birthday in one write (founder, 2026-10-05) —
    // year + month/day together; month/day alone completes a year-only account.
    const { error } = bdayYearNeeded
      ? await setAgeGate(Number(bdayY), `${bdayM}-${bdayD}`)
      : await setBirthday(`${bdayM}-${bdayD}`);
    setBdayBusy(false);
    if (error && error !== "age_required") { showToast(error, "error"); return; }
    setBdayAsk(false);
    showToast("🎂 Thanks — saved privately", "success");
  };
  const snoozeBdayAsk = () => { try { localStorage.setItem("pp_bday_ask_snooze", String(Date.now())); } catch { /* fine */ } setBdayAsk(false); };

  // Two-question claim (2026-09-29): 1) were you there together? 2) add the
  // stamp? Presence feeds combined albums and "with @x"; the stamp is separate.
  const [claimPresence, setClaimPresence] = useState(null); // null → question 1
  const respondClaim = async (action, presence) => {
    if (!claim) return;
    const { data, error } = await claimTag(claim.token, action, presence);
    try { sessionStorage.removeItem("pp_claim_token"); } catch { /* ignore */ }
    setClaim(null); setClaimPresence(null);
    if (error) { showToast(error, "error"); return; }
    if (action === "accept" && data?.needs_proof) {
      showToast("Noted — you were there together. Add a photo from that day to earn the stamp", "success");
      setStampPreset(data.place || null); setShowStampPlace(true);
    } else showToast(action === "accept" ? "You already have this stamp 🛂" : presence ? "Noted — no stamp added" : "Declined", "success");
    load();
  };
  // "Don't know them? Block this person" (go-live decision 6): with a
  // block_v2 worker the invite's token is a full block — follows end both
  // ways and each passport looks private to the other — so it opens the
  // same TravelerSheet question that says exactly that, never one tap.
  // An older worker's block only stops tags: one tap, an honest toast.
  const [claimList, setClaimList] = useState(null);
  const [blockingClaim, setBlockingClaim] = useState(false);
  useEffect(() => {
    if (!claim || claimList) return undefined;
    let gone = false;
    (async () => { const { data } = await socialFollow("list"); if (!gone) setClaimList(data || {}); })();
    return () => { gone = true; };
  }, [claim, claimList]);
  const claimDone = () => {
    try { sessionStorage.removeItem("pp_claim_token"); } catch { /* ignore */ }
    setClaim(null); setClaimPresence(null);
  };
  const blockClaim = async () => {
    if (!claim) return;
    // Tapped before the list arrived: read it now, so a block_v2 worker never
    // gets the one-tap block (and its tags-only toast) by accident.
    let list = claimList;
    if (!list) { list = (await socialFollow("list")).data || {}; setClaimList(list); }
    if (blockReady(list)) { setBlockingClaim(true); return; }
    const { error } = await blockTagger(claim.token);
    claimDone();
    showToast(error || "Blocked. They can't tag you again.", error ? "error" : "success");
  };

  const holder = readOnly ? (viewHolder || "A traveler") : (profile?.first_name || profile?.display_name || "Traveler");
  // Apple 1.2's report door on shared passports (Social P1): one tap, one
  // reason, silent to the owner; minor_safety carries the 24h triage SLA.
  const [reporting, setReporting] = useState(false);
  const sendReport = async (reason) => {
    const { error } = await reportShared({ slug: viewSlug, kind: "passport", reason });
    setReporting(false);
    showToast(error || "Thank you — we review every report", error ? "error" : "success");
  };
  const exitView = () => { try { sessionStorage.removeItem("pp_view_slug"); } catch { /* ignore */ } window.location.assign(createPageUrl("Passport")); };
  // Friend view: "Block this traveler" beside Report (go-live decision 6).
  // Shown only when the worker advertises block_v2; the share link itself
  // (slug) names the owner, or owner_id when the worker sends one
  // (src/lib/blocks.js). After a block, back to your own passport.
  const [viewList, setViewList] = useState(null);
  const [blockingView, setBlockingView] = useState(false);
  useEffect(() => {
    if (!readOnly || !isAuthenticated) return undefined;
    let gone = false;
    (async () => { const { data } = await socialFollow("list"); if (!gone) setViewList(data || null); })();
    return () => { gone = true; };
  }, [readOnly, isAuthenticated]);
  const viewPerson = readOnly ? { user_id: viewOwner, slug: viewSlug || adminSlug, name: viewHolder } : null;
  const canBlockView = !!(viewPerson && viewList && blockTarget(viewPerson, viewList));

  // Booklet view: one swipeable page per country (like a real passport).
  const [openStampId, setOpenStampId] = useState(null);
  // Tapping a stamp opens its OPTIONS sheet (photos, own page, delete…); the
  // detail card behind "Details, date & who you were with" is the old modal.
  const [actionsId, setActionsId] = useState(null);
  // One tap on a stamp opens its place (founder, 2026-11-20); the old options sheet stays one
  // remote switch away (src/lib/remoteFlags.js place_page).
  const placePage = useFlag("place_page");
  // Nearby-stamp sensing switch (founder, 2026-09-27): same key as Settings →
  // Virtual Passport, so either place turns the pop-up off. Flipping it on
  // here remounts the prompt so it senses right away.
  const [senseNearby, setSenseNearby] = useState(() => nearbySensingOn());
  const toggleSenseNearby = () => {
    const next = !senseNearby;
    setSenseNearby(next);
    try { localStorage.setItem(NEARBY_KEY, next ? "1" : "0"); } catch { /* ignore */ }
    showToast(next ? "Nearby stamps: on" : "Nearby stamps: off", "success");
  };
  // On open, the view defaults to the full-size passport (founder, 2026-09-27):
  // once the stamps have loaded, scroll the book's top to just under the app
  // header. The page still scrolls up to the stats and share controls.
  const bookRef = useRef(null);
  const scrolledRef = useRef(false);
  useEffect(() => {
    if (loading || scrolledRef.current || !bookRef.current) return;
    scrolledRef.current = true;
    const el = bookRef.current;
    const banner = document.querySelector(".gs-app-banner");
    const top = el.getBoundingClientRect().top + window.scrollY - ((banner && banner.offsetHeight) || 0) - 6;
    try { window.scrollTo({ top: Math.max(0, top), behavior: "auto" }); } catch { window.scrollTo(0, Math.max(0, top)); }
  }, [loading]);
  const [showStampPlace, setShowStampPlace] = useState(false); // "Stamp a place" form
  const [stampPreset, setStampPreset] = useState(null);         // a tag's place, handed to the form
  // Upload photos (founder, 2026-10-17: its own button, "people get so confused"), and photos
  // shared from the phone's gallery (src/lib/sharedPhotos.js), go to the photo sorter, which
  // groups them by where and when they were taken; each new place then gets Stamp a place in
  // turn ("Place 1 of 3"). A share arriving on a cold start waits for the Passport to open.
  const [sorter, setSorter] = useState(null);       // { files, shared, n }
  const [contrib, setContrib] = useState(null);     // { files, n } — a share going to City Boards (2026-10-30)
  const [stampQueue, setStampQueue] = useState(null); // { items: [{ files, placeHint }], i, n }
  const uploadRef = useRef(null);
  // The three-page tour a new member sees once, before the first stamp (founder, 2026-11-30).
  const [tour, setTour] = useState(false);
  useEffect(() => { if (!loading && stamps.length === 0 && !firstTourSeen()) setTour(true); }, [loading, stamps.length]);
  const startUpload = async () => { if (!canPickNative()) { uploadRef.current?.click(); return; } const got = await pickPhotosNative(20); if (got) setSorter({ files: got.files, clips: got.clips, shared: false, n: Date.now() }); };
  useEffect(() => {
    if (readOnly) return;
    const take = () => {
      const { files, clips, shared } = takeSharedPhotos();
      if (!files.length && !clips.length) return;
      setShowStampPlace(false); setStampPreset(null); setStampQueue(null);
      // Clips (2026-10-30) ride along by path: the ask sheet offers them the City Boards door.
      // Files from the bar's Stamp sheet (shared: false) skip the ask: straight to the places.
      setSorter({ files, clips, shared: shared !== false, n: Date.now() });
    };
    take();
    window.addEventListener(SHARED_PHOTOS_EVENT, take);
    return () => window.removeEventListener(SHARED_PHOTOS_EVENT, take);
  }, [readOnly]);
  // The bar's Stamp sheet → "Stamp where I am" arrives as /Passport?stamp=here (2026-10-31): open
  // Stamp a place at once, stamps or no stamps.
  useEffect(() => {
    if (readOnly) return;
    let here = false;
    try { here = new URLSearchParams(window.location.search).get("stamp") === "here"; } catch { /* ignore */ }
    if (here) { setStampPreset(null); setShowStampPlace(true); }
  }, [readOnly]);
  const onUploadPhotos = (e) => {
    const files = [...(e.target.files || [])];
    e.target.value = "";
    if (files.length) setSorter({ files, shared: false, n: Date.now() });
  };
  const queued = stampQueue ? stampQueue.items[stampQueue.i] : null;
  // The stamp-earned sheet (growth plan, 2026-10-19: "ask at the right moment"): adults only,
  // verified stamps only, never a sensitive place (the worker starts those private) or a place
  // of respect; for an Upload-photos queue, once, after the last place.
  const [earned, setEarned] = useState(null);
  const offerShare = (d) => {
    if (!d || !d.id || d.private || !["gps", "photo_loc", "photo_ai"].includes(d.verified)) return;
    if (socialTier !== "adult") return;
    try { if (respectPlaceFor(d)) return; } catch { /* no rule, no bar */ }
    setEarned(d);
  };
  const nextInQueue = () => setStampQueue((q) => (q && q.i + 1 < q.items.length ? { ...q, i: q.i + 1 } : null));
  const stampsView = preview ? SAMPLE_STAMPS : stamps;
  const statsView = preview ? SAMPLE_STATS : stats;
  // Flat, newest-first stamp list — PassportBook paginates it to fit each page
  // (no scrolling), packing by real size and mixing countries like a passport.
  // The owner's chosen order, applied for everyone who sees this booklet
  // (newest / oldest-first chrono / seeded shuffle / the hand's arrangement).
  const bookStamps = useMemo(() => sortStamps(stampsView, preview ? null : booklet), [stampsView, booklet, preview]);

  // The stamp open in the detail modal — re-derived from fresh data (auto-closes if deleted).
  const openStamp = openStampId ? stampsView.find((s) => s.id === openStampId) : null;
  useEffect(() => { if (openStampId && !stampsView.some((s) => s.id === openStampId)) setOpenStampId(null); }, [stampsView, openStampId]);
  const actionsStamp = actionsId ? stampsView.find((s) => s.id === actionsId) : null;
  useEffect(() => { if (actionsId && !stampsView.some((s) => s.id === actionsId)) setActionsId(null); }, [stampsView, actionsId]);
  // Every memory photo of a stamp, in the lightbox's shape, opened at `index`.
  const enlargeStampPhotos = (st, index) => {
    const photos = (st.photos || []).map((p) => ({
      src: p.photo_url, id: p.id, caption: p.caption || null, food: Number(p.food_subject) === 1,
      // A clip memory (2026-11-03): the lightbox plays it, with the stamp's own place and date for its marks.
      ...(p.video ? { video: p.video, look: p.filter || null, marks: p.marks || null, city: st.city || st.name || null, region: st.region || null, country: st.country || null, date: st.visited_on || null } : {}),
    }));
    if (!photos.length) return;
    setLightbox({ photos, index: Math.min(Math.max(index || 0, 0), photos.length - 1), title: `I was here! ${st.name}`, credit: st.visited_on ? fmtDate(st.visited_on) : null, social: true });
  };
  // The three tabs (navigation redesign, 2026-10-31): Stamps (the book) · Photos (the albums,
  // from the Profile) · Cards (City Cards, from Home). ?tab= picks one; the Mailbox's card lines
  // open ?tab=cards&card=<id>.
  const [tab, setTab] = useState(() => {
    try { const t = new URLSearchParams(window.location.search).get("tab"); return t === "photos" || t === "cards" ? t : "stamps"; } catch { return "stamps"; }
  });
  const { activeLocation: hereLoc } = useLocation();
  const nearUnit = distanceUnit(profile, countryCode(hereLoc?.address?.country) || hereLoc?.address?.countryCode);
  const hereCity = hereLoc?.address?.city || profile?.home_city || null;
  // A Mailbox line opens the thing it names (founder, 2026-10-30): ?stamp=<id> opens that stamp's
  // sheet, &photo=<id> enlarges that memory photo. Once, when the stamps are in.
  const openedFromUrl = useRef(false);
  useEffect(() => {
    if (openedFromUrl.current || preview || !stampsView.length) return;
    let sid = null, pid = null;
    try { const p = new URLSearchParams(window.location.search); sid = p.get("stamp"); pid = p.get("photo"); } catch { /* ignore */ }
    if (!sid) { openedFromUrl.current = true; return; }
    const st = stampsView.find((s) => s.id === sid);
    if (!st) return;
    openedFromUrl.current = true;
    const at = pid ? (st.photos || []).findIndex((p) => p.id === pid) : -1;
    if (at >= 0) enlargeStampPhotos(st, at);
    else setActionsId(sid);
  }, [stampsView]);

  return (
    <div className="min-h-screen" style={{ background: IVORY, fontFamily: SANS }}>
      {/* HEADER */}
      <div className="px-4 pt-2 pb-3">
        <div className={`${colWrap} mx-auto flex items-center justify-between`}>
          {embedded || (window.history.state?.idx ?? 0) === 0 ? <span /> : (
            <button onClick={() => navigate(-1)} className="w-10 h-10 rounded-full flex items-center justify-center hover:bg-black/5" style={{ background: "#fff", border: `1px solid ${RULE}` }} aria-label="Back">
              <ChevronLeft size={18} color={INK} strokeWidth={2.2} />
            </button>
          )}
          <button onClick={load} className="w-10 h-10 rounded-full flex items-center justify-center hover:bg-black/5" style={{ background: "#fff", border: `1px solid ${RULE}` }} title="Refresh">
            <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} color={INK} strokeWidth={2} />
          </button>
        </div>
      </div>

      <div className={`${colWrap} mx-auto px-4 pb-28`}>
        {preview && (
          <div className="mb-4 rounded-[16px] px-3.5 py-2.5 flex items-center justify-between gap-2" style={{ background: "#EAF2FF", border: "1px solid #C7DBF5" }}>
            <span style={{ color: "#2B4A7E", fontSize: fs(12.5), lineHeight: 1.4 }}>👁 Preview — sample stamps (not saved to your passport).</span>
            <button onClick={() => setPreview(false)} className="shrink-0 rounded-lg px-3 py-1.5 font-semibold" style={{ background: "#2B4A7E", color: "#fff", fontSize: fs(12) }}>Exit</button>
          </div>
        )}
        {/* Holder + stats */}
        <div className="text-center pt-1 pb-3">
          {!readOnly && !preview && <PassportPrivacyChip onOpen={() => setAudOpen(true)} style={{ marginTop: 8 }} />}
          {audOpen && <PassportAudienceSheet onClose={() => setAudOpen(false)} />}
        </div>
        {readOnly && (
          <div className="mb-4 rounded-[16px] px-3.5 py-2.5 flex items-center justify-between gap-2" style={adminView ? { background: "#B0472F", border: "1px solid #B0472F" } : { background: "#F3E2C7", border: "1px solid #E5CA98" }}>
            <span style={{ color: adminView ? "#fff" : "#7E601F", fontSize: fs(12.5), lineHeight: 1.4 }}>{adminView
              ? <>Admin view — {viewHolder && viewHolder !== "A traveler" ? `${viewHolder}’s` : "this member’s"} Virtual Passport, every stamp and photo whatever its privacy. Support, safety or a legal request only.</>
              : <>👀 You&rsquo;re viewing {viewHolder && viewHolder !== "A traveler" ? `${viewHolder}’s Virtual Passport` : "a shared passport"}.</>}</span>
            <button onClick={exitView} className="shrink-0 rounded-lg px-3 py-1.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(12) }}>My passport</button>
          </div>
        )}
        {!readOnly && explainArrivals && (
          <div className="mb-4 rounded-[16px] p-3.5" style={{ background: "#FFFBF0", border: `1px solid #EAD9AE` }}>
            <p style={{ color: INK2, fontSize: fs(13), lineHeight: 1.5 }}>
              ✈️ You&rsquo;ll get an arrival stamp when you land at an airport in a new country, and you can stamp iconic attractions you visit — you always tap to confirm, we never stamp automatically. You choose who sees each stamp — 🔒 Only me, 🤝 Friends, 👥 Followers or 🌍 Everyone. You can turn suggestions off anytime in Settings.
            </p>
            <button onClick={() => { try { localStorage.setItem("pp_arrival_explained", "1"); } catch { /* ignore */ } setExplainArrivals(false); }} className="mt-2 rounded-lg px-3 py-1.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(12) }}>Got it</button>
          </div>
        )}
        {!readOnly && !preview && <HeldHandleClaim fs={fs} />}
        {/* A 'confirm' account answers in the one-time sheet instead (its neutral check matters there). */}
        {!readOnly && !preview && bdayAsk && socialTier !== "confirm" && (
          <div className="mb-4 rounded-[16px] p-3.5" style={{ background: "#FFFBF0", border: "1px solid #EAD9AE" }}>
            <p style={{ color: INK, fontSize: fs(14), fontWeight: 700 }}>🎂 When&rsquo;s your birthday?</p>
            <p style={{ color: INK2, fontSize: fs(12.5), lineHeight: 1.45, marginTop: 2 }}>
              It keeps GlobeSkimmers age-appropriate and helps us build for travelers like you. It&rsquo;s private — never shown on your profile or passport.
            </p>
            {/* The FULL birthday in one field (founder, 2026-10-06) — never
                piecemeal. Month/Day selects appear only when the year is
                already locked behind the age gate and just the day is missing. */}
            <div className="flex gap-2 mt-2.5 items-center flex-wrap">
              {bdayYearNeeded ? (
                <input type="date" value={bdayM && bdayD && bdayY.length === 4 ? `${bdayY}-${bdayM}-${bdayD}` : ""} aria-label="Your birthday"
                  min="1900-01-01" max={new Date().toISOString().slice(0, 10)}
                  onChange={(e) => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(e.target.value); if (m) { setBdayY(m[1]); setBdayM(m[2]); setBdayD(m[3]); } else { setBdayY(""); setBdayM(""); setBdayD(""); } }}
                  className="w-44 h-11 rounded-xl px-3 outline-none" style={{ border: `1px solid ${RULE}`, background: "#fff", fontSize: fs(13) }} />
              ) : (
                <>
                  <select value={bdayM} onChange={(e) => setBdayM(e.target.value)} aria-label="Birthday month" className="h-11 rounded-xl px-2" style={{ border: `1px solid ${RULE}`, background: "#fff", fontSize: fs(13) }}>
                    <option value="">Month</option>
                    {["01","02","03","04","05","06","07","08","09","10","11","12"].map((m, i) => <option key={m} value={m}>{["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][i]}</option>)}
                  </select>
                  <select value={bdayD} onChange={(e) => setBdayD(e.target.value)} aria-label="Birthday day" className="h-11 rounded-xl px-2" style={{ border: `1px solid ${RULE}`, background: "#fff", fontSize: fs(13) }}>
                    <option value="">Day</option>
                    {Array.from({ length: 31 }, (_, i) => String(i + 1).padStart(2, "0")).map((d) => <option key={d} value={d}>{Number(d)}</option>)}
                  </select>
                </>
              )}
              <button onClick={saveBdayAsk} disabled={bdayBusy || !bdayM || !bdayD || (bdayYearNeeded && bdayY.length !== 4)} className="h-11 px-4 rounded-xl font-semibold disabled:opacity-50" style={{ background: STAMP, color: "#fff", fontSize: fs(13) }}>{bdayBusy ? "Saving…" : "Save"}</button>
              <button onClick={snoozeBdayAsk} style={{ color: INK3, fontSize: fs(12) }}>Later</button>
            </div>
          </div>
        )}
        {/* No countries / stamps / verified card above the book (founder, 2026-10-25: "take that banner
            out"); the book's first page already lists countries explored and stamps collected. */}

        {/* Share my passport — the ask-first sheet (founder, 2026-10-15): every link says
            what it may show and how long it works; 🔒 Only me is in no link, ever. */}
        {!readOnly && stamps.length > 0 && (
          <div className="mb-4">
            {!shareOpen ? (
              <button onClick={openShare} className="w-full flex items-center justify-center gap-2 rounded-xl py-2.5" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13), fontWeight: 600 }}>🔗 Share my passport</button>
            ) : (
              <div className="bg-white rounded-[16px] p-3.5" style={{ boxShadow: SHADOW_CARD_SOFT, border: `1px solid ${RULE}` }}>
                <p style={{ fontFamily: SERIF, fontSize: fs(17), color: INK }}>You’re about to share your passport.</p>

                <p className="mt-2.5" style={{ fontFamily: MONO, fontSize: fs(9.5), letterSpacing: ".08em", textTransform: "uppercase", color: INK3 }}>What do you allow this link to show?</p>
                <div className="flex gap-2 mt-1.5">
                  {[["public", "🌍 My public pages"], ["inner", "🤝 What my friends see"]].map(([v, label]) => (
                    <button key={v} onClick={() => setLinkLevel(v)} aria-pressed={linkLevel === v} className="flex-1 rounded-lg py-2 font-semibold"
                      style={{ background: linkLevel === v ? "rgba(14,124,115,.08)" : "#fff", color: linkLevel === v ? TEAL_DEEP : INK2, border: `1.5px solid ${linkLevel === v ? TEAL_DEEP : RULE}`, fontSize: fs(12) }}>{label}</button>
                  ))}
                </div>
                <p style={{ color: INK3, fontSize: fs(10.5), lineHeight: 1.45, marginTop: 5 }}>
                  {audience === "me"
                    ? "Your passport is 🔒 Only me, so a link shows nothing until you change who can see it."
                    : linkLevel === "inner"
                    ? "Anyone who gets this link sees what your friends see, and their albums — no account needed. Only send it to people you trust."
                    : audience && audience !== "public"
                    ? `Your passport is ${audWord(audience)}, so this link shows nothing until you open it to 🌍 Everyone.`
                    : "Only the stamps you set to 🌍 Everyone, plus the album photos connected to them. Nothing else."}
                </p>

                <p className="mt-2.5" style={{ fontFamily: MONO, fontSize: fs(9.5), letterSpacing: ".08em", textTransform: "uppercase", color: INK3 }}>How long should it work?</p>
                <div className="flex gap-2 mt-1.5">
                  {[[24, "24 hours"], [168, "7 days"], [0, "Until I turn it off"]].map(([h, label]) => (
                    <button key={h} onClick={() => setLinkHours(h)} aria-pressed={linkHours === h} className="flex-1 rounded-lg py-2 font-semibold"
                      style={{ background: linkHours === h ? "rgba(14,124,115,.08)" : "#fff", color: linkHours === h ? TEAL_DEEP : INK2, border: `1.5px solid ${linkHours === h ? TEAL_DEEP : RULE}`, fontSize: fs(12) }}>{label}</button>
                  ))}
                </div>

                <p className="mt-2.5 rounded-lg px-2.5 py-2" style={{ background: "#F5E9E4", border: "1px solid #E0C3B5", color: "#6E3326", fontSize: fs(10.5), lineHeight: 1.45 }}>
                  🔒 Only-me stamps — and the albums linked to them — appear in no link, ever. Not to friends, not to followers.
                </p>

                <button onClick={shareNow} disabled={shareBusy} className="w-full rounded-lg py-2.5 font-semibold mt-2.5 disabled:opacity-60" style={{ background: STAMP, color: "#fff", fontSize: fs(13.5) }}>
                  {shareBusy ? "Making your link…" : "Share this link"}
                </button>

                {myLinks.length > 0 && (
                  <div className="mt-3 pt-2.5" style={{ borderTop: `1px dashed ${RULE}` }}>
                    <p style={{ fontFamily: MONO, fontSize: fs(9.5), letterSpacing: ".08em", textTransform: "uppercase", color: INK3 }}>Links I’ve shared</p>
                    {myLinks.map((l) => (
                      <div key={l.token} className="flex items-center gap-2 mt-1.5">
                        <span style={{ fontSize: fs(12), color: INK2 }}>{l.level === "inner" ? "🤝 Friends’ view" : "🌍 Public pages"}</span>
                        <span className="flex-1" style={{ fontFamily: MONO, fontSize: fs(9.5), color: INK3 }}>
                          {l.expires_at ? `ends ${new Date(l.expires_at).toLocaleDateString(undefined, { month: "short", day: "numeric" })}` : "until turned off"}
                        </span>
                        <button onClick={() => turnOffLink(l.token)} className="rounded-lg px-2.5 py-1" style={{ background: IVORY_2, color: "#B0472F", fontSize: fs(11), fontWeight: 600 }}>Turn off</button>
                      </div>
                    ))}
                  </div>
                )}

                <div className="mt-3 pt-2.5" style={{ borderTop: `1px dashed ${RULE}` }}>
                  <PassportPrivacyChip onOpen={() => setAudOpen(true)} />
                  <p style={{ color: INK3, fontSize: fs(10.5), lineHeight: 1.4, marginTop: 6 }}>Strangers open your passport by @username only when it’s 🌍 Everyone.</p>
                </div>
                <button onClick={() => setShareOpen(false)} style={{ color: INK3, fontSize: fs(11.5), marginTop: 8 }}>Close</button>
              </div>
            )}
          </div>
        )}

        {/* Claim card — arrived via a shared invite link */}
        {claim && (
          <div className="mb-4 rounded-[18px] p-4" style={{ boxShadow: SHADOW_CARD_SOFT, border: "2px solid #EAD9AE", background: "#FFFBF0" }}>
            <p className="uppercase font-semibold" style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".08em", color: STAMP }}>🙌 You were tagged</p>
            <p style={{ color: INK, fontSize: fs(15), lineHeight: 1.4, marginTop: 4 }}>
              <b>{claim.tag.from_name || "A traveler"}</b> tagged you at <b>{claim.tag.name}</b>
              {[claim.tag.city, claim.tag.country].filter(Boolean).length ? ` · ${[claim.tag.city, claim.tag.country].filter(Boolean).join(", ")}` : ""}
            </p>
            {claimPresence === null ? (<>
              <p style={{ color: INK3, fontSize: fs(12), marginTop: 1 }}>Were you there with {claim.tag.from_name || "them"}?</p>
              <div className="flex gap-2 mt-3">
                <button onClick={() => respondClaim("decline", false)} className="flex-1 rounded-lg py-2.5 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13.5) }}>No, I wasn&apos;t</button>
                <button onClick={() => setClaimPresence(true)} className="flex-1 rounded-lg py-2.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(13.5) }}>Yes, I was ✓</button>
              </div>
            </>) : (<>
              <p style={{ color: INK3, fontSize: fs(12), marginTop: 1 }}>Add this stamp to your Virtual Passport?</p>
              <div className="flex gap-2 mt-3">
                <button onClick={() => respondClaim("decline", true)} className="flex-1 rounded-lg py-2.5 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13.5) }}>Not this one</button>
                <button onClick={() => respondClaim("accept", true)} className="flex-1 rounded-lg py-2.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(13.5) }}>Prove it with a photo ✓</button>
              </div>
            </>)}
            <button type="button" onClick={blockClaim} aria-haspopup={blockReady(claimList) ? "dialog" : undefined} className="w-full text-center mt-1" style={{ minHeight: 44, background: "none", border: 0, color: INK3, fontSize: fs(11), textDecoration: "underline", textUnderlineOffset: 3 }}>
              Don&apos;t know them? Block this person
            </button>
          </div>
        )}
        {claim && blockingClaim && (
          <TravelerSheet person={{ token: claim.token, name: claim.tag.from_name || null }} list={claimList} start="block"
            report={{ kind: "tag", note: `Tag invite${claim.tag.name ? ` at ${claim.tag.name}` : ""}${claim.tag.from_name ? ` from "${claim.tag.from_name}"` : ""}` }}
            onClose={() => setBlockingClaim(false)}
            onChanged={() => { setBlockingClaim(false); claimDone(); load(); }} />
        )}

        {/* Tagged-you inbox — someone said you were with them */}
        {tags.length > 0 && (
          <div className="mb-4 space-y-2">
            <p className="uppercase font-semibold px-1" style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".08em", color: STAMP }}>🙌 Tagged you</p>
            {tags.map((t) => <TagInbox key={t.id} tag={t} onDone={load} onProve={(place) => { setStampPreset(place); setShowStampPlace(true); }} />)}
          </div>
        )}

        {loading && stampsView.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-20">
            <Loader2 className="w-10 h-10 animate-spin mb-3" style={{ color: STAMP }} />
            <p className="uppercase" style={{ color: INK3, fontFamily: MONO, fontSize: fs(11), letterSpacing: ".1em" }}>{readOnly ? "Opening this Virtual Passport…" : "Opening your Virtual Passport…"}</p>
          </div>
        ) : stampsView.length === 0 && (readOnly || !isAuthenticated) ? (
          <div className="bg-white rounded-[22px] p-6 text-center mt-2" style={{ boxShadow: SHADOW_CARD_SOFT, border: `1px solid ${RULE}` }}>
            <div style={{ fontSize: 48 }}>🛂</div>
            {readOnly ? (
              <>
                <p style={{ fontFamily: SERIF, fontSize: fs(22), color: INK, marginTop: 6 }}>Nothing to show</p>
                <p style={{ color: INK2, fontSize: fs(13.5), lineHeight: 1.5, marginTop: 6 }}>This passport is private, empty, or the link isn’t valid.</p>
                <button onClick={exitView} className="mt-4 rounded-xl px-5 py-2.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(14) }}>Start my own passport</button>
              </>
            ) : (
              <>
                <p style={{ fontFamily: SERIF, fontSize: fs(22), color: INK, marginTop: 6 }}>Your Virtual Passport is empty</p>
                <p style={{ color: INK2, fontSize: fs(13.5), lineHeight: 1.5, marginTop: 6 }}>
                  Sign in to start collecting stamps — a permanent record of everywhere you’ve been, with your own photos.
                </p>
                <button onClick={() => navigate(createPageUrl("Home"))} className="mt-4 rounded-xl px-5 py-2.5 font-semibold" style={{ background: STAMP, color: "#fff", fontSize: fs(14) }}>
                  Find stamps near me
                </button>
                <p style={{ color: INK3, fontSize: fs(11.5), lineHeight: 1.5, marginTop: 12 }}>
                  Went somewhere before you had the app? Add a stamp, drop in your photo, and set the real date — a lasting keepsake of every trip you’ve taken.
                </p>
              </>
            )}
          </div>
        ) : (
          /* THE BOOK — tap the cover to open, then flip through the pages */
          <div className="mt-1 mb-2" ref={bookRef}>
            {/* The passport's own header (navigation redesign, 2026-10-31): the kicker, the title and
                the counts; a new member's first upload comes before the book; then the three tabs. */}
            {!readOnly && !preview && isAuthenticated && (
              <div className="mb-3">
                <div className="uppercase" style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".2em", color: STAMP, fontWeight: 700 }}>My Virtual Passport</div>
                <h1 style={{ margin: "4px 0 0", fontFamily: SERIF, fontSize: fs(30), fontWeight: 400, lineHeight: 1.05, color: INK }}>
                  {stamps.length === 0 ? <>Your first page is <em style={{ fontStyle: "italic", color: STAMP }}>waiting</em></> : <>Everywhere you’ve <em style={{ fontStyle: "italic", color: STAMP }}>been</em></>}
                </h1>
                {stamps.length > 0 ? <BookplateStats stats={statsView} style={{ marginTop: 6, color: INK2 }} /> : null}
                {stamps.length === 0 && (
                  <>
                    <p style={{ margin: "6px 0 0", fontSize: fs(14), lineHeight: 1.5, color: INK2 }}>Stamps are earned by being there, and your camera roll is the proof. Upload one photo from any trip since 2020, here or abroad. We read where and when it was taken, you confirm the place, and the stamp lands on your first page with that photo pinned under it and that date on it.</p>
                    <div className="mt-3 rounded-[18px] p-3" style={{ background: "#FBF6EC", border: "1px solid #EADFC9" }}>
                      <button type="button" onClick={async () => { if (!canPickNative()) { uploadRef.current?.click(); return; } const got = await pickPhotosNative(20); if (got) setSorter({ files: got.files, clips: got.clips, shared: false, n: Date.now() }); }} className="w-full font-semibold" style={{ minHeight: 54, borderRadius: 14, background: STAMP, color: "#fff", border: 0, fontSize: fs(15) }}>Upload photos</button>
                      <p style={{ color: INK3, fontSize: fs(12), lineHeight: 1.4, marginTop: 6, textAlign: "center" }}>One photo or many. Each place becomes a page: the stamp, the day you were there, your photo under it, and a ✓ because the photo proves it.</p>
                      <button type="button" onClick={() => setShowStampPlace(true)} className="w-full font-semibold mt-2" style={{ minHeight: 48, borderRadius: 14, background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(14) }}>Stamp where I am</button>
                    </div>
                    {hereCity ? (
                      <button type="button" onClick={() => navigate(createPageUrl("Boards"))} className="w-full flex items-center justify-between mt-3 rounded-[14px] px-3.5"
                        style={{ minHeight: 46, background: "#fff", border: `1px solid ${RULE}`, color: INK2, fontSize: fs(13.5), textAlign: "left" }}>
                        <span>Meanwhile, on the <b style={{ color: INK }}>{hereCity}</b> board</span>
                        <ChevronRight size={16} strokeWidth={2.2} color={INK3} aria-hidden="true" />
                      </button>
                    ) : null}
                  </>
                )}
                {stamps.length > 0 && (
                  <div role="tablist" aria-label="Your passport" className="flex mt-3" style={{ borderBottom: `1px solid ${RULE}` }}>
                    {[["stamps", "Stamps"], ["photos", "Photos"], ["cards", "Cards"]].map(([id, label]) => (
                      <button key={id} type="button" role="tab" aria-selected={tab === id} onClick={() => setTab(id)}
                        style={{ flex: 1, minHeight: 44, background: "transparent", border: 0, borderBottom: tab === id ? "2px solid #0E7C73" : "2px solid transparent", marginBottom: -1, color: tab === id ? INK : INK3, fontWeight: tab === id ? 700 : 600, fontSize: fs(14), cursor: "pointer" }}>
                        {label}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            )}
            {(readOnly || preview || tab === "stamps" || stamps.length === 0) && (<>
            {/* Entry waiting (border grace, 2026-11-05): open crossing and airport windows, above the book. */}
            {!readOnly && !preview && <CrossingsWaiting />}
            {/* The book stands alone (founder, 2026-10-19): the page order folds into one small
                "Page order" control above it. */}
            {!readOnly && !preview && stampsView.length > 1 && (
              <div className="flex justify-end mb-2">
                <button type="button" onClick={() => setArrangeOpen((v) => !v)} aria-expanded={arrangeOpen}
                  className="rounded-full px-3 py-1.5 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(11.5) }}>
                  ↕ Page order · {({ newest: "Newest", chrono: "Oldest first", shuffle: "Shuffled", custom: "My order" })[booklet?.order || "newest"] || "Newest"}
                </button>
              </div>
            )}
            {!readOnly && !preview && stampsView.length > 1 && arrangeOpen && (
              <div className="flex items-center justify-end gap-1.5 flex-wrap mb-2" role="radiogroup" aria-label="Page order">
                {[["newest", "🕐 Newest"], ["chrono", "📖 Oldest first"]].map(([v, label]) => (
                  <button key={v} type="button" role="radio" aria-checked={(booklet?.order || "newest") === v} onClick={() => applyOrder({ booklet_order: v })} disabled={orderBusy}
                    className="rounded-full px-2.5 py-1.5 font-semibold"
                    style={{ background: (booklet?.order || "newest") === v ? "#EBF3EE" : "#fff", color: INK2, border: `1.5px solid ${(booklet?.order || "newest") === v ? TEAL_DEEP : RULE}`, fontSize: fs(11) }}>{label}</button>
                ))}
                <button type="button" role="radio" aria-checked={booklet?.order === "shuffle"} onClick={() => applyOrder({ reshuffle: true })} disabled={orderBusy}
                  className="rounded-full px-2.5 py-1.5 font-semibold"
                  style={{ background: booklet?.order === "shuffle" ? "#EBF3EE" : "#fff", color: INK2, border: `1.5px solid ${booklet?.order === "shuffle" ? TEAL_DEEP : RULE}`, fontSize: fs(11) }}>🎲 Shuffle</button>
                <button type="button" role="radio" aria-checked={booklet?.order === "custom"} onClick={() => setArranging(true)}
                  className="rounded-full px-2.5 py-1.5 font-semibold"
                  style={{ background: booklet?.order === "custom" ? "#EBF3EE" : "#fff", color: INK2, border: `1.5px solid ${booklet?.order === "custom" ? TEAL_DEEP : RULE}`, fontSize: fs(11) }}>✋ {booklet?.order === "custom" ? "My order" : "Arrange"}</button>
              </div>
            )}
            <PassportBook
              stamps={bookStamps}
              showTiers={!readOnly && !preview}
              visiting={readOnly}
              collectibles={preview ? null : collectibles}
              onOpenCollectible={!readOnly && !preview ? setColOpen : null}
              foundingProgress={!readOnly && !preview ? founding : null}
              holder={holder}
              homeCountry={readOnly ? null : (profile?.home_country || null)}
              countries={statsView.countries || 0}
              totalStamps={stampsView.length}
              onOpenStamp={(id) => ((readOnly || preview) ? setOpenStampId(id) : setActionsId(id))}
              onOpenPhoto={(id, i) => { const st = stampsView.find((s) => s.id === id) || stamps.find((s) => s.id === id); if (st) enlargeStampPhotos(st, i); }}
              renderUnderPage={!preview && blSlug ? (pgStamps) => (
                <BlotterStrip slug={blSlug} stamps={pgStamps} blotter={blotter} ownerView={!readOnly} onChanged={refreshBlotter} />
              ) : null}
            />
            {/* The upload moved: a new member's sits above the book, everyone else's is the bar's Stamp
                button (2026-10-31). The hidden input stays for that card; the nearby switch stays here. */}
            {!readOnly && isAuthenticated && !preview && (
              <div className="text-center mt-4">
                <input ref={uploadRef} type="file" accept="image/*" multiple className="hidden" onChange={onUploadPhotos} />
                {/* Small switch — the same setting as Settings → Virtual Passport → Sense nearby stamps */}
                <button type="button" onClick={toggleSenseNearby} role="switch" aria-checked={senseNearby} aria-label="Sense nearby stamps when the Passport opens"
                  className="mt-3 inline-flex items-center gap-2 rounded-full px-3 py-1.5"
                  style={{ background: "#fff", border: `1px solid ${RULE}`, color: INK3, fontFamily: MONO, fontSize: fs(10.5), letterSpacing: ".06em", textTransform: "uppercase" }}>
                  <span aria-hidden="true" className="relative inline-block rounded-full" style={{ width: 28, height: 16, background: senseNearby ? TEAL_DEEP : "rgba(22,17,13,.18)", transition: "background .15s" }}>
                    <span className="absolute top-[2px] rounded-full" style={{ width: 12, height: 12, background: "#fff", left: senseNearby ? 14 : 2, transition: "left .15s", boxShadow: "0 1px 2px rgba(0,0,0,.25)" }} />
                  </span>
                  Nearby stamps {senseNearby ? "on" : "off"}
                </button>
              </div>
            )}
            {/* Stamps near you, then the Traveler tools door (founder decisions 2B + 6B, 2026-11-20): the
                nearest stampable places from the owned catalog, a tap opens the place; the finders
                (the old Nearby page) sit one tap down behind one honest label. */}
            {!readOnly && isAuthenticated && !preview && (
              <div className="max-w-md mx-auto px-4 mt-6">
                <StampsNearYou unit={nearUnit} onAction={(label) => navigate(createPageUrl(label === "Things to Do" ? "ThingsToDo" : "Home"))} />
                <button type="button" onClick={() => navigate(createPageUrl("Home"))} className="w-full flex items-center gap-3 rounded-[14px] px-3.5 py-3 mt-3 text-left"
                  style={{ background: "#F7F4EC", border: `1px solid ${RULE}`, fontFamily: "inherit" }}>
                  <span className="flex-none w-9 h-9 rounded-full flex items-center justify-center" style={{ background: "#fff" }}><Wrench size={17} color={INK3} strokeWidth={2.1} /></span>
                  <span className="min-w-0 flex-1">
                    <span className="block font-semibold" style={{ color: INK, fontSize: fs(14.5) }}>Traveler tools</span>
                    <span className="block" style={{ color: INK3, fontSize: fs(11.5), lineHeight: 1.35, marginTop: 1 }}>Eat · Coffee · Restrooms · ATMs · Money · Weather · Phrases · Culture</span>
                  </span>
                  <span aria-hidden="true" style={{ color: INK3, fontSize: fs(18) }}>›</span>
                </button>
              </div>
            )}
            {/* City sets — quiet progress chips, never a guilt bar */}
            {!readOnly && !preview && citySets.length > 0 && (
              <div className="max-w-md mx-auto px-4 mt-6">
                <div className="uppercase" style={{ fontFamily: MONO, fontSize: fs(9.5), letterSpacing: ".2em", color: "#8A5410" }}>City sets</div>
                <div className="flex gap-1.5 mt-2 overflow-x-auto" style={{ flexWrap: "nowrap", scrollbarWidth: "none" }}>
                  {citySets.map((cs) => (
                    <span key={cs.city} className="rounded-full px-3 py-1.5" style={{ background: cs.have >= cs.total ? "#2E6B4E" : "#fff", color: cs.have >= cs.total ? "#fff" : INK2, border: `1px solid ${cs.have >= cs.total ? "#2E6B4E" : RULE}`, fontFamily: MONO, fontSize: fs(10.5), letterSpacing: ".05em" }}>
                      {cs.city.toUpperCase()} · {cs.have} OF {cs.total}{cs.have >= cs.total ? " ✓" : ""}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* My luggage — the trunk of earned labels (founder, 2026-09-29:
                passport keeps proof, the trunk keeps play). Derived from the
                stamps above; the photo-real skin auto-upgrades from R2. */}
            {/* Only on your own passport: a visitor meets the owner's trunk on their visit
                page, and the preview mirrors what visitors see. */}
            {/* The book stands alone (founder, 2026-10-19): your luggage and your photo albums live on
                your Profile. A passport someone shared with you (readOnly) — or the preview of what
                visitors see — still carries its photo packets. */}
            {(readOnly || preview) && <PhotoPackets stamps={stampsView} title={readOnly ? "Their photo packets" : "Photo packets"} owner={!readOnly && !preview} albums={booklet?.albums || "passport"} onChanged={load} social={!preview && blSlug ? { slug: blSlug, blotter, onBlotterChanged: refreshBlotter } : null} />}
            {isDev && !readOnly && !preview && (
              <div className="text-center mt-3">
                <button onClick={() => setPreview(true)} className="rounded-full px-4 py-2" style={{ background: "#fff", border: `1px solid ${RULE}`, color: INK2, fontSize: fs(12.5), fontWeight: 600 }}>👁 See a sample passport (admin)</button>
              </div>
            )}
            </>)}
            {/* PHOTOS — the owner's albums, with the City Boards shelf (from the Profile, 2026-10-31). */}
            {!readOnly && !preview && isAuthenticated && stamps.length > 0 && tab === "photos" && (
              <PhotoPackets stamps={stampsView} title="Photo albums" owner albums={booklet?.albums || "passport"} onChanged={load} className=""
                boards={socialTierReady && socialTier !== "teen" && socialTier !== "blocked" ? <><ContributeAlbum /><BoardPostcards /></> : null} />
            )}
            {/* CARDS — City Cards (from Home, 2026-10-31); ?card= and &stamp= open one. */}
            {!readOnly && !preview && isAuthenticated && stamps.length > 0 && tab === "cards" && (
              <CityCardsPage embedded openId={new URLSearchParams(window.location.search).get("card")} openStamp={new URLSearchParams(window.location.search).get("stamp")} />
            )}
          </div>
        )}
      </div>

      {/* Stamp detail — opened by tapping a token on a page */}
      {openStamp && (
        <div onClick={() => setOpenStampId(null)} className="fixed inset-0 z-[9998] flex items-start justify-center p-4 overflow-y-auto"
          style={{ background: "rgba(22,17,13,.55)", backdropFilter: "blur(3px)" }}>
          <div onClick={(e) => e.stopPropagation()} className="w-full" style={{ maxWidth: 380, marginTop: 32, marginBottom: 40 }}>
            <StampCard stamp={openStamp} onChanged={load}
              onEnlarge={(url) => {
                const i = (openStamp.photos || []).findIndex((p) => p.photo_url === url);
                if (i >= 0) enlargeStampPhotos(openStamp, i);
                else setLightbox({ photos: [{ src: url }], index: 0, title: `I was here! ${openStamp.name}`, credit: openStamp.visited_on ? fmtDate(openStamp.visited_on) : null });
              }}
              fromName={holder} homeCity={profile?.home_city} readOnly={readOnly || preview} />
            {/* A city stamp opens that city's board (City Boards, 2026-10-14). */}
            {(() => {
              const city = String(openStamp.city || (openStamp.kind === "city" ? openStamp.name : "") || "").trim();
              if (preview || !boardsOk || !hasBoard(city, openStamp.country)) return null;
              return (
                <button type="button" onClick={() => { setOpenStampId(null); navigate(cityBoardUrl(city, openStamp.country, openStamp.region)); }}
                  className="mt-2 w-full rounded-xl font-semibold flex items-center justify-center gap-2"
                  style={{ minHeight: 44, background: NEUTRAL.airmail, color: NEUTRAL.airmailBlue, border: `1px solid ${NEUTRAL.airmailLine}`, fontSize: fs(13) }}>
                  <Mail size={16} strokeWidth={2} aria-hidden="true" focusable="false" />
                  Postcards from {city}
                </button>
              );
            })()}
            <button onClick={() => setOpenStampId(null)} className="mt-2 w-full rounded-xl py-2.5 font-semibold" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13) }}>Close</button>
          </div>
        </div>
      )}

      {/* Stamp a place — manual city/spot visit stamp */}
      {arranging && (
        <ArrangeSheet stamps={bookStamps} onClose={() => setArranging(false)}
          onSaved={(ids) => { setArranging(false); setBooklet((b) => ({ ...(b || {}), order: "custom", custom: ids })); }} />
      )}
      {tour && <FirstStampsTour onClose={(action) => { markFirstTourSeen(); setTour(false); if (action === "upload") startUpload(); }} />}
      {showStampPlace && <StampPlaceModal preset={stampPreset} onClose={() => { setShowStampPlace(false); setStampPreset(null); }} onDone={(d) => { setShowStampPlace(false); setStampPreset(null); load(); offerShare(d); }} />}
      {sorter && (
        <PhotoSorter key={sorter.n} files={sorter.files} clips={sorter.clips || []} shared={sorter.shared} stamps={stamps}
          onClose={() => setSorter(null)} onChanged={load}
          onContribute={(files, clips) => { setSorter(null); setContrib({ files, clips: clips || [], n: Date.now() }); }}
          onStamp={(items) => { setSorter(null); setStampQueue({ items, i: 0, n: Date.now() }); }} />
      )}
      {contrib && <SharedContributeSheet key={contrib.n} files={contrib.files} clips={contrib.clips} onClose={() => setContrib(null)} />}
      {queued && (
        <StampPlaceModal key={`${stampQueue.n}-${stampQueue.i}`} sharedPhotos={queued.files} placeHint={queued.placeHint} look={queued.look || null}
          queue={stampQueue.items.length > 1 ? { at: stampQueue.i + 1, of: stampQueue.items.length } : null} onSkip={nextInQueue}
          onClose={() => setStampQueue(null)} onDone={(d) => { const last = !stampQueue || stampQueue.i + 1 >= stampQueue.items.length; load(); nextInQueue(); if (last) offerShare(d); }} />
      )}
      <StampEarnedSheet stamp={earned} slug={share?.slug || null} onClose={() => setEarned(null)} onChanged={load} />
      {colOpen ? <CollectibleReward key={colOpen.id} item={colOpen} fresh={false} onClose={() => setColOpen(null)} onSaved={load} /> : null}
      {friendReward ? <CollectibleReward key={friendReward.id} item={friendReward} fresh onClose={() => setFriendReward(null)} onSaved={load} /> : null}

      {/* Friend view: the quiet report door (and the sheet of reasons), and Block */}
      {readOnly && (
        <div className="flex justify-center gap-4 mt-6 mb-2">
          <button type="button" onClick={() => setReporting(true)} aria-haspopup="dialog" style={{ minHeight: 44, padding: "0 6px", background: "none", border: 0, color: INK3, fontSize: fs(11), textDecoration: "underline", textUnderlineOffset: 3 }}>
            Report this passport
          </button>
          {canBlockView && (
            <button type="button" onClick={() => setBlockingView(true)} aria-haspopup="dialog" style={{ minHeight: 44, padding: "0 6px", background: "none", border: 0, color: INK3, fontSize: fs(11), textDecoration: "underline", textUnderlineOffset: 3 }}>
              Block this traveler
            </button>
          )}
        </div>
      )}
      {blockingView && viewPerson && (
        <TravelerSheet person={viewPerson} list={viewList} start="block" report={{ kind: "passport", slug: viewSlug }}
          onClose={() => setBlockingView(false)} onChanged={() => exitView()} />
      )}
      {reporting && (
        <div className="fixed inset-0 z-[9998] flex items-end justify-center" role="dialog" aria-modal="true" aria-label="Report this passport" style={{ background: "rgba(22,17,13,.45)" }} onClick={() => setReporting(false)}>
          <div className="w-full max-w-md rounded-t-[22px] p-5 pb-8" style={{ background: "#FFFCF7" }} onClick={(e) => e.stopPropagation()}>
            <p style={{ fontFamily: SERIF, fontSize: fs(19), color: INK }}>What&apos;s wrong here?</p>
            <div className="flex flex-col gap-2 mt-3">
              {[["minor_safety", "A child's safety"], ["nudity", "Nudity or sexual content"], ["harassment", "Harassment or hate"], ["spam", "Spam or a scam"], ["other", "Something else"]].map(([id, label]) => (
                <button key={id} type="button" onClick={() => sendReport(id)} className="w-full rounded-[12px] py-2.5 font-semibold text-left px-4" style={{ background: "#fff", color: INK2, border: `1px solid ${RULE}`, fontSize: fs(13.5) }}>{label}</button>
              ))}
              <button type="button" onClick={() => setReporting(false)} className="w-full rounded-[12px] py-2.5 font-semibold" style={{ background: "#F6F0E4", color: INK2, fontSize: fs(13) }}>Cancel</button>
            </div>
          </div>
        </div>
      )}

      {/* A place of respect is honored before anything else opens (founder, 2026-10-04) */}
      {memorialAsk && (
        <RespectPlaceSheet stamp={memorialAsk} place={respectPlaceFor(memorialAsk)} onChoose={chooseMemorialArt} onLater={laterMemorial} />
      )}

      {/* Stamp options — one tap on a stamp in the booklet */}
      {actionsStamp && !memorialAsk && (() => { const Sheet = placePage ? PlacePage : StampActions; return (
        <Sheet
          stamp={actionsStamp}
          pages={packBookPages(bookStamps, Math.min(0.94 * window.innerWidth, 440), readFontScale())}
          fits={(a, b) => fitsTogether(a, b, Math.min(0.94 * window.innerWidth, 440), readFontScale())}
          readOnly={readOnly || preview}
          onClose={() => setActionsId(null)}
          onChanged={load}
          onDetails={() => { setActionsId(null); setOpenStampId(actionsStamp.id); }}
          onEnlarge={(i) => enlargeStampPhotos(actionsStamp, i)}
        />
      ); })()}

      {/* Where you are right now — an attraction or airport you can stamp */}
      {!readOnly && !preview && isAuthenticated && !loading && senseNearby && (
        <NearbyStampPrompt key="nearby" stamps={stamps} onStamped={async (id) => { await load(); if (id) setActionsId(id); }} />
      )}

      {/* Memory photos, full screen: swipe through, × or swipe down to close */}
      <PhotoLightbox
        photos={lightbox?.photos}
        index={lightbox ? lightbox.index : null}
        onClose={() => setLightbox(null)}
        onIndexChange={(i) => setLightbox((l) => (l ? { ...l, index: i } : l))}
        title={lightbox?.title}
        credit={lightbox?.credit}
        renderFooter={lightbox?.social && !preview ? (ph) => (
          <PhotoFooter key={ph.id} photo={ph} slug={blSlug} blotter={blotter} ownerView={!readOnly} onChanged={refreshBlotter}
            onCaption={(id, caption) => {
              setLightbox((l) => (l ? { ...l, photos: l.photos.map((x) => (x.id === id ? { ...x, caption } : x)) } : l));
              setStamps((prev) => prev.map((st) => (st.photos?.some((x) => x.id === id) ? { ...st, photos: st.photos.map((x) => (x.id === id ? { ...x, caption } : x)) } : st)));
            }} />
        ) : null}
      />
    </div>
  );
}
