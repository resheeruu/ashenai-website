# Dashboard status and integration requirements

## Current integration

The static dashboard is deployed on Cloudflare Pages at
https://ashenai-website.pages.dev. The AshenAI bot provides the authenticated
Discord OAuth and read-only dashboard API. Cloudflare Pages Functions proxy
/auth/* and /api/* through the stable dashboard gateway Worker, keeping session
cookies first-party on the Pages hostname. The gateway Worker uses an
authenticated Cloudflare Quick Tunnel to reach the Wispbyte API listener.

## Live capabilities

- Discord OAuth Authorization Code flow with PKCE S256 and one-time state.
- Server-side sessions with opaque random cookies; only SHA-256 token hashes are
  stored in SQLite.
- HttpOnly, Secure, SameSite=None, host-only session and state cookies.
- GET /api/v1/me returns the authenticated Discord profile and CSRF token.
- GET /api/v1/dashboard/overview returns per-user provider/model settings,
  daily and seven-day usage aggregates, and safe key metadata.
- GET /api/v1/dashboard/keys returns saved-key metadata only.
- GET /api/v1/dashboard/settings returns the user's current read-only settings.
- POST /api/v1/logout requires the CSRF token and revokes the session.
- CORS is credentialed and restricted to configured dashboard origins.
- The browser never receives Discord OAuth tokens or provider API key values.

## Preview-only capabilities

The remaining dashboard pages and controls are not fully wired to write APIs.
Do not treat sample usage charts, streaks, server configuration, character
settings, or owner-only metrics as live data. Unfinished controls remain
disabled. Do not enter real API keys into preview forms.

## Production requirements still outstanding

1. Register the exact Discord OAuth callback URL in the Developer Portal:
   https://ashenai-website.pages.dev/auth/discord/callback
2. Verify the Wispbyte Quick Tunnel is running and its current HTTPS origin is
   published to the dashboard gateway Worker's KV namespace.
3. Run browser end-to-end checks for login, callback, session persistence,
   overview, key metadata, logout, CORS, and mobile cookie behaviour.
4. Implement authenticated write endpoints before enabling model, personality,
   character, privacy, server, or owner controls.
5. Add integration tests for cross-user access denial, CSRF, session expiry,
   encrypted credential lifecycle, and guild permission checks.

## Hosting split

Cloudflare Pages serves the dashboard and same-origin proxy routes. Cloudflare
Workers provides the stable public gateway. Wispbyte runs the Discord bot, API,
SQLite database, and Quick Tunnel process. The temporary Quick Tunnel hostname
is never exposed to browser code or used as the OAuth redirect.


## Community Builder and BYOK implementation status (2026-12-16)

Implemented in source, pending live integration verification:

- Private template CRUD with strict schema validation and additive SQLite storage.
- Template Marketplace and Template Studio pages for private drafts.
- OAuth `guilds` scope, encrypted short-lived access-token storage, live Discord guild lookup, Manage Server/Administrator filtering, and bot-installed guild filtering.
- My Servers page backed by the live guild endpoint.
- Server configuration GET/PUT APIs recheck current Discord permissions and expose only existing allowed-channel, Key Guard, auto-thread and lore settings. No Discord channels or roles are created/deleted by these settings endpoints.
- My Servers cards link to the live server settings editor.
- Personal provider add/test/save and delete endpoints with AES-GCM encrypted storage.
- Personal-key-only Playground endpoint and Template Studio chat test UI; stored keys are decrypted only server-side for the authenticated user.
- Dashboard provider tests use a separate runtime and require `DASHBOARD_BIFROST_VIRTUAL_KEY` when Bifrost is enabled; no global Discord key fallback.
- Cloudflare Pages proxy now forwards PUT and DELETE as required by template updates/deletes.

Not yet implemented: public marketplace publishing/reviews/moderation, Xenon/DiscordTemplates import adapters, AI suggestions/Playground, per-server provider binding, complete server settings writes, preview-first Discord reconciliation/snapshots/rollback, and full end-to-end live Discord verification.

The dashboard requires users to re-authorize Discord after the new `guilds` scope is introduced. Do not treat the source changes as live production deployment until the bot and Pages deployment have been released and verified.
