# Trust Boundaries

**Bound by:** [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

## Trust boundaries

```text
[Untrusted] Agent Client ──API──▶ [Trusted] AgentReady Control Plane ──▶ [Trusted] Postgres
                                      │         (AuthN · AuthZ · Policy ·
                                      │          Approval · Execution · Audit)
                                      │
                                      ├──▶ [Trusted] Demo Adapter / demo domain DB
                                      │
[Semi-trusted] Approver UX ──auth──▶ Approval API (inside control plane)

[Untrusted content] Human website HTML ──MUST NOT──▶ authorize agent actions

[Independent] Human website process ──MUST NOT──▶ require control plane uptime for HTML
```

## Boundary rules

1. Everything entering the gateway from agents is **untrusted** input. Agents are requesters only.
2. Policy/approval authority lives only inside the control plane. Client- or LLM-supplied permission, policy outcome, or approval claims MUST be ignored.
3. An **LLM MUST NOT** determine authorization (grants) or policy (`ALLOW` | `DENY` | `REQUIRES_APPROVAL`).
4. Human website content MUST NOT be treated as an authorization signal.
5. Adapter is trusted to perform side effects only when invoked by the Action Engine after AuthN, AuthZ, policy, approval binding (when required), validation, and idempotency checks.
6. **Tenant isolation:** authenticated context binds `organization_id`. Cross-tenant IDs in requests MUST be ignored/overridden by that binding. All tenant-scoped reads/writes MUST filter by `organization_id` (application + schema).
7. AuthN, AuthZ, policy, consent/approval, execution, and audit remain separate enforcement points even when co-located in one process.

## Tenant isolation (explicit)

| Layer | Representation |
|-------|----------------|
| Trust | Tokens/credentials scoped to one organization |
| Data | `organization_id` on tenant-scoped tables (Volume 07) |
| Query | Mandatory tenant predicate from auth context; never trust client org claims alone |
| Audit | Events carry organization binding |

## Mapped threats (from Volume 15)

| Threat | Primary control in architecture |
|--------|----------------------------------|
| Unauthorized action | Gateway + AuthZ grants + Policy Engine |
| Fake consent | Platform approvals only |
| Fake business authz | Server AuthZ + policy only (not LLM) |
| Prompt injection | Tool allowlist + policy |
| Cross-tenant | Tenant-bound credentials + resource checks + `organization_id` filters |
| Approval replay/substitution | State machine + digest + idempotency |
| Duplicate execute | Idempotency records |
| Control plane outage | Human site independent (fail-safe) |

## Security review note

Architecture review against ADR-012 and non-negotiable principles: **pass (design)** after Stage 5 review-gate clarifications. Runtime verification deferred to Stages 9–14.
