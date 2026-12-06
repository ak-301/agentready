# Authentication (AAS v0.1)

## Purpose

Answer: **Who is calling?** (agent / operator). Separately from authorization and approval.

## Requirements

1. Implementations MUST authenticate agent callers for MVP agent API access (discovery and actions), unless an explicitly documented public-read exception exists. **MVP conformance profile REQUIRES authentication for all agent API calls.**
2. Credentials MUST be platform-issued or platform-validated (e.g., token). Agents MUST NOT mint their own “permission tokens.”
3. Authenticated context MUST establish at least: `agent_id` (and/or `operator_id`) and MUST bind tenant scope.
4. Expired or revoked credentials MUST fail closed (`UNAUTHENTICATED` or equivalent).
5. Authentication MUST NOT be interpreted as authorization to EXECUTE.
6. User authentication/delegation MAY be added later; if present, it MUST be distinct from agent authentication.

## Non-requirements (v0.1)

- Specific JWT algorithms, OIDC vendors, or token formats are implementation details (Stage 9 ADR).
- Human website login UX is out of scope for AAS.

## Mapping

See Volume 12 for implementation design. This document is normative intent for interoperable behavior.

**Implementation note (Stage 9 / ADR-021):** Opaque platform bearer tokens (`ar_agt_…`), hash-only storage, `X-AR-Nonce` replay protection. AuthN MUST NOT evaluate AuthZ/Policy/Approval.
