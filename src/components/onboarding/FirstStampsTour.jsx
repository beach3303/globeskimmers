// FirstStampsTour — three pages a new member sees once, before their first stamp (founder,
// 2026-11-30: "give first time users a 3 page pop up"): airports, border crossings, landmarks.
// Each page shows the real stamp on a passport page and loose beside it, drawn by the same
// components the booklet uses (AirportStamp, LandStamp, the stamp art), so the promise and the
// product are the same picture. Shown by the Passport when it loads with no stamps and the
// tour has not been seen on this phone (FIRST_TOUR_KEY). The member swipes (or taps Next) from page
// to page; only the last page closes it (founder, 2026-11-30: "the pop up close when user closes
// the last pop up page"), by its Close or by the button that opens the photo picker.
//
//   <FirstStampsTour onClose={(action) => …} />   action: "upload" from the last page's button, else undefined
import React, { useRef, useState } from "react";
import AirportStamp from "@/components/passport/AirportStamp";
import LandStamp from "@/components/passport/LandStamp";
import { stampArtUrl } from "@/lib/stampArt";
import { fs } from "@/components/redesign/constants";
import { useDismissable } from "@/lib/dismissStack";
import { localISODate } from "@/lib/localDate";

export const FIRST_TOUR_KEY = "gs_first_stamps_tour_v1";
export const firstTourSeen = () => { try { return localStorage.getItem(FIRST_TOUR_KEY) === "1"; } catch { return true; } };
export const markFirstTourSeen = () => { try { localStorage.setItem(FIRST_TOUR_KEY, "1"); } catch { /* fine */ } };

const SERIF = '"Instrument Serif", "Iowan Old Style", Georgia, serif';
const MONO = '"JetBrains Mono", ui-monospace, Menlo, monospace';
const IVORY = "#FFFCF7", CREAM = "#FBF6EC", INK = "#16110D", INK2 = "#3A3128", INK3 = "#736657", STAMP = "#B0472F", NAVY = "#0C2B50", RULE = "#EADFC9";

// A passport page: cream paper with a page number, the stamp on it, a caption under.
function Page({ children, caption, n }) {
  return (
    <div style={{ position: "relative", width: 236, minHeight: 300, background: CREAM, border: `1px solid ${RULE}`, borderRadius: 12, padding: "22px 14px 30px", boxShadow: "0 14px 30px -18px rgba(22,17,13,.45)", display: "flex", flexDirection: "column", alignItems: "center" }}>
      {children}
      {caption}
      <span style={{ position: "absolute", right: 12, bottom: 8, fontFamily: MONO, fontSize: 10, color: INK3 }}>{n}</span>
    </div>
  );
}
// A loose stamp beside the page, tilted.
const Loose = ({ style, children }) => <div style={{ position: "absolute", filter: "drop-shadow(0 6px 10px rgba(22,17,13,.18))", ...style }}>{children}</div>;
// Three small "memory" tiles: a sky, a sea, a hill — drawn, so the page owes nothing to a photo service.
const Memory = ({ a, b, c }) => (
  <svg width="54" height="54" viewBox="0 0 54 54" style={{ borderRadius: 8, border: "1px solid rgba(22,17,13,.1)" }} aria-hidden="true">
    <rect width="54" height="54" fill={a} /><circle cx="40" cy="14" r="6" fill="#F3D27A" opacity=".9" />
    <path d="M0 34 Q14 24 27 32 T54 30 V54 H0 Z" fill={b} /><path d="M0 44 Q20 38 54 46 V54 H0 Z" fill={c} />
  </svg>
);

export default function FirstStampsTour({ onClose }) {
  const [i, setI] = useState(0);
  const today = localISODate();
  const close = (action) => onClose && onClose(action);
  useDismissable(true, () => close());
  const x0 = useRef(null);
  const onTouchStart = (e) => { x0.current = e.touches?.[0]?.clientX ?? null; };
  const onTouchEnd = (e) => {
    const x1 = e.changedTouches?.[0]?.clientX; if (x0.current == null || x1 == null) return;
    const d = x1 - x0.current; x0.current = null;
    if (d < -40 && i < 2) setI(i + 1); else if (d > 40 && i > 0) setI(i - 1);
  };
  const pages = [
    {
      k: "Airports", h: <>Every airport <em style={{ color: STAMP }}>has a stamp.</em></>,
      p: "Land anywhere, domestic or international, and open the passport at the gate. The arrival stamp is yours, dated the day you landed.",
      art: (
        <div style={{ position: "relative", width: 330, height: 330 }}>
          <div style={{ position: "absolute", left: 47, top: 8 }}>
            <Page n={4} caption={<div style={{ marginTop: 10, textAlign: "center" }}><div style={{ fontFamily: MONO, fontSize: 10.5, letterSpacing: ".12em", textTransform: "uppercase", color: INK2 }}>Arrived · Manila</div><div style={{ fontFamily: SERIF, fontSize: 17, color: INK, marginTop: 2 }}>Today</div></div>}>
              <AirportStamp iata="MNL" city="Manila" country="Philippines" countryCode="PH" date={today} direction="arrival" width={200} />
            </Page>
          </div>
          <Loose style={{ left: -14, bottom: 6, transform: "rotate(-8deg)" }}><AirportStamp iata="LAX" city="Los Angeles" country="United States" countryCode="US" date={today} direction="departure" width={150} /></Loose>
          <Loose style={{ right: -10, top: -6, transform: "rotate(7deg)" }}><AirportStamp iata="CDG" city="Paris" country="France" countryCode="FR" date={today} direction="arrival" width={128} /></Loose>
        </div>
      ),
    },
    {
      k: "Borders", h: <>Cross a border by <em style={{ color: STAMP }}>land, sea or air.</em></>,
      p: "A state line, a ferry, a flight: the crossing stamp lands with the date and the direction, entry or exit. Immigration stopped stamping. We didn't.",
      art: (
        <div style={{ position: "relative", width: 330, height: 330 }}>
          <div style={{ position: "absolute", left: 47, top: 8 }}>
            <Page n={7} caption={<div style={{ marginTop: 10, textAlign: "center" }}><div style={{ fontFamily: MONO, fontSize: 10.5, letterSpacing: ".12em", textTransform: "uppercase", color: INK2 }}>Entered · Philippines</div><div style={{ fontFamily: SERIF, fontSize: 17, color: INK, marginTop: 2 }}>Today</div></div>}>
              <LandStamp template="country" name="Philippines" countryCode="PH" via="air" code="MNL" direction="arrival" date={today} width={200} />
            </Page>
          </div>
          <Loose style={{ left: -16, bottom: 10, transform: "rotate(-7deg)" }}><LandStamp template="state" name="Nevada" countryCode="US" direction="arrival" date={today} width={150} /></Loose>
          <Loose style={{ right: -8, top: -4, transform: "rotate(6deg)" }}><LandStamp template="country" name="Mexico" countryCode="MX" direction="arrival" date={today} width={136} /></Loose>
        </div>
      ),
    },
    {
      k: "Landmarks", h: <>The places worth remembering <em style={{ color: STAMP }}>have stamps.</em></>,
      p: "Hundreds of famous places, and the spots hiding in plain sight near your hometown. Be there, or upload a photo you took there, and the stamp keeps the day with your photos pinned under it.",
      art: (
        <div style={{ position: "relative", width: 330, height: 330 }}>
          <div style={{ position: "absolute", left: 47, top: 4 }}>
            <Page n={12} caption={
              <div style={{ marginTop: 6, textAlign: "center" }}>
                <div style={{ fontFamily: SERIF, fontStyle: "italic", fontSize: 19, color: STAMP, transform: "rotate(-6deg)" }}>I was here!</div>
                <div style={{ fontFamily: MONO, fontSize: 10, letterSpacing: ".1em", textTransform: "uppercase", color: "#4B2E83", marginTop: 2 }}>Visited Manila, Philippines</div>
                <div style={{ display: "flex", gap: 6, justifyContent: "center", marginTop: 8 }}><Memory a="#CFE3F0" b="#7FB3C9" c="#D9C9A3" /><Memory a="#F6D9C2" b="#E7A277" c="#8E6B4F" /><Memory a="#DDEBD4" b="#8FB58A" c="#5D7F56" /></div>
              </div>}>
              <img src={stampArtUrl("Intramuros", { country: "PH" })} alt="" width={160} height={160} style={{ width: 160, height: 160, objectFit: "contain", transform: "rotate(-3deg)" }} />
            </Page>
          </div>
          <Loose style={{ left: -14, bottom: -10, transform: "rotate(-9deg)" }}><img src={stampArtUrl("Boracay", { country: "PH" })} alt="" width={118} height={118} style={{ width: 118, height: 118, objectFit: "contain" }} /></Loose>
          <Loose style={{ right: -4, top: -8, transform: "rotate(7deg)" }}><img src={stampArtUrl("Great Wall of China", { country: "CN" })} alt="" width={112} height={112} style={{ width: 112, height: 112, objectFit: "contain" }} /></Loose>
        </div>
      ),
    },
  ];
  const pg = pages[i];
  return (
    <div role="dialog" aria-modal="true" aria-labelledby="gs-tour-h" className="fixed inset-0 z-[10006] flex flex-col" style={{ background: IVORY, color: INK, paddingTop: "env(safe-area-inset-top)", paddingBottom: "env(safe-area-inset-bottom)" }} onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}>
      <div className="flex items-center justify-between" style={{ padding: "14px 20px 0" }}>
        <div style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".2em", textTransform: "uppercase", color: STAMP, fontWeight: 700 }}>{i + 1} of 3 · {pg.k}</div>
        {i === 2
          ? <button type="button" onClick={() => close()} aria-label="Close" style={{ width: 36, height: 36, borderRadius: 18, background: "#fff", border: `1px solid ${RULE}`, font: "inherit", fontSize: fs(18), lineHeight: 1, color: INK2 }}>×</button>
          : <span style={{ fontFamily: MONO, fontSize: fs(10), letterSpacing: ".12em", textTransform: "uppercase", color: INK3 }}>Swipe →</span>}
      </div>
      <div className="flex-1 flex flex-col items-center justify-center" style={{ padding: "0 20px", minHeight: 0 }}>
        <div style={{ height: 330 }}>{pg.art}</div>
        <h2 id="gs-tour-h" style={{ margin: "26px 0 0", fontFamily: SERIF, fontWeight: 400, fontSize: fs(29), lineHeight: 1.05, textAlign: "center", maxWidth: 340 }}>{pg.h}</h2>
        <p style={{ margin: "10px 0 0", fontSize: fs(14.5), lineHeight: 1.5, color: INK2, textAlign: "center", maxWidth: 340 }}>{pg.p}</p>
      </div>
      <div style={{ padding: "0 20px 18px" }}>
        <div className="flex justify-center" style={{ gap: 7, marginBottom: 14 }} aria-hidden="true">
          {[0, 1, 2].map((d) => <span key={d} style={{ width: d === i ? 20 : 7, height: 7, borderRadius: 4, background: d === i ? NAVY : "rgba(22,17,13,.18)", transition: "width .2s" }} />)}
        </div>
        {i < 2
          ? <button type="button" onClick={() => setI(i + 1)} className="w-full font-bold" style={{ minHeight: 52, borderRadius: 14, background: NAVY, color: IVORY, border: 0, fontSize: fs(15.5), fontFamily: "inherit" }}>Next</button>
          : <button type="button" onClick={() => close("upload")} className="w-full font-bold" style={{ minHeight: 52, borderRadius: 14, background: STAMP, color: "#fff", border: 0, fontSize: fs(15.5), fontFamily: "inherit" }}>Upload a photo from your last trip</button>}
      </div>
    </div>
  );
}
