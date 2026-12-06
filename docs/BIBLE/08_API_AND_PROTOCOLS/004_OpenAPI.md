# OpenAPI

**Status:** Stage 6 partial

## Current

FastAPI auto-generates OpenAPI at `/docs` and `/openapi.json` when the gateway runs.

Normative semantics remain AAS Volume 05. OpenAPI is the REST binding artifact, not a replacement for AAS.

## Stage 6 endpoints reflected

- `GET /healthz`
- `GET /v1/businesses/{business_id}/discovery`
- `POST /v1/businesses/{business_id}/actions/{action_name}`

Envelope schemas are implemented in `agentready_gateway.http.envelopes`.

## Later

- Publish checked-in OpenAPI snapshot under `packages/schemas` when AuthN shapes stabilize (Stage 9+)
- Map AAS error codes to HTTP consistently in generated docs
