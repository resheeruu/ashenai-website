## Latest source checkpoint — 17 December 2026

The website source checkpoint is `1e40ec2b8bd71fb827c6ce8a9bfe32732604aa13` on `main`; website checks and Pages deployment passed. [Checks](https://github.com/resheeruu/ashenai-website/actions/runs/49948406322) · [Deployment](https://github.com/resheeruu/ashenai-website/actions/runs/49948406313).

The functional bot media release is `dc3359728c07b297fef2c1c34d63c6bfa44f9846`, with latest release snapshot `5be32db705506959a96cc4ec65968f3edb14508a`. Python tests (459) and TypeScript Worker tests/typecheck (24) passed. [Tests](https://github.com/resheeruu/AshenAI/actions/runs/49948389348). Docker build/push passed. [Docker](https://github.com/resheeruu/AshenAI/actions/runs/49948389262).

**Important:** Wispbyte's currently running commit has not been confirmed against this bot release. Do not mark bot deployment, Deepgram TTS, image generation, or the signed-in dashboard as production-accepted until live checks are completed.

## Website/dashboard feature status

### Implemented in the website and backend
- Responsive static website and Cloudflare Pages dashboard.
- Discord OAuth sign-in and server-side session flow.
- Account overview and manageable server list.
- Personal provider management: add/test/remove; OpenRouter OAuth connect; manual API key option.
- Dashboard AI provider isolation: personal credentials only, no global Discord key fallback.
- Server settings, per-channel personas and prompt presets.
- Template marketplace, private template CRUD, submissions/review, versions, favorites, ratings/reviews, reports and creator inbox.
- Template Studio with safe preview-first import/apply, installation history and rollback.
- Authenticated API access through Pages Functions, dashboard Worker, Durable Object relay and bot loopback API.
- Static asset/HTML checks and deployment CI.

### Explicitly unavailable (do not present as live features)
- Historical usage charts and provider performance insights: usage history is not collected yet.
- Legacy model/personality/character/privacy mockups that do not have implemented APIs.
- Native search/index integration for external Xenon and DiscordTemplates.me galleries; users browse their galleries and import an individual template URL/code.

## Final acceptance gates

These require an owner-controlled, signed-in browser session or real Discord interaction; automated unauthenticated checks cannot prove them:

1. Sign in with Discord and confirm account identity and session persist after refresh.
2. Connect OpenRouter through OAuth from My AI Providers; authorize at OpenRouter and verify the connected status after returning to AshenAI.
3. Confirm OpenRouter OAuth credential is persisted encrypted server-side and never appears in page source, browser storage, URL, or dashboard response payloads.
4. Confirm manual OpenRouter API key save/test/remove still works as an alternative.
5. Confirm server discovery only shows AshenAI-installed guilds where the signed-in user has current Manage Server/Administrator permission.
6. Exercise a safe server-settings read/write and verify persistence.
7. Exercise template create/edit/submit, owner review, publish, install preview/apply, installation history and rollback in a test guild.
8. Confirm logout invalidates the session and protected APIs return 401.
9. Run a real voice/image generation smoke test only with user-triggered actions and existing configured provider credentials; never invent test metrics or expose secrets.

## Security notes

- Never commit or paste Discord, OpenRouter, Worker, relay or encryption secrets.
- Do not use a real paid provider key as a synthetic test credential.
- Keep dashboard inference on user-owned credentials. AshenAI's global OpenRouter free routing is Discord-bot-only.
- Bifrost is a separate service and must remain disabled until it is hosted, secured and both runtime/dashboard virtual keys are verified.
- A successful website CI or Pages deployment proves that the static website was deployed; it does not by itself prove a signed-in end-to-end user journey.
