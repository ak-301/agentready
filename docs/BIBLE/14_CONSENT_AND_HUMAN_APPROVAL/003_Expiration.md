# Approval Expiration

**Status:** Stage 11

- Every approval has `expires_at`
- Expired approvals cannot authorize execution (`APPROVAL_EXPIRED`)
- Lazy expiry applied on `get` / `validate_for_execute`
- MVP default TTL: **1 hour** for booking approvals (ADR-023)
- After expiry: agent must create a new prepare/request
