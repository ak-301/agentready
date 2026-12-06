# Action Engine — Overview

**Status:** Stage 8 implemented  
**Identity:** Control-plane executor — **not** a booking product and **not** an authorizer

## Separation of concerns

| Component | Question |
|-----------|----------|
| Capability Registry | What capabilities/actions exist? |
| Policy | Is this action permitted? (`ALLOW` / `DENY` / `REQUIRES_APPROVAL`) |
| Approval | Has required human approval been obtained? |
| **Action Engine** | Execute the already-authorized action |

## Non-negotiable pipeline

```text
Agent → AuthN → AuthZ → Policy → Approval(when required) → Action Engine → Adapter → Business System → Audit
```

The Action Engine MUST NOT authorize agents, interpret permission claims, bypass Policy/Approval, grant permissions, or become a second policy engine.

## Stage 8 deliverables

- `ActionEngine` with fail-closed `AuthorizationContext` validation
- Input/output JSON Schema validation (registry schemas)
- In-memory idempotency for Level 4 EXECUTE
- Timeouts (+ read retry once)
- `DemoBusinessAdapter` for first AAS demo workflow (generic, not salon-hardcoded)
- Gateway `ActionEngineHandoff`
- `DemoApprovalGate` (Stage 8 bridge only; full Approval Service = Stage 11)
