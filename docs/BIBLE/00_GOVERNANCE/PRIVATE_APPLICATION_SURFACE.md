# Private Application Surface (Conceptual)

**Status:** Architecture — **not implemented** in current MVP stages  
**Classification:** INTERNAL  
**Related:** [PRODUCT_ACCESS_MODEL.md](./PRODUCT_ACCESS_MODEL.md)

## Goal

An authenticated area **inside AgentReady** for founder/internal project information. Same product brand. Not a second product.

## Possible sections (future)

- Project Status  
- Founder Bible (gated)  
- Architecture (detailed)  
- Research / Experiments  
- Roadmap (unreleased)  
- Internal Decisions  
- Security (internal)  
- Future Product / commercial planning  

## Security requirements (non-negotiable when built)

| Rule | Requirement |
|------|-------------|
| Server-side AuthN | Required on every private route/API |
| Server-side AuthZ | Role/permission checked on server |
| Fail closed | Missing/invalid auth → deny |
| No UI-only security | Hidden URLs / JS hiding / client checks are insufficient |
| No public endpoints for private data | Private resources must not leak via public APIs |

## Future RBAC

| Role | Intent |
|------|--------|
| `PUBLIC` | Unauthenticated public surface only |
| `AUTHENTICATED_USER` | Explicitly granted private project info |
| `PROJECT_ADMIN` | Founder/admin capabilities |

Do **not** hard-code this into the agent-control MVP unless a stage explicitly requires it. Prefer documenting now; implement in a later dashboard/auth stage.

## Evolution

Design so AgentReady can later support multi-user/commercial use without a fundamental product rewrite — without building full SaaS prematurely.
