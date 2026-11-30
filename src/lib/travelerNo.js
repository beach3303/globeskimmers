// Traveler numbers (founder, 2026-11-30, the rarity plan): a verified stamp carries traveler_no, the member's
// place in line at that place, and travelers, how many members hold a number there. The database assigns the
// number; the worker attaches the count (ppTravelers). These helpers only word it. Numbers, never names.

export const ordinal = (n) => {
  const v = Math.abs(Number(n) || 0) % 100, s = ["th", "st", "nd", "rd"];
  return `${n}${s[(v - 20) % 10] || s[v] || s[0]}`;
};

// Kinds that print a number: places. A country's flag and an airport's postmark stay clean.
export const numbersFor = (stamp) => !!stamp && stamp.kind !== "country" && stamp.kind !== "airport" && stamp.kind !== "state" && Number.isFinite(+stamp.traveler_no) && +stamp.traveler_no > 0;

// On the stamp's page: "First traveler here · 37 so far" / "Traveler № 12 · 37 so far".
export function travelerLine(stamp) {
  if (!numbersFor(stamp)) return null;
  const n = +stamp.traveler_no, total = Number.isFinite(+stamp.travelers) ? +stamp.travelers : null;
  const head = n === 1 ? "First traveler here" : `Traveler № ${n}`;
  return total && total > 1 ? `${head} · ${total} so far` : head;
}

// On the earned sheet: "You're the first traveler to stamp Lake Holon." / "You're the 12th traveler to stamp Lake Holon."
export function earnedLine(stamp) {
  if (!numbersFor(stamp)) return null;
  const n = +stamp.traveler_no;
  return `You're the ${n === 1 ? "first" : ordinal(n)} traveler to stamp ${stamp.name}.`;
}

// Under a place in the nearby prompt: "Nobody has stamped this yet · be the first" / "3 travelers so far · be the 4th".
export function nearbyLine(travelers) {
  if (!Number.isFinite(+travelers)) return null;
  const n = +travelers;
  if (n <= 0) return "Nobody has stamped this yet · be the first";
  return `${n} traveler${n === 1 ? "" : "s"} so far · be the ${ordinal(n + 1)}`;
}
