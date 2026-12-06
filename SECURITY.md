# Security Policy

## Principles

- Fail closed on authorization uncertainty
- Least privilege for agents
- Audit sensitive actions
- Human approval for transactional/high-risk actions
- Tenant isolation is a hard requirement
- No secrets in the repository

## Reporting

Until a formal contact is published, report security issues privately to the founder (do not open public issues for exploitable bugs).

## Scope (as the product grows)

- Agent Gateway
- Auth tokens and delegation
- Policy/approval bypasses
- Cross-tenant data access
- Plugin supply-chain concerns
- SSRF/injection via adapters

## Non-goals for early reports

Please do not file purely theoretical issues without a plausible attack path against implemented components.
