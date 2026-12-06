# Secure Defaults

- Agents are untrusted requesters
- Fail closed on authz uncertainty
- Default WRITE = deny or require approval
- MVP `book_appointment` = REQUIRES_APPROVAL
- Payments / account / sensitive = DENY
- Ignore client-supplied “policy” or “approved” booleans
- Approvals scoped + expiring + digest-bound
- Re-check authz (and availability when needed) at execute
- Idempotency keys on EXECUTE
- Audit all policy decisions and executions
- Human website independent if AgentReady is down
