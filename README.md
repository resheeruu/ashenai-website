# AshenAI Website

Public website and dashboard source for [AshenAI](https://github.com/resheeruu/AshenAI).

## Production architecture

**Wispbyte is the single production host.** The AshenAI Discord bot and its aiohttp API run together on the same Wispbyte server. At startup, the bot stages this repository's public website bundle and serves the landing page, guides, legal pages, status page, dashboard shell, OAuth routes and dashboard API from the same origin:

- Production site: https://ashenai.freesrv.com/
- Dashboard: https://ashenai.freesrv.com/dashboard/
- Status: https://ashenai.freesrv.com/status.html
- Health: https://ashenai.freesrv.com/healthz
- Readiness: https://ashenai.freesrv.com/readyz

This repository is the source for static public assets; it is **not** a separately hosted production application. Do not deploy a second website, API proxy, Worker relay, or database for production. Legacy hosting manifests and historical notes may remain in the repository for reference, but they are not the active deployment path. The legacy Cloudflare Pages project is retained for reference, but automatic production and preview deployments are disabled; existing Pages deployments are not the production site.

## Run locally

Requires Python 3.10+:

```bash
python3 -m http.server 8000
```

Open http://localhost:8000. The static preview does not provide the live bot API or Discord OAuth backend.

## Repository layout

- `index.html`, `commands.html`, `status.html`, `privacy.html`, `terms.html`: public pages.
- `dashboard/`: dashboard shell, authenticated pages, and explicit read-only/unsupported states.
- `guides/`: selected provider setup walkthroughs.
- `brand/`, `images/`: visual assets.
- `site-shell.js`, `site-shell.css`: shared public navigation and footer.
- `scripts/check_site.py`: dependency-free local-link and asset validation.

## Dashboard boundary

The dashboard uses Discord OAuth and server-side sessions. Personal provider keys are sent to the AshenAI backend, tested server-side, encrypted at rest, and never returned to browser code. Mutating requests require a valid session, CSRF validation, and backend permission checks.

Some pages and metrics remain explicitly read-only or unavailable until their backend workflows are implemented. In particular, historical usage charts and provider-performance history are not fabricated. A successful public page load does not prove an authenticated Discord sign-in or a complete signed-in workflow.

## Release checks

Before publishing a website-source change:

1. Run `python3 scripts/check_site.py`.
2. Verify the intended website commit is pinned in `core/site_runtime.py` in the AshenAI repository.
3. Verify Wispbyte deploys the intended AshenAI `main` commit.
4. Check the public homepage, commands, guides, privacy, terms, dashboard shell, status, `/healthz`, and `/readyz`.
5. Test authenticated flows only with an owner-controlled Discord session and safe test data.
6. Never put provider keys, Discord tokens, OAuth secrets, database files, or encryption keys in this repository or browser JavaScript.

Keep the footer disclaimer: “Not affiliated with Discord or any AI provider.”
