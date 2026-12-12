# Echo handoff and plan

Last updated: 2026-12-12

## Source of truth

- Public product page: https://www.agentivex.online/agents/echo (Marketing Agent: brand voice training, campaign creation, content production, channel adaptation, email marketing, performance feedback loop; drafts for approval by default, publishing enabled per channel; brands/clients isolated).
- Owner direction (2026-12-12): **Leo becomes Echo.** Everything built in `saadmaz/Leo` moves into this repository and ships under the Echo name.

## Plan

| # | Step | Status |
|---|---|---|
| 1 | Import Leo `main` (plus open Leo PR #8, the LinkedIn Apify actor fix) into Echo as `backend/` + `frontend/`; retire the static synthetic prototype (`apps/web`, `services/api`). | Done (PR Agentive-X/Echo#4) |
| 2 | Rebrand all user-facing and internal names Leo → Echo (UI copy, component names, storage keys, email copy, tracking snippet, logo/icons, domains → `echo.agentivex.online`). | Done (same PR) |
| 3 | Adopt Leo's CI (Next.js typecheck + lint, backend pytest, single `CI passed` gate); align docs with the repository standard. | Done (same PR) |
| 4 | Encrypt connector credentials at rest (WordPress app passwords, GA4 / Search Console / Threads OAuth tokens) with a key from the environment; read legacy values for migration. | Done (same PR, second commit) |
| 5 | Re-theme the UI from Leo violet (`#7c3aed`) to the Echo palette (`#9A5A6E` / `#C49FAB`) defined by the website. | Done: `echo` Tailwind scale (600 = #9A5A6E, 300 = #C49FAB), theme tokens and dark surfaces retinted; per-brand avatar gradients in `brand-utils.ts` and semantic `purple-*` category colours left as is. |
| 6 | SSRF guard on user-supplied URLs (WordPress site URL, ingestion URLs): block private/loopback/link-local targets. | Done: WordPress site URLs (connection test and publish) must be public HTTPS hosts. Audit: no other user-supplied URL is fetched by Echo's server; competitor, brand and social scraping is delegated to Firecrawl, Tavily, Apify and Brandfetch. Any new direct fetch of a user URL must call `url_guard.assert_public_http_url` first. |
| 7 | Per-channel publishing policy: publishing to WordPress/Threads requires an explicit, recorded per-channel opt-in, matching the website promise "drafts for approval by default". | Done: off by default; admins toggle per channel in Settings → Integrations → Publishing; changes record who and when. WordPress drafts stay allowed. |
| 8 | Stand up Echo-owned infrastructure: Firebase project, Railway (API) and Vercel (web) projects, `echo.agentivex.online` DNS, secrets. Needs owner accounts. | Blocked on owner |
| 9 | Decide the fate of the Leo repo and any Leo production data (archive vs. keep running; Firestore data migration of `leo_*` lead-score fields and browser storage keys, which were renamed to `echo_*`). | Blocked on owner |

## What changed in the migration

- `apps/web` and `services/api` (fixed fictional campaign demo) were removed; they remain in git history.
- Leo's `docs/ARCHITECTURE_OVERVIEW.md` → `docs/architecture/system-design.md`; `LEO_TECHNICAL_OVERVIEW.md` → `docs/architecture/technical-inventory.md`; `DEPLOY.md` / `CI.md` → `docs/operations/`.
- Not carried over: `.claude/` local settings, `.vscode/`, `AWARD_SUBMISSION.md`, `PITCH_DECK.md` (Leo-specific pitch material; still in the Leo repo).
- Renamed data identifiers: browser `localStorage` keys `leo_*` → `echo_*`, Firestore lead fields `leo_lead_score` / `leo_lead_grade` → `echo_*`, tracking global `window.leo` → `window.echo`. Any existing Leo data would need a migration (step 9).

## Verification (2026-12-12)

- Backend: `python -m pytest` in `backend/` — 70 passed (41 imported from Leo + credential vault, URL guard and publishing-policy tests).
- Frontend: `npm run typecheck` passed; `npm run lint` passed with 3 pre-existing `react-hooks/exhaustive-deps` warnings.
- Not verified: a running deployment, live provider calls (all tests mock external services), and UI behavior in a browser.

## Known gaps and risks

- No Echo deployment or environment exists; Leo's Railway/Vercel/Firebase configuration names still need Echo equivalents.
- `CREDENTIALS_ENCRYPTION_KEY` must be set in every environment; without it, connecting GA4, Search Console, Threads or WordPress fails instead of storing plaintext. Legacy plaintext/base64 records are still readable and are re-encrypted on their next save.
- Scraping depends on third-party providers (Firecrawl, Tavily, Apify) to refuse internal targets; Echo's server itself fetches only WordPress site URLs, which are guarded.
- Fixed alongside step 7: publishing used a CMS connection by ID without checking it belonged to the project in the URL.
- Existing projects start with direct publishing off, so a team that published live to WordPress or Threads under Leo must have an admin turn the channel on.
- Test coverage is thin relative to the codebase (3 backend test modules; no frontend tests).

## Open decisions for the owner

1. Is Leo still serving real users? If yes, plan a data migration and cut-over; if no, archive the Leo repo with a pointer to Echo.
2. Which channels are in the first Echo launch (the website lists social, email, ads, web)?
3. Which accounts own Echo's Firebase, Railway, Vercel, Stripe and model-provider keys?
