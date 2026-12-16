# AshenAI Website

Static public website for AshenAI: landing page, command reference, provider guides, legal pages, service status, and dashboard design previews.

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
- `dashboard/`: dashboard UI concepts and page mockups.
- `guides/`: provider setup guides.
- `brand/`, `images/`: site artwork and screenshots.
- `scripts/check_site.py`: dependency-free local-link and asset validation.

## Important

The dashboard pages currently contain sample/demo data. They are design previews, not authenticated account management. Do not use the sample figures as real service metrics or enter production API keys into these static pages. A secure dashboard needs a deployed authenticated API and persistent storage; see [DASHBOARD_STATUS.md](DASHBOARD_STATUS.md).

The invite/support destinations and brand/legal statements should be reviewed before public launch. Keep the footer disclaimer: “Not affiliated with Discord or any AI provider.”
