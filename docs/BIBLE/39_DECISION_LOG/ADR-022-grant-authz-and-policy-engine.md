# ADR-022 — Separate Grant AuthZ and Platform Policy Engine

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-012, ADR-021, AAS `011_Authorization_Policy.md`, Stage 10

## Context

Stage 10 must implement ALLOW/DENY/REQUIRES_APPROVAL without collapsing AuthN or Approval, and without letting an LLM decide permissions.

## Decision

1. Implement `agentready_policy` with two boundaries:
   - **GrantAuthorizer** (AuthZ): permission grants per `(org, agent, action)`
   - **PlatformPolicyEngine** (Policy): ALLOW / DENY / REQUIRES_APPROVAL
2. Evaluation order: AuthN → AuthZ → Policy → Approval → Execution.
3. Log every AuthZ and Policy decision (`DecisionLog`).
4. AAS MVP code defaults; optional priority overrides; unknown/high-risk → DENY.
5. Never trust client policy/permission fields; never use an LLM.
6. Approval Service remains Stage 11 (fail-closed or demo gate only).

## Consequences

- Clear AuthZ vs Policy separation
- Valid AuthN without grants fails at AuthZ
- `book_appointment` defaults to REQUIRES_APPROVAL

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Single “authz policy” blob | Collapses distinct concerns |
| LLM policy | Violates ADR-012 |
| Implicit grants from AuthN | AuthN ≠ AuthZ |

## Revisit if

Attribute-based rules needed beyond action grants — extend Policy without merging AuthN.
