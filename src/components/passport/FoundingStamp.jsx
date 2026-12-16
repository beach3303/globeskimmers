import React, { useId } from "react";

// The Founding stamp (founder, 2026-12-16: "I love it… make it feel exclusive: the first thousand
// innovators only"). Member numbers 1–1,000 only. It inks itself onto page one of the passport with the
// member's number once five different places are stamped, one of them verified; it never expires and
// nobody can take it off the page. Drawn here, not a file: the number changes per member. The same
// worn-ink language as the passport stamps and the Seal — a double ring, the name of the thing around
// the top, the cohort around the bottom, the number big in the middle, the year in Roman numerals.
export const FOUNDING_LINE = "The first thousand innovators only";
export const FOUNDING_CAP = 1000;

const SERIF = '"Instrument Serif", "Iowan Old Style", Georgia, serif';
const MONO = '"JetBrains Mono", ui-monospace, Menlo, monospace';

// 2026 → MMXXVI
export function romanYear(y) {
  const n = Number(y) || new Date().getFullYear();
  const map = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
  let v = n, out = "";
  for (const [k, r] of map) while (v >= k) { out += r; v -= k; }
  return out;
}

export default function FoundingStamp({ number, year, ink = "#243447", size = 120, tilt = -6, style = {} }) {
  const uid = useId().replace(/:/g, "");
  const noise = `fsn${uid}`, wear = `fsw${uid}`, top = `fst${uid}`, bottom = `fsb${uid}`;
  const n = Math.max(1, Math.min(FOUNDING_CAP, Number(number) || 0));
  const digits = String(n).length;
  const numSize = digits >= 4 ? 40 : 48;
  const label = `Founding stamp No. ${n}, ${romanYear(year)}. ${FOUNDING_LINE}.`;
  return (
    <svg viewBox="0 0 200 200" width={size} height={size} role="img" aria-label={label}
      style={{ display: "block", overflow: "visible", transform: `rotate(${tilt}deg)`, mixBlendMode: "multiply", filter: "drop-shadow(0 3px 6px rgba(7,27,51,.18))", ...style }}>
      <defs>
        {/* Ink wear: a sparse speckle of paper showing through, the way a real rubber stamp lands. */}
        <filter id={noise} x="0" y="0" width="200" height="200" filterUnits="userSpaceOnUse">
          <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed="17" result="t" />
          <feColorMatrix in="t" type="luminanceToAlpha" result="a" />
          <feComponentTransfer in="a"><feFuncA type="discrete" tableValues="0 0 0 0 0 0 0 1 1 1" /></feComponentTransfer>
        </filter>
        <mask id={wear} maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200">
          <rect width="200" height="200" fill="#fff" />
          <rect width="200" height="200" fill="#000" filter={`url(#${noise})`} />
        </mask>
        {/* Both run left to right: clockwise over the top (tops outward), counter-clockwise under the
            bottom (tops inward), so both read upright. The bottom baseline sits further out so the two
            bands of letters are the same distance from the rings. */}
        <path id={top} d="M 26 100 A 74 74 0 0 1 174 100" />
        <path id={bottom} d="M 16 100 A 84 84 0 0 0 184 100" />
      </defs>
      <g mask={`url(#${wear})`} fill={ink} stroke={ink} opacity=".93">
        <circle cx="100" cy="100" r="95" fill="none" strokeWidth="3" />
        <circle cx="100" cy="100" r="87" fill="none" strokeWidth="1.2" />
        <circle cx="100" cy="100" r="59" fill="none" strokeWidth="1.6" />
        <g stroke="none" fontFamily={MONO} fontWeight="700">
          <text fontSize="12.5" letterSpacing="2.4" textLength="150" lengthAdjust="spacing">
            <textPath href={`#${top}`} startOffset="50%" textAnchor="middle">FOUNDING SKIMMER</textPath>
          </text>
          <text fontSize="10.6" letterSpacing="1.4" textLength="196" lengthAdjust="spacing">
            <textPath href={`#${bottom}`} startOffset="50%" textAnchor="middle">FIRST THOUSAND INNOVATORS</textPath>
          </text>
        </g>
        {/* Four-point stars where the two arcs meet, at nine and three o'clock. */}
        <path stroke="none" d="M 26 93 L 27.8 98.2 L 33 100 L 27.8 101.8 L 26 107 L 24.2 101.8 L 19 100 L 24.2 98.2 Z" />
        <path stroke="none" d="M 174 93 L 175.8 98.2 L 181 100 L 175.8 101.8 L 174 107 L 172.2 101.8 L 167 100 L 172.2 98.2 Z" />
        <g stroke="none" textAnchor="middle">
          <text x="100" y="76" fontFamily={MONO} fontSize="9.5" letterSpacing="2" fontWeight="700">No.</text>
          <text x="100" y={digits >= 4 ? 117 : 120} fontFamily={SERIF} fontSize={numSize} fontWeight="700" letterSpacing="-1">{n}</text>
          <text x="100" y="139" fontFamily={MONO} fontSize="9" letterSpacing="2.6" fontWeight="700">{romanYear(year)}</text>
        </g>
      </g>
    </svg>
  );
}
