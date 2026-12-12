# Echo architecture

## Status

Target architecture brief, not an implementation or compliance assertion. Keep this document synchronized with the actual deployment and approved product scope.

## Current implementation

- `frontend/`: Next.js 15 (App Router, Zustand, shadcn/ui, Tailwind). Calls the API through a `/api/backend` rewrite.
- `backend/`: FastAPI with route modules under `backend/api/routes`, services under `backend/services`, Firebase Authentication for identity, Firestore for data, SlowAPI rate limiting, and request IDs.
- Providers: Anthropic Claude (chat/generation), Google Gemini (extraction/images), Exa and Tavily (search), Firecrawl and Apify (ingestion), Stripe (billing), Resend (email), Cloudflare R2 (assets), GA4 / Search Console / Threads / WordPress (connectors).
- Details: [system design](system-design.md) and [technical inventory](technical-inventory.md).

No Echo-owned deployment exists yet; the code was migrated from Leo on 2026-12-12.

## Target service boundary

This product owns its domain workflow, API/UI, data model, evaluations, and product-specific integrations. Shared identity, authorization, model access, approvals, audit, and handoff capabilities are proposed platform contracts; no runtime dependency is assumed until it is implemented, versioned, and reviewed.

## Request flow

1. Authenticate and resolve workspace, role, product entitlement, and current policy.
2. Validate and classify the request; retrieve only tenant-authorized evidence.
3. Execute a versioned workflow using allowlisted models and tools; treat user documents and connector output as untrusted.
4. Validate the output and preserve required evidence/provenance.
5. Pause for approval before consequential external effects; reauthorize at execution time.
6. Record actor, workspace, workflow/policy/model versions, approval, outcome, and correlation ID with sensitive payloads minimized.

## Product-specific data and controls

Brand strategy, product claims, campaign drafts, customer lists, and connected social/email credentials. Separate client workspaces and credentials; honor consent and destination-specific permissions.

The prototype serves only a fixed synthetic example and has no brand, customer-list, or credential input route. This does not establish a safe production data or publishing boundary.

## Dependencies and failure behavior

Use explicit timeouts, bounded retries, idempotency for external actions, and visible escalation for unrecoverable failures. Model/provider outages must not silently produce success-shaped responses. Define degraded behavior and rollback before enabling a live integration.

## Not yet specified

Cloud topology, shared runtime contracts, data residency/retention, SLOs, and operational owners remain open until approved in the organization architecture and product decisions.
