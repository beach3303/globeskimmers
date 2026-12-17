import React from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "@/lib/AuthContext";
import { isAdminEmail } from "@/lib/admins";
import { createPageUrl } from "@/utils";

// Explore — the globe, a tab in the bottom bar (founder, 2026-12-16: "put it in a bottom dashboard so that we get ready
// to act like it would be on other people's phones"). The page is the website's /explore/ (one codebase: the globe, its
// data and the stamp thumbs live on globeskimmers.io and R2, so the app bundle stays small) framed between the brand
// banner and the pill. Admins only for now — the tab is hidden from everyone else and the address lands on the
// Passport; when it opens to members, drop the `admin` flag on the tab and the gate below.
const EXPLORE_URL = "https://globeskimmers.io/explore/?app=1";

export default function Explore() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const admin = isAdminEmail(user?.email);
  React.useEffect(() => { if (user && !admin) navigate(createPageUrl("Passport"), { replace: true }); }, [user, admin, navigate]);
  if (!admin) return null;
  return (
    <div style={{ position: "fixed", left: 0, right: 0, top: "calc(50px + env(safe-area-inset-top, 0px))", bottom: "calc(98px + env(safe-area-inset-bottom, 0px))", zIndex: 10, background: "#0f1722" }}>
      <iframe title="Explore the globe" src={EXPLORE_URL} allow="geolocation" style={{ width: "100%", height: "100%", border: 0, display: "block", background: "#0f1722" }} />
    </div>
  );
}
