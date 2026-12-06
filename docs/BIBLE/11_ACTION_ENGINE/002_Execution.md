# Execution

**Status:** Stage 8

## AuthorizedExecutionRequest

Built by the gateway handoff only after AuthN/AuthZ/Policy (/Approval) succeed. Includes:

- tenant + agent identity
- `authn_completed` / `authz_completed` / `policy_completed` flags
- policy decision
- approval_required / approval_validated / approval_id
- action name, params, schemas, access level, idempotency key

Missing/invalid context → `AUTHORIZATION_CONTEXT_INVALID` (fail closed).

## Adapter invocation

Generic `BusinessAdapter.invoke(organization_id, action_name, params, approval_id)`.

Stage 8 ships `DemoBusinessAdapter` supporting:

1. Read: `list_services`, `search_services`, `get_service`, `check_availability`
2. Prepare: `prepare_booking` (creates PENDING approval material; no final booking)
3. Execute: `book_appointment` (after approval binding + idempotency)

Discovery actions are served via registry builders inside the engine (still post-authorization).

## Audit

Gateway continues to write terminal audit events. Engine does not replace the audit boundary.
