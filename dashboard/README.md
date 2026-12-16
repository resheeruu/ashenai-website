# AshenAI Dashboard

The dashboard uses the same-origin Pages Functions proxy so the Discord session
cookie remains first-party on ashenai-website.pages.dev.

## API routing

- Browser API base: window.location.origin (configured in config.js).
- /auth/* and /api/* are forwarded by Cloudflare Pages Functions to the stable
  dashboard gateway Worker at
  https://ashenai-dashboard-api-proxy.master-russel159.workers.dev.
- The gateway Worker forwards through the authenticated Cloudflare Quick Tunnel
  to the Wispbyte bot API on port 9002.
- Discord OAuth callback:
  https://ashenai-website.pages.dev/auth/discord/callback

The Pages Functions preserve request cookies and response Set-Cookie headers.
The browser never contacts the temporary trycloudflare.com hostname.

## Wispbyte environment

- DASHBOARD_API_BASE_URL=https://ashenai-website.pages.dev
- DISCORD_OAUTH_REDIRECT_URI=https://ashenai-website.pages.dev/auth/discord/callback
- DASHBOARD_WEB_ORIGIN=https://ashenai-website.pages.dev
- DASHBOARD_ORIGINS=https://ashenai-website.pages.dev
- TUNNEL_UPDATE_SECRET must match the secret configured on the gateway Worker.

Do not expose or commit any secret values.

## Current integration

- Discord login and session checks use the backend OAuth routes.
- Account identity is rendered from GET /api/v1/me.
- Overview usage and saved-key metadata use GET /api/v1/dashboard/overview.
- Key metadata uses GET /api/v1/dashboard/keys.
- Model and personality read-only settings use GET /api/v1/dashboard/settings.
- Logout uses POST /api/v1/logout with the server-issued CSRF token.
- Cookies are HttpOnly, Secure, SameSite=None and host-only on the Pages origin.
- The browser never receives Discord OAuth tokens or provider API key values.

Unfinished write controls remain disabled until their authenticated backend
endpoints and audit requirements are implemented. Sample charts and any
unwired controls must remain clearly marked as preview content.


## AshenAI Community Builder foundation

- Template Marketplace: `/dashboard/templates.html` reads authenticated template records.
- Template Studio: `/dashboard/template-studio.html` creates and edits private AshenAI JSON templates.
- Backend endpoints: GET/POST `/api/v1/templates`, GET/PUT/DELETE `/api/v1/templates/{template_id}`.
- Mutating calls require the CSRF token returned by `/api/v1/me`.
- The Pages proxy allows GET, POST, PUT, DELETE and OPTIONS. Provider credentials are never part of the template schema.
- Current release is a private-template foundation. Public publishing, external import adapters, AI assistance, server discovery and deployment reconciliation are not yet enabled.

- My Servers now uses GET /api/v1/servers. OAuth requests identify + guilds, stores the access token encrypted at rest, and fetches the current guild list from Discord on demand. Results are filtered to Manage Server/Administrator and bot-installed guilds.
- My AI Providers uses POST /api/v1/dashboard/keys to test and encrypt a personal key, and DELETE /api/v1/dashboard/keys/{provider} to revoke it. Keys are never returned to the browser.
- Dashboard provider tests use a separate dashboard runtime. In Bifrost mode they require DASHBOARD_BIFROST_VIRTUAL_KEY; they do not reuse BIFROST_VIRTUAL_KEY or any global Discord provider key.
- Template creation and editing use the strict native schema and private-only CRUD endpoints. Publishing and external import are not enabled yet.


## Template Studio and server AI configuration

- The marketplace ships curated read-only starter templates: Gaming Community, Study & Education Hub, Developer Community, Anime & Social Lounge, and Professional Community. Database seeding is idempotent.
- Public templates are opened as private editable copies. Private drafts remain editable by their owner only.
- AI Template Assistant uses the signed-in user's saved personal provider key, returns a schema-validated draft, and requires explicit accept/discard. It never uses the operator's global Discord key.
- Server AI template installation is preview-first and requires Manage Server plus CSRF validation. The current installer applies only the default personality, system instructions, lore and channel personas whose channel IDs exist in the target server. It does not create roles/channels or modify provider credentials.
- Each AI settings install stores a rollback snapshot. The dashboard lists recent installations and can restore the selected snapshot.
- My Servers settings also edit existing safe settings: response channel, Key Guard, automatic threads, default personality, system instructions and lore.
- Xenon/DiscordTemplates imports, public user publishing/reviews, and full role/channel reconciliation are not enabled yet. External templates must be converted into the native schema and reviewed; arbitrary imported code is never executed.
