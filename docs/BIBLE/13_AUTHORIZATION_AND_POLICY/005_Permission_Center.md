# Agent Permission Center (Product Concept)

**Status:** Documented concept — UI not implemented (expected around Stage 17)  
**Purpose:** Let businesses configure what agents may see and do.

---

## Conceptual grid

```text
                    AGENT PERMISSIONS

                    READ       WRITE
Products             ✓           ✗
Prices               ✓           ✗
Availability         ✓           ✗
Bookings             ✓          🔒
Cancellations        ✓          🔒
Payments             ✗           ✗
Customer Data        ✗           ✗
Account Changes      ✗           ✗
```

Legend:

- **✓** Allowed (subject to authn and rate limits)
- **🔒** Allowed only with **REQUIRES_APPROVAL** (or stronger)
- **✗** Denied

Exact UI/UX TBD. Underlying model must support this grid.

---

## Underlying model (documentation)

For each `(business, agent_scope?, resource_class, action_class)`:

| Field | Meaning |
|-------|---------|
| `effect` | allow / deny / require_approval |
| `max_access_level` | 1–4 |
| `rate_limit_ref` | optional |
| `risk_level` | informational + policy input |
| `enabled` | capability toggle |

**Do not assume one global permission applies to every agent.** Per-agent or per-operator grants are a design goal when identity exists.

---

## Business controls (checklist)

- Which agents/operators are accepted
- Which capabilities are exposed
- Which actions are available
- Which data is visible
- Which actions require approval
- Which actions are permanently denied
- Rate limits
- Risk classification
- Agent-specific permissions where supported

---

## MVP defaults (appointment wedge)

| Resource/Action | READ | WRITE |
|-----------------|------|-------|
| Services | ✓ | ✗ |
| Availability | ✓ | ✗ |
| Bookings | ✓ (own/ref as designed) | 🔒 execute book |
| Cancellations | TBD | 🔒 or ✗ in v1 |
| Payments | ✗ | ✗ |
| Customer PII beyond need | ✗ | ✗ |
| Account changes | ✗ | ✗ |
