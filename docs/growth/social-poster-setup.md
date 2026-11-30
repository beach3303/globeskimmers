# The social poster — setup (2026-11-30)

The worker posts the stamp of the day to Facebook, Instagram, X and LinkedIn by itself, every day at 8:00 in the
morning Manila time (4:00 PM the day before in Los Angeles, winter). The queue is `site/sotd/queue.json` (a week at a
time; Claude refills it each Saturday) and the images sit beside it. A channel with no token is skipped; a failed post
tries three times and then rings your bell with the reason. Nothing here needs Replit, and the worker never holds a
password: each channel gets one token you create, stored as a worker secret with the command you already use.

Each secret is set from the repo on your Mac, one line, then paste the value when asked:

```
npx wrangler secret put META_PAGE_TOKEN
```

## 1. Facebook Page + Instagram (one token for both) — about 20 minutes
Needs: the GlobeSkimmers Page, and the Instagram account switched to Professional and linked to that Page
(Instagram app → Settings → Account type and tools → Switch to professional; then Page settings → Linked accounts).

1. developers.facebook.com → My Apps → Create app → type **Business** → name "GlobeSkimmers poster" → create.
2. In the app: Add product → **Instagram** (Instagram Graph API) and **Facebook Login for Business**. Leave the app in
   Development mode: it can post to Pages and Instagram accounts you administer without App Review.
3. business.facebook.com → Settings → Users → **System users** → Add → name "poster", role Admin → **Add assets**: the
   GlobeSkimmers Page (Full control) and the Instagram account → **Generate token**: pick the poster app, expiry
   **Never**, permissions `pages_manage_posts`, `pages_read_engagement`, `instagram_basic`, `instagram_content_publish`
   → Generate → copy. That is `META_PAGE_TOKEN`.
4. The two ids. Open https://developers.facebook.com/tools/explorer, paste the token, run `me/accounts` → the Page's
   `id` is `META_PAGE_ID`. Then run `<that id>?fields=instagram_business_account` → the inner `id` is `META_IG_USER_ID`.
5. Three secrets: `META_PAGE_TOKEN`, `META_PAGE_ID`, `META_IG_USER_ID`.

## 2. X — about 10 minutes
1. developer.x.com → sign in as @GlobeSkimmersHQ → Free plan → create a project and an app ("GlobeSkimmers poster").
2. App settings → **User authentication settings** → Set up: App permissions **Read and write**, type Web App,
   callback `https://globeskimmers.io/`, website `https://globeskimmers.io` → Save.
3. **Keys and tokens** → API Key and Secret (regenerate if they predate step 2) = `X_API_KEY`, `X_API_SECRET`;
   Access Token and Secret for your account (generate after step 2, it must say "Read and Write") = `X_ACCESS_TOKEN`,
   `X_ACCESS_SECRET`.
4. Four secrets. The free plan allows about 500 posts a month; we use 30.

## 3. LinkedIn — about 15 minutes, posts as you (the Page needs LinkedIn's approval)
1. linkedin.com/developers → Create app → name "GlobeSkimmers poster", LinkedIn Page: the GlobeSkimmers Page
   (create the free Company Page first if you have not), app logo → create. Verify the app from the Page (Settings tab
   → Verify → the Page admin approves).
2. Products tab → request **Share on LinkedIn** and **Sign In with LinkedIn using OpenID Connect** (both are granted on
   the spot).
3. Auth tab → add redirect URL `https://globeskimmers.io/` → note Client ID and Secret. Then open this URL in the
   browser (replace CLIENT_ID), approve, and copy the `code` from the address bar you land on:
   `https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id=CLIENT_ID&redirect_uri=https%3A%2F%2Fglobeskimmers.io%2F&scope=openid%20profile%20w_member_social`
4. Exchange the code within 30 minutes (one curl, in the terminal; replace the three values):
   `curl -s -X POST https://www.linkedin.com/oauth/v2/accessToken -d grant_type=authorization_code -d code=CODE -d client_id=CLIENT_ID -d client_secret=CLIENT_SECRET -d redirect_uri=https://globeskimmers.io/`
   → `access_token` is `LINKEDIN_TOKEN` (lasts 60 days; repeat steps 3–4 then).
5. Your member URN: `curl -s https://api.linkedin.com/v2/userinfo -H "Authorization: Bearer TOKEN"` → `sub` →
   `LINKEDIN_AUTHOR_URN` = `urn:li:person:<sub>`.
6. Two secrets. To post as the **Page** instead, apply for the Community Management API in the app's Products tab
   (LinkedIn reviews it, usually a few weeks); then the URN becomes `urn:li:organization:<page id>` and the token needs
   `w_organization_social`.

## 4. Test it, the first day
The first queued day is 2026-12-01 (Boracay). The cron fires on the hour; once it is past 8:00 AM Manila and the
secrets are in, the next full hour posts. To post right now instead, open Admin in the app and Claude adds a
"Post today's stamp" button on request; until then the hourly run is the test. Every post or failure rings your bell.

## What it is, and is not
Thirty posts a month on four channels for nothing but the token setup. It keeps the channels alive and gives you a daily
image to share into groups by hand. It does not reach new people by itself at today's follower counts: the installs
come from the creator messages, the group posts you make as a member, and the in-person tables. This buys back the hour
a day those need.
