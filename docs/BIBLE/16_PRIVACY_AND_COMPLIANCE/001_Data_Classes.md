# 001 Data Classes

**Status:** Active (Stage 14 inventory — not a compliance claim)  
**Classification:** INTERNAL

Classes of data touched by the current private SoT. **No GDPR/CCPA/PCI certification is claimed.**

| Class | Examples | Storage today | Notes |
|-------|----------|---------------|-------|
| Platform credentials | Opaque agent tokens (hash only) | In-memory Auth store | Raw token shown once at issue |
| Identity metadata | agent_id, org_id, labels | In-memory | Tenant-scoped |
| Grants | per-action allow/deny | In-memory | AuthZ only |
| Approvals | approval_id, digest, status, decided_by | In-memory | Platform-owned |
| Decision / audit events | deny/allow/approve codes | In-memory | Operational |
| Demo business SoR | services, slots, bookings, party name | In-memory domain store | Demo only |
| Idempotency records | key + param digest + result | In-memory AE | EXECUTE only |
| Nonces | agent_id + nonce | In-memory TTL | Replay protection |

## Privacy posture (MVP)

- Prefer minimal booking party fields in demos  
- Do not log raw bearer tokens  
- Human site and gateway share domain only when explicitly composed for dual-interface demos  

ASSUMPTION: Production retention, DSR workflows, and regional residency are future Stage 30+ work.
