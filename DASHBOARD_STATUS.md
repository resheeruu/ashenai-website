# AshenAI Dashboard status

Production website: https://ashenai-website.pages.dev/dashboard/

## Unified website experience

The public landing page, command reference, provider guides, legal pages, status page and authenticated dashboard share one origin and brand system. Dashboard pages load shared navigation and workspace styling from `dashboard/shared-shell.js` and `dashboard/css/dashboard.css`. Public pages link to the dashboard and dashboard pages link back to Home, Commands, Guides and Status. The full visual asset/reference inventory is documented in `ASSET_GUIDE.md`.

## Architecture

- Cloudflare Pages serves the static dashboard and same-origin `/auth/*` and `/api/*` Functions.
- Pages Functions forward to the Cloudflare Worker gateway. Browser JavaScript never calls a temporary tunnel hostname.
- The Worker reads its current API origin from KV and proxies to the Wispbyte bot API on port 9002.
- Wispbyte runs the Discord bot, authenticated API, SQLite persistence, and Cloudflare tunnel process.
- Discord OAuth callback: https://ashenai-website.pages.dev/auth/discord/callback

## Implemented API workflows in the latest source

- Discord OAuth Authorization Code + PKCE, one-time state, encrypted OAuth tokens, opaque server-side sessions, HttpOnly/Secure cookies, CSRF validation, logout and session expiry.
- Account identity and usage overview; saved provider metadata is returned without exposing secrets.
- Personal provider credentials: server-side connection test, AES-GCM encrypted storage, masked metadata, and revoke.
- Manageable Discord server discovery with current permission and bot-installation checks.
- Supported server configuration read/write with fresh Discord permission checks, including response-channel restriction, QOTD scheduling channel, Key Guard, auto-thread, provider/fallback policy, personality, system prompt, lore and per-channel AI persona editing restricted to text channels in the selected guild.
- Channel persona editor includes five optional starter prompts, a local draft preview, and live editable previews per configured channel; previews do not send messages to Discord.
- Private template CRUD with strict schema validation and owner isolation.
- Personal-key-only Playground and AI template suggestions, with schema validation and explicit review.
- Read-only installation preview; confirmed installation creates only missing supported roles, categories, text channels and voice channels.
- Installation snapshots record created resource IDs; partial failures are marked, installation history is visible, and rollback removes only resources created by that installation and restores supported AI settings.
- Public Discord guild-template import through the documented Discord API. Import accepts direct `discord.new` links or Discord template codes, normalizes supported structure, excludes the implicit @everyone role, strips elevated role permissions, and reports unsupported channel types.
- Xenon and DiscordTemplates.me detail-page import adapters accept individual public detail URLs and extract the official Discord template link using fixed allowlisted hosts; no arbitrary URL fetching or undocumented APIs.
- Community publishing workflow: creators submit private templates for review; the configured bot owner can inspect, approve or reject; only approved templates become public. Editing a pending template invalidates its previous submission.
- Template version snapshots, changelog notes, history listing and restore-as-new-version are implemented. Existing templates are seeded with their current version during database initialization.
- Template Studio includes direct Discord-template import, submission controls, and field-level AI suggestion approval so creators can apply only selected changed sections.
- Marketplace engagement includes persistent favorites, 1–5 star ratings, editable written reviews, and user reports. Owner moderation can dismiss reports or hide a published template without deleting the creator's draft. The marketplace also includes a saved-favorites filter.
- Community remixing preserves source-template attribution, displays a remix badge, and creates a private creator notification for the original author. Creators can view and mark their notifications as read.

## Frontend control policy

Pages with implemented authenticated workflows:
- `providers.html`
- `server-settings.html`
- `templates.html`
- `template-studio.html`
- `template-review.html` (owner-only API authorization)

Legacy model/personality/character/privacy/insights mockups remain read-only. The overview shows live account/configuration data and does not fabricate usage history.

A website build passing does not prove Discord OAuth, session cookies, or bot API connectivity; those require live end-to-end checks.

## Current limitations

- Individual Xenon template detail URLs and DiscordTemplates.me template detail URLs are supported by the importer. The marketplace links to both galleries; users browse there and paste an individual detail URL into Studio. Gallery-index browsing/search is not embedded in AshenAI. No undocumented APIs or arbitrary URL fetching are used.
- The native importer preserves only AshenAI-supported Discord structure. Unsupported channel types and some channel permission settings are not imported.
- AI suggestions return a validated structured draft and the Studio supports selecting changed top-level sections before applying them; per-field diffing inside a complex nested section is not yet granular.
- Live Discord OAuth, real-server deployment/rollback and provider routing must be verified against the production bot after it is updated.

## Deployment and remaining production checks

- Cloudflare Pages project `ashenai-website` deploys from `main`; build command is `python3 scripts/check_site.py`.
- Wispbyte server `Ashenai` pulls `resheeruu/AshenAI` `main` and restarts the bot on deploy. This implementation has been committed to GitHub but has not been deployed to Wispbyte from this task.
- Backend `main` is currently `b1aafab870e306794e2c39d964095a0fc367a75c`. The latest Tests workflow passed on that exact commit: https://github.com/resheeruu/AshenAI/actions/runs/49849577902. The Docker build/push workflow also passed on that exact commit: https://github.com/resheeruu/AshenAI/actions/runs/49849578132.
- Website validation and Pages deployment succeeded for current `main` commit `bb0eee0dfd1dfaeb99f9a48d72ce7768fa5c1559`: checks https://github.com/resheeruu/ashenai-website/actions/runs/49849429049 and deployment https://github.com/resheeruu/ashenai-website/actions/runs/49849429048.
- The website is deployed, but the bot runtime has not been restarted on Wispbyte by this task. A successful GitHub Docker image push does not update the running Wispbyte container. The available connected tools in this session do not include Wispbyte management, so no host restart or environment changes were performed.
- The gateway currently uses a Cloudflare Quick Tunnel. Cloudflare Quick Tunnel URLs are temporary and can be rate-limited. The bot backs off after rate-limit errors, but this is a mitigation, not a permanent tunnel.
- A persistent named Cloudflare Tunnel requires a domain/zone in the Cloudflare account and a managed tunnel credential. Do not claim that a named tunnel is configured unless it is verified.

Before calling the dashboard fully live, verify: current Worker KV origin is fresh; Worker `/healthz` returns `service=ashenai-api` and `status=ok`; OAuth login/callback and session cookie persist; `/api/v1/me`, provider save/delete, server settings, template CRUD/import, submit/review, installation/rollback and logout work in a real browser; unauthorized users cannot mutate; and mobile navigation is usable.

Never paste secrets into this document or commit environment values.
