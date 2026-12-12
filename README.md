# Echo

![Echo logo](https://www.agentivex.online/agent-logos/echo.png)

**Marketing Agent by [AgentiveX](https://www.agentivex.online/agents/echo)**

Echo learns a brand once and turns briefs into campaigns, content, and channel-ready copy in that brand's voice.

## Implementation status

Echo's codebase is the brand-marketing co-pilot previously developed as **Leo** (`saadmaz/Leo`), migrated here and rebranded on 2026-12-12. Leo's commit history remains in the Leo repository. See [docs/HANDOFF.md](docs/HANDOFF.md) for the migration record, plan, and open work.

Implemented in code (not yet verified in an Echo-owned deployment):

- Brand onboarding: website/social ingestion into a structured Brand Core (Firecrawl, Apify, Gemini).
- Streaming brand-aware chat with web research tools (Claude, Exa, Tavily).
- Campaigns, content studio, carousels, blog/SEO, strategy, personal brand, and competitor intelligence.
- Analytics integrations (GA4, Search Console, Threads), team members, credits and Stripe billing.

Not production-ready: no Echo deployment, owner sign-off, or acceptance evidence exists yet. Known gaps are tracked in [docs/HANDOFF.md](docs/HANDOFF.md).

## Repository layout

| Path | Contents |
|---|---|
| `backend/` | FastAPI API (`backend/main.py`), routes, services, schemas, tests |
| `frontend/` | Next.js 15 App Router UI |
| `docs/` | Product, architecture, security, operations docs and the handoff |
| `Dockerfile`, `railway.toml`, `start.py` | Backend container and Railway start-up |

## Local setup

Requirements: Python 3.12+, Node.js 20+.

```bash
# Backend (from repo root)
python -m venv .venv && .venv/Scripts/activate   # or source .venv/bin/activate
pip install -r backend/requirements.txt -r backend/requirements-dev.txt
cp backend/.env.example backend/.env             # fill in your own keys
uvicorn backend.main:app --reload --port 8000

# Frontend
cd frontend && npm ci
cp .env.example .env.local
npm run dev
```

## Checks

```bash
cd backend && python -m pytest          # backend unit tests (external services mocked)
cd frontend && npm run typecheck && npm run lint
```

CI runs the same checks on every pull request (`.github/workflows/ci.yml`).

## Documentation

- [Handoff and plan](docs/HANDOFF.md)
- [Product overview](docs/product/overview.md)
- [Architecture overview](docs/architecture/overview.md), [system design](docs/architecture/system-design.md), [technical inventory](docs/architecture/technical-inventory.md)
- [Security baseline](docs/security/baseline.md)
- [Operations readiness](docs/operations/readiness.md), [deployment](docs/operations/deployment.md), [CI](docs/operations/ci.md)

## Support

For help, visit [saadmaz.com/contact](https://saadmaz.com/contact) or email [hello@saadmaz.com](mailto:hello@saadmaz.com).

## License

No license file is included at this time.
