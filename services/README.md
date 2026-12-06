# Services

| Service | Purpose | Stage |
|---------|---------|------:|
| `gateway/` | Agent Gateway | 6 |
| `capability-registry/` | Capability Registry (descriptive catalog; not AuthZ) | 7 |
| `action-engine/` | Action Engine (post-authorization execution only) | 8 |
| `auth/` | Authentication (identity only; ADR-021) | 9 |
| `policy-engine/` | AuthZ grants + Policy (ADR-022) | 10 |
| `approval-service/` | Human approval (ADR-023) | 11 |
| `analytics/` | Analytics + readiness inputs | 17–18 |
| `audit-service/` | Audit trail | 6+ |

Early MVP may colocate some services in one FastAPI app **if** an ADR documents the modular monolith choice. Split when boundaries hurt.

**Stages 9–11:** AuthN → AuthZ → Policy → Approval → Action Engine. Booking remains demo workflow only.
