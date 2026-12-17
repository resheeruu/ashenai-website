## Current source checkpoint — 2026-12-17 01:09 UTC

This section supersedes older bot deployment hashes and source-only media readiness claims below.

- Bot source branch: `resheeruu/AshenAI` `main`, current HEAD `dc3359728c07b297fef2c1c34d63c6bfa44f9846`.
- Bot CI for that exact commit: Python unit tests and TypeScript typecheck/Worker tests passed. [Tests](https://github.com/resheeruu/AshenAI/actions/runs/49947887738).
- Docker image build/push for that exact commit is still running at the time of this checkpoint: [Docker workflow](https://github.com/resheeruu/AshenAI/actions/runs/49947887744). Do not claim the image is published until this run succeeds.
- The bot source includes fixed Deepgram Aura-2 Zeus Great Sage speech at speed `0.90`, personal encrypted media credentials, owner-only encrypted shared image/voice defaults in `/setup`, and per-user caps for shared media credentials. Tests pass; provider generation and audible Discord playback still need live verification.
- The OpenRouter Worker source now documents and expects a dedicated Worker-only `MASTER_KEY_B64`, separate from the bot's local `MASTER_KEY`. Verify that the live Worker secret inventory matches this before any manual Worker deployment.
- Website source branch: `resheeruu/ashenai-website` `main`, current HEAD `d54cec9f8852ce248e31049619d970c4b877f8d5`. Website checks and Pages deployment passed for this commit. [Checks](https://github.com/resheeruu/ashenai-website/actions/runs/49944256735) · [Deployment](https://github.com/resheeruu/ashenai-website/actions/runs/49944256795).
- Wispbyte live commit and current process status are **not verified** in this pass. Do not infer that the latest bot source is running.
- Live Deepgram speech generation, Cloudflare/Zhipu image generation, audible Discord playback, signed-in dashboard acceptance, and a real OpenRouter OAuth callback remain production acceptance checks.

# AshenAI Dashboard status

Production dashboard: https://ashenai-website.pages.dev/dashboard/

## Latest source and infrastructure reconciliation — 2026-12-17

- Current backend `main`: `b2996c2799904bc2756ff9eba7d189c2d88e5f07`.
- Wispbyte's latest successful production deploy is `b2996c2799904bc2756ff9eba7d189c2d88e5f07`, matching current backend `main`. The live startup log confirms the bot is online, the dashboard relay is connected, and the voice dependencies are installed.
- Latest website status-document deployment: `d686b4e6210b4f1793e54dcf24bc1a885de792a3`; Cloudflare Pages production deployment succeeded.
- Cloudflare OAuth Worker `ashenai` is deployed and has D1/KV bindings. Its D1 schema was queried and includes `users`, `user_keys`, and `oauth_tickets`.
- The OpenRouter OAuth/PKCE Worker `ashenai` now has its three required secrets configured (`OAUTH_SECRET`, a dedicated Worker-only `MASTER_KEY_B64`, and `GATEWAY_AUTH_SECRET`), and its callback binding is `https://ashenai.master-russel159.workers.dev/oauth/callback`. The bot `.env` now has the matching gateway URL and `GATEWAY_AUTH_SECRET`. The Worker encryption key is intentionally separate from the bot's `MASTER_KEY`: only the Worker encrypts/decrypts its D1 credential records, then returns the decrypted OpenRouter key to the authenticated bot over the shared-secret channel. The bot dashboard keys endpoint now checks the OAuth gateway and includes a successfully connected OpenRouter OAuth account in the website's provider list; the Discord `/setup` picker verifies the persisted credential before showing Connected. Live end-to-end authorization and signed-in website rendering still need a real user OAuth callback after the bot deploy completes.
- The dashboard proxy Worker `ashenai-dashboard-api-proxy` has its `DASHBOARD_RELAY` Durable Object binding and `TUNNEL_UPDATE_SECRET` secret binding. Its current bot-side transport is the authenticated outbound WebSocket relay; Quick Tunnel is not part of the active design.
- Bifrost source integration, pinned Compose deployment, and separate runtime/dashboard virtual-key handling are committed. Bifrost has not yet been hosted or enabled in Wispbyte; do not enable `BIFROST_URL` until the separate service and both virtual keys are verified.
- Backend Tests and Docker build/push both passed on latest bot commit `b2996c2799904bc2756ff9eba7d189c2d88e5f07` (workflow runs 49934735617 and 49934735632).

## Production checkpoint

- Website repository: `resheeruu/ashenai-website`, branch `main`; Cloudflare Pages deploys this branch.
- Bot repository: `resheeruu/AshenAI`, branch `main`.
- Wispbyte live bot commit: `b2996c2799904bc2756ff9eba7d189c2d88e5f07`; deployment status `success`.
- Wispbyte server: running; Discord bot connected as `AshenAI#1467`.
- Dashboard relay: startup log confirms `dashboard relay connected`.
- Cloudflare Worker: `ashenai-dashboard-api-proxy`; active Durable Object binding `DASHBOARD_RELAY` to class `DashboardRelay`; active Worker version serves 100% of traffic.

## Architecture

1. Cloudflare Pages serves the website and dashboard.
2. Pages Functions forward same-origin `/auth/*` and `/api/*` requests to the Worker gateway.
3. The Worker routes API requests through a `DashboardRelay` Durable Object.
4. Wispbyte's bot opens an authenticated outbound WebSocket to the Worker. The Durable Object keeps that connection and relays HTTP requests/responses between the Worker and the bot.
5. The bot API listens only on `127.0.0.1:9002`; the API is not publicly bound.
6. Discord OAuth returns to `https://ashenai-website.pages.dev/auth/discord/callback`.

This design uses the existing `pages.dev` and `workers.dev` hostnames. It does not use Cloudflare Quick Tunnels or require a custom domain.

## Live checks completed

Checked on 2026-12-17 (latest verification pass):

- Public homepage and dashboard return HTTP 200.
- Same-origin Pages API `/api/v1` returns HTTP 200 through Pages Functions, Worker, Durable Object, and bot API.
- Same-origin `/api/v1` returns the API information document (HTTP 200); `/api/v1/me`, `/api/v1/dashboard/overview`, and `/api/v1/servers` return HTTP 401 when no Discord session cookie is present, as expected.
- Unauthenticated `/api/v1/me` and dashboard overview requests return HTTP 401 as expected.
- Discord OAuth start reaches `discord.com/oauth2/authorize` with `response_type=code`, `scope=identify guilds`, the configured Pages callback, and `code_challenge_method=S256`.
- A callback with an invalid OAuth state is rejected with HTTP 400 and `Invalid OAuth state.`
- Wispbyte console confirms the API binds to loopback, the dashboard relay connects, all 61 slash commands sync, and the Discord gateway reaches READY as `AshenAI#1467`. `discord.py[voice]` installed `PyNaCl` and `davey` successfully; the earlier missing-voice-dependency warning is resolved.
- GitHub Actions Tests and Docker image build both succeeded for bot commit `b2996c2799904bc2756ff9eba7d189c2d88e5f07`.
- Browser smoke tests covered nine dashboard routes (overview, My Servers, My AI Providers, Template Marketplace, Template Studio, Server Settings, Insights, Model, and Personality); all rendered without page-level JavaScript errors or broken images.
- Unauthenticated provider, marketplace, template-studio, and server-settings controls remain disabled until a Discord session is present.
- Public browser smoke testing confirmed the dashboard, My Servers, My AI Providers, Template Marketplace, Template Studio, and Server Settings pages load. Primary navigation links worked and no visible layout/runtime failures were reported.
- Insights is not a blank page; it displays an explicit unavailable-state message because usage history is not collected.

These checks prove the unauthenticated production transport and bot readiness. They do not prove a complete signed-in user journey.

## Implemented workflows in source

- Discord OAuth Authorization Code + PKCE, one-time state validation, encrypted OAuth tokens, opaque server-side sessions, HttpOnly/Secure cookies, CSRF validation, logout, and session expiry.
- Account identity, overview, provider metadata, and supported usage aggregates.
- Personal provider add/test/remove using the signed-in user's own key.
- Manageable Discord server discovery with fresh Manage Server / Administrator checks.
- Supported server settings: response-channel restriction, QOTD channel, Key Guard, auto-thread, provider/model preferences, fallback policy, default personality, system prompt, lore, and per-channel personas.
- Private template CRUD with strict schema validation and owner isolation.
- Public template submission/review, publishing, version snapshots/restoration, favorites, ratings, reviews, reports, and creator notifications.
- Discord template import from direct `discord.new` links/codes and supported individual Xenon / DiscordTemplates.me detail URLs.
- Personal-key-only AI template suggestions and playground.
- Preview-first server template installation, installation history, and rollback of supported changes.

## Known limitations and remaining end-to-end gate

- The isolated QA browser does not contain the owner's Discord session. Therefore the real authenticated callback, persistent session cookie, account identity rendering, provider-key mutation, server settings mutation, template publishing, installation, rollback, and logout have not been exercised with the owner's live Discord account. The OAuth redirect and invalid-state rejection were verified without completing sign-in.
- Do not test provider save/delete with a fabricated or real production API key. Verify those actions only when the owner is signed in and explicitly supplies a test credential or chooses a safe test provider.
- Usage history and provider-performance charts are not collected; the Insights page intentionally shows an unavailable-state message and does not invent metrics.
- Legacy model, personality, character, privacy, and owner-metrics mockups remain read-only.
- The Discord voice dependencies are installed, but an actual voice-channel join/playback test still requires a user to join a voice channel and trigger a voice action. The `/speak` TTS command sends a playable MP3 attachment; its live Deepgram generation and audible playback still need a user-triggered test. The image provider credentials are present in Wispbyte, but a live image-generation request is still needed to verify token permissions and model availability.

## Operational links

- Dashboard: https://ashenai-website.pages.dev/dashboard/
- Website: https://ashenai-website.pages.dev/
- Worker: https://ashenai-dashboard-api-proxy.master-russel159.workers.dev
- Wispbyte GitHub deploys: https://wispbyte.com/client/servers/f8cd3bb0/github
- Bot repository: https://github.com/resheeruu/AshenAI
- Website repository: https://github.com/resheeruu/ashenai-website

Never paste secrets into this document or commit environment values.
