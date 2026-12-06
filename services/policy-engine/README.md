# Policy Engine (Stage 10)

AuthZ grants + platform Policy decisions for the AgentReady control plane.

**Package:** `agentready_policy`  
**ADR:** ADR-022

## Boundaries

| Concern | Type | Role |
|---------|------|------|
| AuthZ | `GrantAuthorizer` | Permission grants — may this agent request this action? |
| Policy | `PlatformPolicyEngine` | ALLOW / DENY / REQUIRES_APPROVAL |
| Logging | `DecisionLog` | Every AuthZ and Policy decision |

Neither is AuthN. Neither is Approval. Neither uses an LLM.

## Defaults (AAS MVP)

- Discovery/read/prepare → ALLOW
- `book_appointment` → REQUIRES_APPROVAL
- Unknown / high-risk → DENY

## Wiring

Gateway container defaults wire grant AuthZ + platform Policy after AuthN. Approval remains fail-closed until Stage 11 (DemoApprovalGate may be injected for demos).
