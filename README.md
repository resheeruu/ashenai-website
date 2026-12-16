# AshenAI Website

Public AshenAI website and dashboard: landing page, command reference, provider guides, legal pages, service status, Discord OAuth account area, personal provider connections, server settings, and template tools.

## Run locally

Requires Python 3.10+ (no third-party packages):

```bash
python3 -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000).

## Deploy

This repository is static HTML/CSS/SVG/PNG. It has no Node build, no server-side runtime, and no required environment variables.

- **Cloudflare Pages:** connected project `ashenai-website` deploys from `main` to https://ashenai-website.pages.dev. Build command: `python3 scripts/check_site.py`; output directory: `.`.
- **Netlify:** connect this repository; `netlify.toml` supplies the build and publish settings.
- **Vercel:** import this repository; `vercel.json` configures static output and response headers.
- **Render:** create a Static Site from this repository; `render.yaml` supplies the configuration.
- **GitHub Pages:** the workflow in `.github/workflows/deploy-pages.yml` publishes the repository root. In repository Settings → Pages, select **GitHub Actions** as the source once.
- **Docker/VPS:** build with `docker build -t ashenai-website .` and run with `docker run --rm -p 8080:8080 ashenai-website`.

See [DEPLOYMENT.md](DEPLOYMENT.md) for provider-specific details and [DASHBOARD_STATUS.md](DASHBOARD_STATUS.md) for the current dashboard integration boundary.

## Repository layout

- `index.html`, `commands.html`, `status.html`, `privacy.html`, `terms.html`: public pages.
- `dashboard/`: authenticated dashboard pages and read-only preview pages.
- `guides/`: provider setup guides.
- `brand/`, `images/`: site artwork and screenshots. See [ASSET_GUIDE.md](ASSET_GUIDE.md) for the visual catalog and usage rules.
- `dashboard/shared-shell.js` and `dashboard/css/dashboard.css`: shared navigation and visual system connecting the signed-in dashboard to the public site.
- `scripts/check_site.py`: dependency-free local-link and asset validation.

## Unified website and dashboard

The public site and authenticated dashboard are one AshenAI web experience on the same origin. The dashboard shares the landing page's ember palette, logo, typography and global navigation; public pages link into the dashboard, and dashboard pages link back to the public site. Dashboard pages retain workspace navigation for account and server tasks.

## Dashboard security boundary

The dashboard uses Discord OAuth with server-side sessions. Personal provider keys are sent only to the bot API, tested server-side, encrypted at rest, and never returned to browser code. Server and template changes require a valid session, CSRF token, and backend permission checks.

Live workflows include account overview, personal provider add/test/remove, manageable server discovery, supported server settings, private template CRUD, AI template suggestions/playground, preview-first server template installation, and rollback of supported AI settings. Legacy model, personality, character, privacy, insights, and owner mockups remain read-only until their write APIs are implemented. Usage values are shown only when returned by the API; unsupported metrics are not fabricated.

The dashboard gateway uses a Cloudflare Worker and Durable Object WebSocket relay. The Wispbyte bot opens an authenticated outbound WebSocket to the Worker; Pages Functions forward same-origin `/auth/*` and `/api/*` requests through that relay to the bot API bound to loopback. This works with the existing `workers.dev` and `pages.dev` hostnames and does not require a custom domain or a Quick Tunnel. See [DASHBOARD_STATUS.md](DASHBOARD_STATUS.md) for the verified production checkpoint and remaining sign-in tests.

The invite/support destinations and brand/legal statements should be reviewed before public launch. Keep the footer disclaimer: “Not affiliated with Discord or any AI provider.”
