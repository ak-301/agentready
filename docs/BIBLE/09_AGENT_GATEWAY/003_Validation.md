# Validation

**Status:** Stage 6

## Rules

1. `business_id` path param MUST be a UUID.
2. Action POST body MUST be empty or a JSON object.
3. Client-supplied authority fields are **rejected** (`FORBIDDEN_CLIENT_AUTHORITY`), not stripped silently:
   - `policy`, `policy_decision`, `decision`
   - `approved`, `permission`, `permissions`, `grants`
   - `authorization`, `authz`, `principal`
   - `organization_id`, `agent_id` (tenant/agent binding is not a body claim)
4. Nested `approval` objects that look client-minted (`status` / `decision` / `approved` / `minted`) are rejected.
5. Action `params` MUST NOT nest the same authority keys.

## Rationale

Agents are untrusted requesters. Validation enforces that the gateway never treats agent- or LLM-shaped claims as AuthZ/Policy/Approval authority.
