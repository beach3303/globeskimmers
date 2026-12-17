import React from "react";
import { useNavigate } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { useAuth } from "@/lib/AuthContext";
import { isAdminEmail } from "@/lib/admins";
import { createPageUrl } from "@/utils";

// Explore — the globe (founder, 2026-12-16: "lets work on putting the globe in the mobile phones. but first put it on
// admin only"). The page is the website's /explore/ (one codebase: the globe, its data and the stamp thumbs live on
// globeskimmers.io and R2, so the app bundle stays small) framed full-screen, with the app's own back bar. Admins only
// for now: anyone else lands on their Passport. When it opens to members it gets a tab in the bar, not this gate.
const EXPLORE_URL = "https://globeskimmers.io/explore/?app=1";

export default function Explore() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const admin = isAdminEmail(user?.email);
  React.useEffect(() => { if (user && !admin) navigate(createPageUrl("Passport"), { replace: true }); }, [user, admin, navigate]);
  if (!admin) return null;
  return (
    <div style={{ position: "fixed", inset: 0, zIndex: 60, display: "flex", flexDirection: "column", background: "#0f1722" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 10, padding: "calc(env(safe-area-inset-top, 0px) + 8px) 12px 8px", color: "#f3efe6", background: "#0f1722", borderBottom: "1px solid rgba(255,255,255,.08)" }}>
        <button type="button" onClick={() => navigate(-1)} aria-label="Back" style={{ display: "flex", alignItems: "center", justifyContent: "center", width: 36, height: 36, borderRadius: 18, border: 0, background: "rgba(255,255,255,.08)", color: "inherit" }}>
          <ArrowLeft size={20} />
        </button>
        <div style={{ fontWeight: 700, fontSize: 15 }}>Explore</div>
        <div style={{ marginLeft: "auto", fontFamily: "ui-monospace, Menlo, monospace", fontSize: 10, letterSpacing: ".12em", textTransform: "uppercase", opacity: .7 }}>Admin preview</div>
      </div>
      <iframe title="Explore the globe" src={EXPLORE_URL} allow="geolocation" style={{ flex: 1, width: "100%", border: 0, background: "#0f1722" }} />
    </div>
  );
}
