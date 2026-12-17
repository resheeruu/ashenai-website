## Latest source checkpoint — 17 December 2026

The latest website source is `d54cec9f8852ce248e31049619d970c4b877f8d5` on `main`; website checks and the Pages deployment workflow passed for this commit. [Checks](https://github.com/resheeruu/ashenai-website/actions/runs/49944256735) · [Deployment](https://github.com/resheeruu/ashenai-website/actions/runs/49944256795).

The latest bot source checkpoint at this update is `dc3359728c07b297fef2c1c34d63c6bfa44f9846` on `resheeruu/AshenAI` `main`. Python unit tests and TypeScript typecheck/Worker tests passed. [Tests](https://github.com/resheeruu/AshenAI/actions/runs/49947887738). The Docker build/push workflow is still running: [Docker](https://github.com/resheeruu/AshenAI/actions/runs/49947887744).

**Important:** Wispbyte's currently running commit has not been confirmed against this bot HEAD. Do not mark bot deployment, Deepgram TTS, or image generation as production-accepted until live checks are completed.

# AshenAI Dashboard — Production Release Checklist

**Updated:** 17 December 2026  
**Website repository:** `resheeruu/ashenai-website` (`main`)  
**Production URL:** https://ashenai-website.pages.dev/dashboard/

## Latest website release

- Latest verified website commit: `219b860642b06eb17d1ba061c7bce556ae1bb77d`
- Commit: `feat(dashboard): resume OpenRouter connect after Discord OAuth`
- Website checks: [run 49942580416](https://github.com/resheeruu/ashenai-website/actions/runs/49942580416) — passed.
- Cloudflare Pages deployment: [run 49942580445](https://github.com/resheeruu/ashenai-website/actions/runs/49942580445) — passed.
- Latest source includes a one-click OpenRouter OAuth connect action on My AI Providers, a Discord-login continuation intent, secure backend OAuth start, and return-state UI. Manual API key entry remains available as a fallback.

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
