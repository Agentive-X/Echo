# Echo product overview

## Status and source

This working product brief is based on the public product page reviewed on 2026-11-30. It describes intended behavior, not proof of implementation or production readiness. See https://www.agentivex.online/agents/echo.

## MVP implementation status

The current local prototype displays one fixed, generic campaign example for a fictional brand. The UI has no brand/client data input, and the API only serves the static sample.

The prototype has no AI/model integration, channel-specific adaptation, analytics, channel connector, publishing action, authentication, or persistence. It is not based on approved product facts and is not ready for customer use.

## Users and outcome

Marketing assistant that learns a brand profile and turns one brief into channel-ready campaigns, content, email, and performance-informed revisions.

## Target primary workflows

- Ingest brand guidelines, approved product facts, examples, and prohibited claims.
- Clarify campaign audience, objective, channels, and deadlines.
- Generate channel-specific drafts and variants for review; publish only under explicit policy.

## Prototype workflow

1. Load a fixed fictional campaign example from the local API.
2. Review the generic copy and explicit draft-only limitations.

This prototype does not implement brand onboarding, channel-specific drafting, analytics, or publishing.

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
