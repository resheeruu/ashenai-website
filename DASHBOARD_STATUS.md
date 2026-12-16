# AshenAI Dashboard status

Production website: https://ashenai-website.pages.dev/dashboard/

## Architecture

- Cloudflare Pages serves the static dashboard and same-origin `/auth/*` and `/api/*` Functions.
- Pages Functions forward to the Cloudflare Worker gateway. Browser JavaScript never calls a temporary tunnel hostname.
- The Worker reads its current API origin from KV and proxies to the Wispbyte bot API on port 9002.
- Wispbyte runs the Discord bot, authenticated API, SQLite persistence, and Cloudflare tunnel process.
- Discord OAuth callback: https://ashenai-website.pages.dev/auth/discord/callback

## Implemented API workflows

- Discord OAuth Authorization Code + PKCE, one-time state, encrypted OAuth tokens, opaque server-side sessions, HttpOnly/Secure cookies, CSRF validation, logout and session expiry.
- Account identity and usage overview; saved provider metadata is returned without exposing secrets.
- Personal provider credentials: server-side connection test, AES-GCM encrypted storage, masked metadata, and revoke.
- Manageable Discord server discovery with current permission and bot-installation checks.
- Supported server configuration read/write with fresh Discord permission checks.
- Private template CRUD with strict schema validation and owner isolation.
- Personal-key-only Playground and AI template suggestions, with schema validation and explicit review.
- Preview-first template installation, safe Discord structure creation, installation history, and rollback for supported settings.
- External Discord guild-template import is integrated in the bot API and Template Studio source; production availability depends on Wispbyte deploying the latest main commit.

## Frontend control policy

Only pages with implemented authenticated write endpoints expose write controls:
- `providers.html`
- `server-settings.html`
- `templates.html`
- `template-studio.html`

Legacy model/personality/character/privacy/insights/owner mockups remain read-only. The overview shows live account/configuration data and does not fabricate usage history. A page build passing does not prove Discord OAuth, session cookies, or bot API connectivity; those require live end-to-end checks.

## Deployment and remaining production checks

- Cloudflare Pages project `ashenai-website` deploys from `main`; build command is `python3 scripts/check_site.py`.
- Wispbyte server `Ashenai` pulls `resheeruu/AshenAI` `main` and restarts the bot on deploy.
- The gateway currently uses a Cloudflare Quick Tunnel. Cloudflare Quick Tunnel URLs are temporary and can be rate-limited. The bot now backs off after rate-limit errors, but this is a mitigation, not a permanent tunnel.
- A persistent named Cloudflare Tunnel requires a domain/zone in the Cloudflare account and a managed tunnel credential. The connected Cloudflare account did not return an available zone or named tunnel, so do not claim that a named tunnel is configured.
- Before calling the dashboard fully live, verify: current Worker KV origin is fresh; Worker `/healthz` returns `service=ashenai-api` and `status=ok`; OAuth login/callback and session cookie persist; `/api/v1/me`, provider save/delete, server settings, template CRUD/import, and logout work in a real browser; unauthorized users cannot mutate; and mobile navigation is usable.

Never paste secrets into this document or commit environment values.
