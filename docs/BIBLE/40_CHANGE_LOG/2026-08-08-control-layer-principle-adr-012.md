# 2026-08-08 — Control-Layer Product Principle (ADR-012)

- **Stage:** 1 (refinement; Stage 2 not started)
- **Date:** 2026-08-08
- **Reason:** Incorporate controlled agent access, permissions, human approval, and trust model as foundational product/architecture principles

## Changes

- ADR-012: agent autonomy opt-in and policy-controlled
- Trust Model; Access Levels 1–4; Permission Center concept
- Policy engine docs; Approval object/flow; Threat model expansion
- AAS trust/permission concept graph
- Vision/principles/positioning/competitive/pitch updates
- Stage 2 PRD checklist stub (documentation only)
- ENGINEERING.md principles updated

## Architecture impact

Binds future Stages 9–14 design; no runtime code added

## Security impact

Documents untrusted-agent posture, policy≠LLM, approval binding, high-risk DENY for MVP

## Migration required

No code migration. Cite ADR-012 in Stage 2+ PRD/architecture.

## Intentionally unimplemented

Permission engine, approval service, auth runtime, Permission Center UI
