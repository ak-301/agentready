# Non-Negotiable Architecture Principles

**Status:** Normative for all architecture and subsequent implementation  
**Date:** 2026-08-08  
**Review gate:** Architecture must preserve these principles. Violations require correction before Stage 6.

These principles bind Volume 06, Volume 07 (control-plane schema), Volume 08 (transports), and ADRs 001–017. Demo booking content is illustrative of the **first workflow**, not the product identity.

| # | Principle | Architecture representation |
|---|-----------|------------------------------|
| 1 | AgentReady is an **agent-accessibility / control platform**, not a booking application | Control plane owns authn/authz/policy/approval/execution/audit; booking tables live only under **demo domain** adapters (`demo_*`), never as the core product model |
| 2 | Appointment booking is only the **first demonstration workflow** | MVP actions (`prepare_booking`, `book_appointment`) are a conformance profile, not the platform taxonomy; new verticals add capabilities/actions, not a rewrite |
| 3 | The **human-facing website is independent** from the AgentReady control plane | Separate process/container; human UX MUST NOT depend on gateway for render |
| 4 | **Failure of AgentReady** must not unnecessarily take down the human website | Fail-safe deployment rule; site serves without healthy control plane |
| 5 | AI agents are **untrusted requesters** | Trust boundary: agent → untrusted input at gateway; no client-minted authority |
| 6 | The **LLM cannot determine authorization** | Policy Engine and AuthZ are platform code; LLM prompts MUST NOT decide ALLOW/DENY/REQUIRES_APPROVAL or grants |
| 7 | AuthN, AuthZ, policy, consent/approval, execution, and audit remain **separate concerns** | Distinct modules/services with clear responsibilities; no collapsed “AI decides” blob |
| 8 | Architecture is **capability/action generic**; not hard-coded around salons or booking | Core catalogs and pipelines are named by capability/action; salon/demo branding is demo packaging only |
| 9 | **REST is the initial transport**, not the definition of the entire AgentReady protocol | REST adapters call shared use-cases; other transports may be added |
| 10 | **AAS** remains the conceptual/specification layer **above** individual transports | Normative semantics live in Volume 05; OpenAPI/REST are bindings |
| 11 | Modular monolith can evolve into independently deployable services **without rewriting the core domain model** | Module seams + shared domain types; extraction changes deploy topology, not entity meaning |
| 12 | **Security trust boundaries** and **tenant isolation** are explicitly represented | Trust boundaries doc + `organization_id` on all tenant-scoped data and query paths |

## Anti-patterns (MUST NOT)

- Framing AgentReady as “an AI booking product” or replacing the human site’s booking UX as the product
- Putting salon- or booking-specific types in core gateway/policy modules
- Letting agent- or LLM-supplied fields set grants, policy outcomes, or approvals
- Coupling human site uptime to control-plane health
- Treating REST paths as the sole protocol definition of AAS
- Designing module boundaries that force a domain rewrite to split services later

## Related

- [001_System_Overview.md](./001_System_Overview.md)
- [002_Logical_Architecture.md](./002_Logical_Architecture.md)
- [008_Trust_Boundaries.md](./008_Trust_Boundaries.md)
- AAS [001_Specification.md](../05_AGENT_ACCESSIBILITY_SPECIFICATION/001_Specification.md)
- ADR-001, ADR-003, ADR-007, ADR-012, ADR-014, ADR-016
