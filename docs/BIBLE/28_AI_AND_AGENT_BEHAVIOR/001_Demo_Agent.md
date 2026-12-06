# 001 Demo Agent

**Status:** Active (Stage 13)  
**Classification:** INTERNAL / implementation PRIVATE

## Role

The Stage 13 **demo agent** is a deterministic HTTP tool client that exercises AgentReady’s control path for the first AAS demonstration workflow (appointment booking).

It is **not**:

- a production multi-agent runtime
- an LLM chat product
- a salon/booking SaaS client as the product itself

## Location

`apps/demo-agent/` — package `demo_agent`, CLI `demo-agent`.

## Flow

```text
discover → list_capabilities → list_services → check_availability
  → prepare_booking → (book denied: REQUIRES_APPROVAL)
  → human approve (external hook) → book_appointment → confirmation
```

## Authority boundaries

| Actor | May |
|-------|-----|
| Demo agent | Call Gateway with opaque bearer + nonce; propose prepare/book |
| Demo agent | **Must not** self-approve or claim grants/policy |
| Human / Approver hook | `ApprovalLifecycle.approve` (tests / future Approver UX) |
| AgentReady | AuthN → AuthZ → Policy → Approval → Action Engine → Audit |

## Human site

The demo agent never modifies `apps/demo-business`. Confirmation may appear in the shared domain SoR after a successful agent book (Stage 12 dual interface).

## Metrics

Client records per-step wall-clock timings (`FlowMetrics`). Browser baseline comparison is **not** available in Stage 13 (see Volume 24 / Stage 15).

## Related

- ADR-025
- `002_Tool_Use.md`, `003_Failure_Modes.md`
- Stage 13 completion record
