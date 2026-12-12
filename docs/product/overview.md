# Echo product overview

## Status and source

This working product brief is based on the public product page reviewed on 2026-11-30. It describes intended behavior, not proof of implementation or production readiness. See https://www.agentivex.online/agents/echo.

## Implementation status

Echo now contains the brand-marketing platform originally built as Leo (see [HANDOFF](../HANDOFF.md)). The code implements brand ingestion into a Brand Core, brand-aware streaming chat, campaign and content generation, channel-specific formats, blog/SEO tooling, competitor intelligence, analytics integrations, team workspaces, and billing. It has not been deployed or accepted as Echo and is not ready for customer use.

## Users and outcome

Marketing assistant that learns a brand profile and turns one brief into channel-ready campaigns, content, email, and performance-informed revisions.

## Target primary workflows

- Ingest brand guidelines, approved product facts, examples, and prohibited claims.
- Clarify campaign audience, objective, channels, and deadlines.
- Generate channel-specific drafts and variants for review; publish only under explicit policy.

## Implemented workflow (code level)

1. Create a project (brand workspace) and ingest the brand's website and social profiles into a Brand Core.
2. Chat with Echo or use the campaign, content studio, carousel, blog and strategy tools; outputs are drafts.
3. Optionally connect GA4, Search Console, Threads or WordPress; publishing to WordPress/Threads is a user-initiated action per post.

## Guardrails and non-goals

- Approval before publication unless a customer explicitly enables a reviewed, channel-specific policy.
- Isolate brands and agency clients; no cross-workspace retrieval.
- Flag pricing, statistics, competitor claims, and regulated content for human verification.

## Acceptance conditions

- The user can review inputs, evidence, output, and uncertainty before relying on consequential results.
- Every action is authorized for the current workspace and actor; cross-tenant access is denied and tested.
- External effects are disabled by default until the product owner approves a scoped policy and human-review path.
- Failures, incomplete data, and escalation are visible; retries do not duplicate irreversible work.
- Domain evaluation uses reviewed synthetic cases and named acceptance thresholds.

## Open product decisions

- Select channels and connectors for the initial MVP.
- Define evidence and reviewer rules for product claims, regulated industries, and auto-publishing.
