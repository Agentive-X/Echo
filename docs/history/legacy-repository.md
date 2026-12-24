# Echo legacy repository

Echo started life in a separate GitHub repository under an earlier product name. That repository was deleted on 2026-12-13 after everything in it was moved here. This page records where each part went.

## Where everything went

| Legacy content | Now |
|---|---|
| Application code (`backend/`, `frontend/`) | `agents/echo/api/app`, `agents/echo/web` (Echo's code is a superset: it already includes every legacy fix) |
| Architecture overview + diagrams | `docs/architecture/system-design.md`, `docs/architecture/diagrams/` |
| Technical overview | `docs/architecture/technical-inventory.md` |
| Deploy and CI notes | `docs/operations/deployment.md`, `docs/operations/ci.md` |
| Pitch deck | `docs/product/pitch-deck.md` |
| Award submission | `docs/product/award-submission.md` |
| Original concept README (hackathon build) | `docs/product/origin-growth-intelligence-engine.md` |
| Agent artwork | `docs/assets/echo-agent-artwork.png` |
| API setup guide | `docs/API_SETUP_GUIDE.md` |

## Full git history

Every commit is kept as tags in the `Agentive-X/AgentiveX-Platform` monorepo:

- `archive/echo-legacy-main`: the final legacy `main` (300 commits)
- `archive/echo-legacy-fix-errors`: an unmerged experiment (8 commits) rebuilding the original multi-agent research engine
- `archive/echo-legacy-test-backend`: the backend test branch (already merged into main)

```sh
git fetch upstream 'refs/tags/archive/*:refs/tags/archive/*'
git log archive/echo-legacy-main
```

## Issues

- #7 (open) apify_client.py: Apify Actor `voyager/linkedin-company-scraper` returns 404. Resolved in Echo: the LinkedIn scraper now uses `johnvc/linkedin-company-api`.

## Pull requests

| # | State | Title | Author |
|---|---|---|---|
| 1 | merged | initial setup | ft-potatoe |
| 2 | merged | agent 2 | ft-potatoe |
| 3 | merged | agent -3 | ft-potatoe |
| 4 | merged | UI | ft-potatoe |
| 5 | merged | [ Merge ] Front End Revamp | AtheequeFurkhan |
| 6 | merged | Test backend | saadmaz |
| 8 | open | fix: point LinkedIn company scraping at a live Apify actor | johnisanerd |
| 9 | merged | chore: add CODEOWNERS | saadmaz |
| 10 | open | chore(deps-dev): bump cross-spawn from 7.0.6 to 7.1.2 in /frontend | app/dependabot |
| 11 | open | chore(deps): bump protobufjs from 7.5.4 to 7.6.6 in /frontend | app/dependabot |
| 12 | open | chore(deps): bump dompurify from 3.4.3 to 3.5.1 in /frontend | app/dependabot |
| 13 | open | chore(deps): bump source-map-js from 1.2.1 to 1.3.0 in /frontend | app/dependabot |
| 14 | open | chore(deps): bump zod from 3.25.76 to 4.6.6 in /frontend | app/dependabot |
| 15 | open | chore(deps): bump websocket-driver from 0.7.4 to 0.8.3 in /frontend | app/dependabot |
| 16 | open | chore(deps-dev): bump postcss-selector-parser from 6.1.2 to 6.1.6 in /frontend | app/dependabot |
| 17 | open | chore(deps): bump next from 14.2.35 to 15.5.29 in /frontend | app/dependabot |
| 18 | open | chore(deps): bump glob, eslint and eslint-config-next in /frontend | app/dependabot |
| 19 | merged | chore: use agentivex.online in example placeholders | saadmaz |

Open Dependabot PRs were not carried over: Echo is already on newer versions (Next 16, React 19). PR #8's LinkedIn fix is already in Echo.
