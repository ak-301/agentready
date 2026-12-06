# 003 Failure Modes

**Status:** Active (Stage 13)

## Observed / tested

| Failure | Agent behavior | Control-plane outcome |
|---------|----------------|----------------------|
| Book before approve | Pre-approve attempt in flow | `403` + `policy.decision=REQUIRES_APPROVAL` |
| No approver hook | CLI / `approve=None` | Stops after prepare; prints `approval_id` |
| Approval rejected | External reject then book | `403` (approval invalid / requires approval) |
| Bad / missing token | Discover/actions | `401`/`403` |
| No slots | Availability empty | Flow raises `NO_SLOTS` |

## Design principles

- Fail closed: no silent booking
- Agent errors are requester errors, not authority
- Human site remains available if agent/gateway path fails (Stage 12 isolation)

## Deferred

- Approver UX channel timeouts / notification failures
- Network partition retries beyond httpx defaults
- Formal eval harness failure taxonomy (Stage 15)
