# Dashboard status and integration requirements

## Current state

The nine pages under `dashboard/` are static design previews. Their visible numbers, provider names, key statuses, selected model, server configuration, usage charts, and account details are sample content. Forms and buttons are not wired to a live service. The dashboard is not a production account portal yet.

The public website repository has no backend runtime, authentication service, database schema, or API client. The AshenAI bot is a separate Python/SQLite application. Its Discord commands and encrypted per-user API-key storage do not automatically expose equivalent browser APIs.

## Do not treat preview UI as live

- Do not enter real API keys into the preview forms.
- Do not rely on sample usage, health, key status, or server values.
- Do not enable destructive or account-management controls until the API enforces authentication, authorization, CSRF protection, rate limits, and audit logging.

## Required production integration

1. **Identity:** Discord OAuth login with validated state/PKCE, server-side sessions, secure HttpOnly/SameSite cookies, session rotation, logout and CSRF protection.
2. **Account model:** stable Discord user ID, account linking policy, consent and data-retention controls.
3. **Credential vault:** server-side encryption using a key stored only in the hosting secret manager; keys must never be returned to the browser after saving.
4. **Bot API:** authenticated endpoints for current provider/model, saved-key metadata, personality, characters, usage, privacy export/delete, and permitted guild settings. The bot must authorize every user/guild operation.
5. **Persistence:** durable database and backups. Never rely on an ephemeral filesystem for SQLite or credential data on serverless/static hosts.
6. **Operations:** health/readiness endpoints, structured redacted logs, rate limits, migrations, backup/restore procedure and deployment rollback.
7. **Frontend:** replace sample values with API responses, handle loading/empty/error states, and disable controls when the corresponding backend capability is unavailable.
8. **Verification:** integration tests for OAuth/session expiry, cross-user access denial, CSRF, encrypted key lifecycle, guild permission checks, export/delete, and mobile accessibility.

## Hosting split

The static website can be deployed independently to Cloudflare Pages, Netlify, Vercel, Render Static Sites, GitHub Pages, or a container host. A live dashboard additionally needs a trusted backend and durable storage. Static hosting alone cannot securely store provider credentials or administer the Discord bot.

The bot's existing encrypted API-key vault and OAuth Worker should be reused only after their data contracts and ownership checks are explicitly integrated. Do not create a second, unsynchronized credential store in browser storage.
