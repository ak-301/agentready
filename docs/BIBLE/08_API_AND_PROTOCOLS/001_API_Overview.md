# API Overview

**Status:** Stage 4 (clarified at architecture review gate)  
**Normative contract:** AAS v0.1 (Volume 05) — conceptual/specification layer  
**First transport binding:** REST (ADR-016) — not the entire AgentReady protocol

## Style

- Versioned HTTP API under `/v1/...` (REST binding)
- JSON request/response envelopes per AAS `006_Schemas.md`
- Auth via `Authorization: Bearer <platform opaque token>` (Stage 9 / ADR-021)
- Replay protection via `X-AR-Nonce` (required with AuthN)
- Idempotency via `Idempotency-Key` on EXECUTE
- Handlers invoke shared use-cases (AuthN → AuthZ → Policy → Approval → Execution → Audit); they do not redefine AAS

## Logical endpoint groups (informative names)

MVP paths illustrate the **first demo workflow** (appointment booking). The platform remains capability/action generic.

| Group | Examples |
|-------|----------|
| Discovery | `GET /v1/businesses/{id}/discovery` |
| Services | `GET /v1/businesses/{id}/services`, `GET .../services/{sid}` |
| Availability | `POST /v1/businesses/{id}/actions/check_availability` |
| Demo booking actions | `POST .../actions/prepare_booking`, `POST .../actions/book_appointment` |
| Approvals | `POST /v1/approvals/{id}/approve`, `POST .../reject` |
| Health | `GET /healthz` (no secrets; human site MUST NOT depend on this for HTML) |

Exact OpenAPI artifacts land with Gateway implementation (Stage 6); this volume defines intent.

## Error model

Structured AAS errors; HTTP status mapping TBD in OpenAPI (e.g., 401 authn, 403 deny, 409 conflict/idempotency, 429 rate limit).

## Future transports

MCP and others map to the same AAS use-cases via adapters. They MUST NOT become a second source of truth for policy or approval semantics.
