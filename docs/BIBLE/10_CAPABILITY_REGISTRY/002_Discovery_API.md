# Discovery API (Registry + Gateway)

**Status:** Stage 7

## Endpoints (REST binding of AAS)

| Method | Path | Action |
|--------|------|--------|
| GET | `/v1/businesses/{business_id}/discovery` | `get_discovery` |
| GET | `/v1/businesses/{business_id}/capabilities` | `list_capabilities` |

Both enter the Agent Gateway pipeline (AuthN → AuthZ → Policy → registry resolution → discovery handoff). Default AuthN remains fail-closed (501) until Stage 9.

## Discovery document fields

- `aas_version`, `interface_version`, `organization_id`, `provisioned`, `aas_profile`
- `capabilities[]` with `enabled` / `status` and nested discoverable actions
- Per action: name, description, input/output schemas, access_level, risk_level, required_permissions, default_policy_hint, interface_version, status
- `notices[]` including `HINTS_ARE_NOT_AUTHORIZATION` and `REGISTRY_DOES_NOT_AUTHORIZE`

## Normative reminder (AAS)

Agents MUST NOT treat discovery hints as authorization. Server-side AuthZ/Policy remain authoritative.
