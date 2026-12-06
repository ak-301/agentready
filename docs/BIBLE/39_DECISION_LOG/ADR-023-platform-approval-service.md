# ADR-023 — Platform Approval Service with Scoped Lifecycle

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-012, ADR-013, ADR-020, AAS `012_Consent_Approval.md`, Stage 11

## Context

Stage 11 must implement human approval for transactional actions (`book_appointment`) without collapsing AuthN/AuthZ/Policy, and without trusting agent-reported consent.

## Decision

1. Implement `agentready_approval` with `ApprovalLifecycle` owning create / approve / reject / cancel / expire / validate / execute.
2. Default gateway Approval boundary = `GatewayApprovalService` (replace fail-closed default).
3. `prepare_booking` creates platform `PENDING` approvals (default TTL **1 hour**).
4. EXECUTE re-validates: `APPROVED`, not expired, digest match, agent/org/action binding.
5. Record every approval decision in `DecisionLog` (`kind=approval`) and emit `approval.*` audit events.
6. Approver UX channel remains an open question; lifecycle API is the Stage 11 control surface.
7. `DemoApprovalGate` is legacy test bridge only.

## Consequences

- `book_appointment` cannot succeed without human approve
- Parameter substitution fails with `APPROVAL_DIGEST_MISMATCH`
- In-memory store for Stage 11; Volume 07 remains the durable model

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Keep adapter-minted approvals as source of truth | Violates platform-issued AAS rule |
| Auto-approve in default runtime | Undermines human approval |
| LLM consent | Violates ADR-012 |

## Revisit if

Approver AuthN / notification channel chosen — extend without merging into AuthZ/Policy.
