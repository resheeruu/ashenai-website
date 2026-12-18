# AshenAI Website Mirror

This repository mirrors the public website and dashboard assets maintained in the canonical AshenAI application repository.

## Source of truth and production

- Canonical website source: [resheeruu/AshenAI — website/](https://github.com/resheeruu/AshenAI/tree/main/website)
- Production host: https://ashenai.freesrv.com/
- Production runtime: the AshenAI Python application on Wispbyte.

The production application stages its bundled `website/` directory at startup using `core/site_runtime.py`. It does **not** clone this repository or download a website archive at runtime. Changes intended for production must first be made in the canonical `AshenAI/website/` directory, validated there, and then mirrored here when this repository needs to stay synchronized.

This repository is not a separate production website, dashboard API, OAuth service, database, or Worker relay. Historical Pages/Netlify/Render/Vercel manifests are retained only as legacy reference; they are not the active Wispbyte production path.

## Local preview and checks

Run from this repository root:

```bash
python3 -m http.server 8000
python3 scripts/check_site.py
```

The static preview does not provide the authenticated dashboard API or Discord OAuth backend.

## Dashboard and privacy boundary

The dashboard authenticates through the AshenAI backend. Personal provider keys are tested server-side, encrypted at rest, and never returned to browser code. Mutating requests require session and CSRF validation plus backend permission checks. A successful static page load does not prove authenticated workflows.

## Mirror maintenance

1. Make the production-intended change in `resheeruu/AshenAI/website/`.
2. Run the AshenAI website checker and relevant tests.
3. Copy the validated website files into this mirror when a mirror update is needed.
4. Keep this README and the deployment notes aligned with the actual runtime.
5. Never commit provider keys, Discord tokens, OAuth secrets, database files, or encryption keys.

Keep the footer disclaimer: “Not affiliated with Discord or any AI provider.”
