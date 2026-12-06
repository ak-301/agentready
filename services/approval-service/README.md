# Approval Service (Stage 11)

Human consent / approval boundary for transactional actions.

**Package:** `agentready_approval`  
**ADR:** ADR-023

## Boundaries

| Concern | Role |
|---------|------|
| ApprovalLifecycle | create / approve / reject / cancel / expire / validate / execute |
| GatewayApprovalService | Pipeline evaluate at EXECUTE |
| DecisionLog (`kind=approval`) | Every decision recorded |
| Audit hook | approval.* events to AuditWriter |

Not AuthN. Not AuthZ. Not Policy. Not an LLM. Platform-issued only.

## MVP booking

1. `prepare_booking` → creates `PENDING` approval (TTL 1h default)
2. Human `approve` / `reject` / `cancel` via lifecycle API (UX channel TBD)
3. `book_appointment` → `REQUIRES_APPROVAL` + validate binding → Action Engine → `EXECUTED`
