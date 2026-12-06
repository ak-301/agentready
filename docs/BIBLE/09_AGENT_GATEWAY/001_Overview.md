# Agent Gateway — Overview

**Status:** Stage 6–12 (control plane + demo domain adapter; human site is separate)  
**Transport:** REST (first AAS binding; ADR-016)  
**Identity:** Control-plane entry for untrusted agents — **not** a booking application

## Role

The Agent Gateway accepts agent HTTP requests, assigns request/correlation identity, validates input, and runs a ordered pipeline of **separate** boundaries:

AuthN → AuthZ → Policy → capability/action resolution → Approval (when required) → Execution handoff → result validation → envelope response; Audit on terminal paths.

## What ships (Stages 6–12)

- FastAPI app factory (`agentready_gateway.app:create_app`)
- `GET /healthz` (control-plane liveness only; human sites must not depend on it)
- `GET /v1/businesses/{business_id}/discovery`
- `GET /v1/businesses/{business_id}/capabilities`
- `POST /v1/businesses/{business_id}/actions/{action_name}`
- AAS-shaped JSON envelopes
- Real AuthN + AuthZ + Policy + Approval + Action Engine defaults
- Action resolution via Capability Registry (tenant-scoped)
- Demo domain adapter wired to optional shared `DemoDomainStore`
- In-memory audit sink (not durable)

**Parallel (not this process):** `apps/demo-business` human site — independent of gateway.

## What is not shipped yet

- Approver UX / Approver AuthN
- Demo agent client (Stage 13)
- WordPress or production integrations
- Durable audit/registry/credential/approval/domain stores
- Permission Center UI

## Package layout

```text
services/gateway/src/agentready_gateway/
  app.py              # FastAPI factory
  container.py        # composition root (fail-closed defaults)
  pipeline/runner.py  # request pipeline
  boundaries/         # AuthN/AuthZ/Policy/Approval/Execution/Audit/RateLimit protocols
  domain/catalog.py   # legacy name snapshot (live resolve = registry)
  registry_adapter.py # Stage 7 registry resolution + discovery handoff
  http/               # envelopes, validation, errors
  api/v1/             # REST routes (transport only)
```
