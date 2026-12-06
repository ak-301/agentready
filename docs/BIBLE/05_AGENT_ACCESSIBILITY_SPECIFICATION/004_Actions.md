# Actions (AAS v0.1)

## Definition

An **Action** is a named operation with typed input/output, access level, and policy binding.

## Normative MVP action set

| Action | Access level | Default policy | Side effect |
|--------|-------------:|----------------|-------------|
| `list_services` | 2 | ALLOW | None |
| `get_service` | 1 | ALLOW | None |
| `check_availability` | 2 | ALLOW | None |
| `prepare_booking` | 3 | ALLOW (creates approval when execute would require it) | No final booking |
| `book_appointment` | 4 | REQUIRES_APPROVAL | Creates booking when executed |

`search_services` MAY be provided as an alias or superset of `list_services` with query params.

`cancel_appointment` is NOT required in MVP conformance; if offered, it MUST be approval-gated or denied by default.

## Requirements

1. Every action MUST declare `access_level` ∈ {1,2,3,4}.
2. Level 4 actions MUST run the execution pipeline defined in `011_Authorization_Policy.md` and `012_Consent_Approval.md`.
3. `book_appointment` MUST NOT finalize a booking unless policy allows execution under a valid approval binding (MVP: approval required).
4. `prepare_booking` MUST NOT finalize a booking.
5. Action names MUST be stable within a major `interface_version` or be versioned explicitly.
6. Implementations MUST validate inputs against the declared schema before policy side effects beyond validation errors.
7. The Action Engine (runtime executor) MUST run only after AuthN, AuthZ, Policy, and Approval-when-required succeed; it MUST NOT authorize or evaluate policy (ADR-020).

**Implementation note (Stage 8):** `agentready_action_engine` + `DemoBusinessAdapter` implement read→prepare→book for the demo workflow only.
