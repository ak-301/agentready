# ADR-021 — Opaque Platform Bearer Tokens for Agent AuthN

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-012, AAS `010_Authentication.md`, Stage 9, Volume 07 entities

## Context

Stage 9 must authenticate agents without authorizing them. Token format was previously open. Agents must not mint permission/identity tokens.

## Decision

1. Use platform-issued **opaque** bearer tokens (`ar_agt_…`) with **SHA-256 hash** storage.
2. Verified identity includes `agent_id`, `organization_id`, `credential_id` from the credential record — never from request body.
3. Require `X-AR-Nonce` for replay protection (per-agent single use within TTL).
4. Reject self-minted JWTs as AgentReady credentials.
5. Support issue / rotate / revoke / expire lifecycle in `agentready_auth`.
6. Wire `GatewayBearerAuthenticator` as default AuthN; keep AuthZ/Policy/Approval fail-closed until later stages.
7. AuthN MUST NOT evaluate permissions, policy, consent, or approval.

## Consequences

- Clear AuthN≠AuthZ separation
- In-memory store for Stage 9; schema already sketched in Volume 07
- Callers need Authorization + X-AR-Nonce for authenticated requests

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Unverified JWT claims from agents | Trusts untrusted requester |
| AuthN tokens embedding grants | Collapses AuthN/AuthZ |
| No replay protection | Weaker than Stage 9 goal |

## Revisit if

OIDC/enterprise SSO required — add as additional verified IdP binding without accepting client-minted grants.
