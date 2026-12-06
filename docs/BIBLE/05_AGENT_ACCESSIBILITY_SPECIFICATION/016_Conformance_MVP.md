# MVP Conformance Profile (AAS v0.1)

An implementation claiming **AgentReady MVP conformance** MUST satisfy this profile.

## Required actions

- `list_services` or `search_services`
- `get_service`
- `check_availability`
- `prepare_booking`
- `book_appointment`

## Required behaviors

1. Authenticated agent API (no anonymous execute).
2. Human website remains independent (fail-safe).
3. `check_availability` does not book.
4. `prepare_booking` does not finalize booking; returns/creates approval material.
5. `book_appointment` commits only with valid approval binding.
6. Deny or omit payments/account high-risk actions.
7. Structured errors; idempotent book execute; audit as in `015_Auditability.md`.
8. Cross-tenant denial.

**Stage 12 demo note:** Controlled demo (Cedar & Co.) proves behaviors 2 and the agent action path against a shared domain SoR via `BusinessAdapter`. Human booking on the website is a separate human UX path and MUST NOT replace AAS approval requirements for agents. WordPress plugin is not required for this profile (see ADR-007 / ADR-024).

## Explicitly not required for MVP conformance

- Permission Center UI
- WordPress plugin
- Cancel appointment (agent); human-site cancel MAY exist outside AAS
- Multi-agent differentiated grants (SHOULD design for; MAY ship single-agent demo grants)
- Protocol adapters beyond one transport
- Production readiness / durable stores

## Test mapping

Acceptance criteria in Volume 03 `005_Acceptance_Criteria.md` are the product test interpretation of this profile.
