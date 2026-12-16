# AshenAI Dashboard API client

The dashboard remains in preview/read-only mode until a public HTTPS API hostname is configured.

## Configure after provisioning HTTPS

Edit `config.js` and set:

```js
window.ASHENAI_CONFIG = Object.freeze({
  apiBase: "https://api.your-domain.example"
});
```

The value must be the HTTPS origin serving the AshenAI backend API (no trailing slash). Then set these Wispbyte environment variables:

- `DASHBOARD_API_BASE_URL` — same HTTPS API origin.
- `DISCORD_OAUTH_REDIRECT_URI` — `<API_BASE>/auth/discord/callback`.
- `DASHBOARD_WEB_ORIGIN` — `https://ashenai-website.pages.dev`.
- `DASHBOARD_ORIGINS` — include `https://ashenai-website.pages.dev`.

Register the exact redirect URI in the Discord Developer Portal OAuth2 Redirects list.

## Current integration

- Discord login link and session check use the backend OAuth routes.
- Account identity is rendered from `GET /api/v1/me`.
- Overview usage and saved-key metadata use `GET /api/v1/dashboard/overview`.
- Key metadata can be loaded from `GET /api/v1/dashboard/keys`.
- Logout uses `POST /api/v1/logout` with the server-issued CSRF token.
- Cookies are HttpOnly; the browser never receives Discord OAuth tokens or provider API key values.
- Unfinished controls are disabled. Remaining cards and pages are still marked as preview content until their authenticated read/write endpoints are implemented.

Do not use the raw Wispbyte IP/port as the API base or OAuth callback. It is plain HTTP and is not suitable for session cookies or OAuth redirects.
