# Authentication Trust Model (Stage 9)

**Bound by:** AAS AuthN, Volume 15 Trust Model, ADR-012, ADR-021

## Separation

| Concern | Question | Stage |
|---------|----------|------:|
| **AuthN** | Who are you? | 9 |
| AuthZ | What are you allowed to do? | 9–10 |
| Policy | Is this request permitted under current rules? | 10 |
| Consent | Has the user consented? | 11+ |
| Approval | Has required approval been granted? | 11 |
| Execution | Perform the authorized action | 8 |
| Audit | Record what happened | 6+ |

## Untrusted agent

Agents are untrusted requesters. Never trust agent-provided claims of:

- authorization / permissions / grants
- user consent / approval
- role (as authz)
- tenant / identity

All security-sensitive identity claims MUST be independently verified by the platform (credential lookup by token hash).

## AuthN establishes

- `agent_id`
- `organization_id` (tenant binding from credential record)
- `credential_id` (metadata)

AuthN MUST NOT be interpreted as EXECUTE rights or any grant.
