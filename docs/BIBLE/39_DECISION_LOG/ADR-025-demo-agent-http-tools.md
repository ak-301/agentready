# ADR-025 — Demo Agent as HTTP Tool Client (No Self-Approve)

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-012, ADR-016, ADR-023, ADR-024, Stage 13

## Context

Stage 13 must connect one agent client through discover → availability → prepare → approval → book → confirmation without turning AgentReady into an LLM product or letting the agent grant itself authority.

## Decision

1. Implement `apps/demo-agent` as a **deterministic HTTP tool client** (`demo_agent`) over the existing Gateway AAS REST API.
2. Orchestrate the booking demonstration workflow in-process (`run_booking_flow`).
3. Treat **human approval as an injected hook** (`ApprovalLifecycle` in tests; CLI stops after prepare without a hook). The agent **must not** self-approve.
4. Record client step timings; **do not** invent a browser baseline (Stage 15).
5. Do not add public HTTP approve/decide endpoints in Stage 13.
6. Do not ship MCP, dashboard Approver UX, or WordPress in this stage.

## Consequences

- Smallest vertical slice reuses Stage 11–12 control plane
- Clear security boundary: requester ≠ approver
- CLI alone cannot complete booking without an out-of-band approve

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Agent calls a self-approve API | Violates ADR-012 / untrusted requester |
| LLM-only agent without tools layer | Harder to test; not needed for Stage 13 proof |
| Browser-automate human site for booking | Conflates human UX with agent path |

## Revisit if

Approver UX (HTTP/UI) ships — keep agent tools unchanged; swap hook implementation.
