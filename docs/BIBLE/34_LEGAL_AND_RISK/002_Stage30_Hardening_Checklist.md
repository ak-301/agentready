# Stage 30 — Production Hardening Checklist

**Date:** 2026-12-06  
**Status:** Checklist executed against current demo SoT — remaining risks filed honestly

| Area | Outcome | Notes |
|------|---------|-------|
| Security audit (Stage 14 suite) | PASS (automated) | Re-run pytest security paths |
| Dependency review | PARTIAL | Pin in pyproject; no full SCA vendor |
| API review | PASS | AAS REST unchanged |
| AuthZ review | PASS | Grants + policy fail-closed |
| Privacy review | NOTES ONLY | V16 non-claims |
| Backup/DR drill | N/A durable | In-memory; DR.md documents rebuild |
| Load (Stage 21 script) | MEASURED local | Not prod SLO |
| Failure recovery | PASS demo | Human site independent of gateway |
| Incident response plan | DRAFT | See below |
| Monitoring | PARTIAL | Observability package counters + logs |
| Docs review | PASS for stages 0–30 slices | Public publish remains gated |

## Remaining risks (do not weaken authz to “pass”)

1. No durable Postgres for credentials/approvals/idempotency
2. No Approver UX
3. No WordPress production plugin
4. Rate limit default off
5. 0 customer interviews

## IR draft

1. Rotate credentials via Auth store  
2. Disable grants / revoke agents  
3. Keep human site up  
4. Capture audit/decision logs  
5. Postmortem in V38 when real incidents exist  
