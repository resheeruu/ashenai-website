# AshenAI Dashboard status

Production website: https://ashenai-website.pages.dev/dashboard/

## Unified website experience\n\nThe public landing page, command reference, provider guides, legal pages, status page and authenticated dashboard share one origin and brand system. Dashboard pages now load a shared top navigation and normalized workspace sidebar from `dashboard/shared-shell.js`, with the public site's ember palette, logo and typography in `dashboard/css/dashboard.css`. Public pages link to the dashboard and dashboard pages link back to Home, Commands, Guides and Status. The full visual asset/reference inventory is documented in `ASSET_GUIDE.md`.\n\n## Architecture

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
- Supported server configuration read/write with fresh Discord permission checks, including per-channel AI persona editing restricted to text channels in the selected guild.
- Private template CRUD with strict schema validation and owner isolation.
- Personal-key-only Playground and AI template suggestions, with schema validation and explicit review.
- Read-only installation preview; confirmed installation creates only missing supported roles, categories, text channels and voice channels.
- Installation snapshots record created resource IDs; partial failures are marked, installation history is visible, and rollback removes only resources created by that installation and restores supported AI settings.
- Public Discord guild-template import through the documented Discord API. Import accepts direct `discord.new` links or Discord template codes, normalizes supported structure, excludes the implicit @everyone role, strips elevated role permissions, and reports unsupported channel types.
- Community publishing workflow: creators submit private templates for review; the configured bot owner can inspect, approve or reject; only approved templates become public. Editing a pending template invalidates its previous submission.
- Template version snapshots, changelog notes, history listing and restore-as-new-version are implemented. Existing templates are seeded with their current version during database initialization.
- Template Studio includes direct Discord-template import, submission controls, and field-level AI suggestion approval so creators can apply only selected changed sections.
- Marketplace engagement includes persistent favorites, 1–5 star ratings, editable written reviews, and user reports. Owner moderation can dismiss reports or hide a published template without deleting the creator's draft. The marketplace also includes a saved-favorites filter.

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

- Individual Xenon template detail URLs and DiscordTemplates.me template detail URLs are supported by the importer. Xenon pages provide the public Discord template code; DiscordTemplates.me pages are fetched only from the exact allowlisted host and parsed for their official `discord.new` link. Gallery index browsing/search is not embedded in AshenAI, and no undocumented APIs or arbitrary URL fetching are used.
- The native importer preserves only AshenAI-supported Discord structure. Unsupported channel types and some channel permission settings are not imported.
- Remix/duplicate attribution and creator-facing update notifications are not implemented yet.
- AI suggestions return a validated structured draft and the Studio now supports selecting changed sections before applying them; per-field diffing inside a complex nested section is not yet granular.
- Live Discord OAuth, real-server deployment/rollback and provider routing must be verified against the production bot after it is updated.

## Deployment and remaining production checks

- Cloudflare Pages project `ashenai-website` deploys from `main`; build command is `python3 scripts/check_site.py`.
- Wispbyte server `Ashenai` pulls `resheeruu/AshenAI` `main` and restarts the bot on deploy. This implementation has been committed to GitHub but has not been deployed to Wispbyte from this task.
- The latest source test workflow and Docker image build passed on the verified checkpoint. The website Docker smoke-test workflow was corrected to check the current dashboard's `Setup Status` heading rather than a removed `Sample data` label; verify the newest workflow result before release.
- The gateway currently uses a Cloudflare Quick Tunnel. Cloudflare Quick Tunnel URLs are temporary and can be rate-limited. The bot backs off after rate-limit errors, but this is a mitigation, not a permanent tunnel.
- A persistent named Cloudflare Tunnel requires a domain/zone in the Cloudflare account and a managed tunnel credential. Do not claim that a named tunnel is configured unless it is verified.

Before calling the dashboard fully live, verify: current Worker KV origin is fresh; Worker `/healthz` returns `service=ashenai-api` and `status=ok`; OAuth login/callback and session cookie persist; `/api/v1/me`, provider save/delete, server settings, template CRUD/import, submit/review, installation/rollback and logout work in a real browser; unauthorized users cannot mutate; and mobile navigation is usable.

Never paste secrets into this document or commit environment values.
