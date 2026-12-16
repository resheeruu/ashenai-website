# AshenAI Dashboard

The dashboard is served by Cloudflare Pages at https://ashenai-website.pages.dev/dashboard/. Its browser API uses same-origin Pages Functions so the Discord session cookie remains first-party on the Pages hostname.

## Production routing

- Browser API base: `window.location.origin` (configured in `config.js`).
- `/auth/*` and `/api/*` are forwarded by Cloudflare Pages Functions to `https://ashenai-dashboard-api-proxy.master-russel159.workers.dev`.
- The Worker routes requests through the `DashboardRelay` Durable Object.
- Wispbyte's bot process opens an authenticated outbound WebSocket to the Worker at `/_internal/agent`. The shared `TUNNEL_UPDATE_SECRET` is sent as a bearer token and is never exposed to browser code.
- The Durable Object forwards requests over that live connection to the bot's API on `127.0.0.1:9002`; the API is not bound to a public interface.
- Discord OAuth callback: `https://ashenai-website.pages.dev/auth/discord/callback`.

This relay uses the existing `pages.dev` and `workers.dev` addresses. It does not depend on a Cloudflare Quick Tunnel, temporary `trycloudflare.com` hostname, purchased domain, or public bot API port.

## Wispbyte environment

- `API_HOST=127.0.0.1`
- `API_PORT=9002`
- `DASHBOARD_API_BASE_URL=https://ashenai-website.pages.dev`
- `DISCORD_OAUTH_REDIRECT_URI=https://ashenai-website.pages.dev/auth/discord/callback`
- `DASHBOARD_WEB_ORIGIN=https://ashenai-website.pages.dev`
- `DASHBOARD_ORIGINS=https://ashenai-website.pages.dev`
- `TUNNEL_UPDATE_SECRET`: must match the Cloudflare Worker secret.

Do not expose or commit secret values. The production Worker must retain its `DASHBOARD_RELAY` Durable Object binding and `TUNNEL_UPDATE_SECRET` secret.

## Authentication and data handling

- Discord OAuth uses Authorization Code + PKCE S256 and the `identify` and `guilds` scopes.
- State is validated server-side; sessions use opaque cookies and server-side token hashes.
- Cookies are HttpOnly, Secure, SameSite=None and host-only on the Pages origin.
- `GET /api/v1/me` returns the signed-in Discord identity and CSRF token.
- Discord access and refresh tokens are encrypted at rest and never returned to the browser.
- Mutations require the server-issued CSRF token and repeat Discord permission checks where guild permissions are involved.
- Personal provider keys are tested server-side, encrypted at rest, and never returned to the browser.
- Dashboard provider requests use the separate personal-key runtime and never fall back to the operator's global Discord key.

## Implemented workflows

- Account identity, provider/model overview, usage aggregates returned by the API, and safe saved-key metadata.
- Personal provider add/test/remove.
- Manageable Discord server discovery and supported server settings, including response-channel restrictions, QOTD channel, Key Guard, auto-thread, personality, system prompt, lore, and per-channel personas.
- Private template creation and editing with schema validation and owner isolation.
- Public template submission/review, publishing, version snapshots/restoration, favorites, ratings, reviews, reports, and creator notifications.
- Discord template import from direct `discord.new` links/codes and supported individual Xenon / DiscordTemplates.me detail URLs.
- Personal-key-only AI template suggestions and playground.
- Preview-first server template installation, installation history, and rollback of supported changes.

The API and UI enforce authentication independently. Unauthenticated dashboard pages show a Discord sign-in prompt and lock controls that can write or change data. Backend authorization remains authoritative even if a client-side control is bypassed.

## Preview-only and known limitations

- Usage history and provider performance charts are not collected yet; the Insights page intentionally shows an unavailable-state message rather than sample statistics.
- Legacy model, personality, character, privacy, and owner-metrics mockups remain read-only until their APIs are implemented.
- The marketplace links to external template galleries; it does not embed their gallery search/index. Import uses individual public detail URLs.
- The native importer supports only AshenAI's declarative schema. Unsupported Discord structures and permission overrides are reported or omitted; imported code is never executed.
- A real user sign-in and account-owned mutation flow must still be verified in a browser after the owner completes Discord OAuth. Never use a real provider key as a synthetic test credential.

## Local validation

Run `python3 scripts/check_site.py` from the repository root to validate local HTML and CSS asset references. This does not test JavaScript runtime behavior or live API integration.
