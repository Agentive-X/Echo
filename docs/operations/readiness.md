# Operations readiness

## Current status

Echo carries Leo's FastAPI + Next.js platform with CI (typecheck, lint, backend tests). Deployment notes for Railway (API) and Vercel (web) are in [deployment.md](deployment.md), but no Echo environment, owner, SLO, or production readiness evidence exists. Required configuration names are listed in `backend/.env.example` and `frontend/.env.example`.

## Before any production launch

- Assign service, security, privacy, and domain owners; approve data flows and retention/deletion.
- Document environments, configuration names, secret sources, deployment steps, and access boundaries.
- Define SLOs, health/readiness checks, dashboards, alerts, support escalation, and cost limits.
- Exercise backup restoration, incident response, credential revocation, rollback, and provider outage behavior.
- Validate accessibility and user-visible escalation/approval flows.
- Complete product-specific safety, security, and domain acceptance in a non-production environment.
- Confirm production external actions are disabled until required approvals and guardrails are proven.

## Runbook links

No production runbook exists. Local setup and checks are documented in the repository [README](../../README.md); deployment and incident-response documentation remain phase gates.

## Release status

Do not infer production readiness from a successful build, a marketing page, or a passing local test. Record evidence, reviewers, known limitations, and rollback criteria for each release.
