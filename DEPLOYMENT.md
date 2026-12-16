# Deployment guide

## Static hosting (recommended for the current repository)

The current site is plain static HTML. It does not need Node.js, a database, or environment variables. The build check is intentionally dependency-free.

### Cloudflare Pages

1. Create a Pages project and connect `resheeruu/ashenai-website`.
2. Production branch: `main`.
3. Build command: `python3 scripts/check_site.py`.
4. Build output directory: `.`.
5. Deploy. Add your custom domain in the Pages project when ready.

Alternatively, from a local clone with Wrangler authenticated:

```bash
python3 scripts/check_site.py
npx wrangler pages project create ashenai-website
npx wrangler pages deploy . --project-name ashenai-website
```

### Netlify

Import the repository. The committed `netlify.toml` sets the build check, publish directory and security headers. No environment variables are required.

### Vercel

Import the repository with the root directory set to `.`. The committed `vercel.json` sets static output and security headers. No environment variables are required.

### Render

Create a Static Site from the repository. Render reads `render.yaml` automatically. No environment variables are required.

### GitHub Pages

The `.github/workflows/deploy-pages.yml` workflow builds and publishes the repository root on pushes to `main`. Enable GitHub Pages with **Settings → Pages → Build and deployment → Source → GitHub Actions**. The repository workflow cannot enable this account/repository setting by itself.

### Docker or any container host

```bash
docker build -t ashenai-website .
docker run --rm -p 8080:8080 ashenai-website
```

The container listens on port 8080, serves the site from Nginx, and exposes `/healthz` for platform health checks. Set the host's container port to 8080.

## Domain and HTTPS

Configure the custom domain and TLS at the hosting provider. Do not hard-code a domain into canonical URLs, OAuth callback URLs, or CORS until the final domain has been chosen. HTTPS and the correct public origin are required before enabling authenticated dashboard features.

## Secrets

The static website currently requires no secrets. Never add Discord bot tokens, provider API keys, OAuth client secrets, database credentials, or encryption keys to this repository or to frontend JavaScript. Add secrets only to the backend/Worker hosting provider's secret manager.

## Release checks

Before announcing a production release:

1. Confirm the provider deployed the intended `main` commit.
2. Open `/`, `/commands.html`, `/status.html`, `/privacy.html`, `/terms.html`, `/dashboard/`, and the provider guide pages.
3. Verify mobile layout and all local links/assets.
4. Check `/healthz` for the Docker deployment (static hosts may not expose this path).
5. Confirm the dashboard is clearly labelled as a preview until its authenticated API integration is complete.
