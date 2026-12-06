# Action Engine — Security Notes

| Topic | Stance |
|-------|--------|
| No AuthZ in engine | No authorize/evaluate_policy/grant APIs |
| Fail closed | Incomplete auth context refused |
| Approval | Engine refuses `REQUIRES_APPROVAL` / required approval without `approval_validated` |
| Client claims | Params cannot include authority-shaped keys |
| Tenant | org in auth context must match request org |
| DemoApprovalGate | Legacy Stage 8 bridge; default is `GatewayApprovalService` (Stage 11) |

## TODOs

- Durable idempotency + execution records (Postgres)
- Production adapters (WordPress later)
