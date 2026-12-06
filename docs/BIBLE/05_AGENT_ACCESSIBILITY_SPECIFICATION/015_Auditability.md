# Auditability (AAS v0.1)

## Requirements

1. Implementations MUST record audit events for:
   - policy decisions on EXECUTE / approval-gated flows
   - approval lifecycle transitions (create/approve/reject/expire/cancel)
   - EXECUTE attempts and outcomes (success/failure)
   - authentication failures at anomalous volume SHOULD be logged (implementation detail)
2. Audit events MUST include: timestamp, `business_id`, `agent_id` (if known), `request_id`/`correlation_id`, action name, policy decision (when applicable), outcome.
3. Audit events MUST NOT store secrets (raw tokens, passwords). PII SHOULD be minimized/redacted.
4. Agents MUST NOT be able to modify or delete audit events through the agent interface.
5. Businesses SHOULD be able to retrieve audit records in later product stages (dashboard); AAS requires retention capability even if UI is absent in MVP.
