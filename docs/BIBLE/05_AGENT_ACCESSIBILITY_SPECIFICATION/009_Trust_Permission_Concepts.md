# AAS Concepts — Trust, Permission, Approval Graph

**Status:** Normative overview (AAS v0.1)  
**ADR:** ADR-012

## Required concepts

1. Agent Identity — `010_Authentication.md`  
2. Business Identity — `017_Business_Identity.md`  
3. User Identity — approver/principal in `012_Consent_Approval.md`  
4. Capability — `003_Capabilities.md`  
5. Resource — `005_Resources.md`  
6. Action — `004_Actions.md`  
7. Permission — grants in `011_Authorization_Policy.md`  
8. Policy — ALLOW/DENY/REQUIRES_APPROVAL  
9. Consent — user decision  
10. Approval — platform object  
11. Execution — Level 4 pipeline  
12. Result — envelope `result`  
13. Audit Event — `015_Auditability.md`  
14. Risk Level — policy input  
15. Version — `008_Versioning.md`  
16. Idempotency — `013_Idempotency.md`  
17. Error — `007_Errors.md`  
18. Rate Limit — `014_Rate_Limits.md`  

## Relationship diagram

```text
Agent Identity ──┐
User Identity ───┼──► Permission ──► Policy ──► ALLOW | DENY | REQUIRES_APPROVAL
Business Identity┘         │                              │
                           │                              ├─ DENY → Error + Audit
Capability → Action → Resource                            ├─ REQUIRES_APPROVAL → Approval
                           │                              │         │
                           │                              │    Consent/Approve
                           │                              │         │
                           └──────────────► Execution ◄───┘ (if ALLOW or approved)
                                                 │
                                            Idempotency
                                                 │
                                              Result
                                                 │
                                             Audit Event
```

## Normative intent

- Agents **request**; platform **decides**.
- Approvals are platform-issued, scoped, expiring, digest-bound.
- Execution produces Result + Audit Event.
