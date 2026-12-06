# Registration Model

**Status:** Stage 7

## Library API (no agent self-registration)

| Method | Purpose |
|--------|---------|
| `provision_mvp_profile(organization_id)` | Seed AAS v0.1 demo-workflow capabilities for a tenant |
| `register_capability(capability)` | Register/replace a capability owned by `capability.organization_id` |
| `set_capability_status(org, name, status)` | enabled / disabled / deprecated (propagates to actions) |
| `list_capabilities` / `get_capability` / `resolve_action` | Tenant-scoped reads |
| `build_discovery_document(org)` | Descriptive discovery payload |

## Rules

1. Every capability and action MUST carry `organization_id`.
2. Cross-tenant action organization mismatch on register → `TenantIsolationError`.
3. Disabled capabilities are omitted from action resolution (`require_enabled=True`) and expose empty action lists in discovery while remaining visible with `enabled: false`.
4. Registration does not grant any agent permission.

## Out of scope (later)

- Durable Postgres-backed registry tables
- Business dashboard UI for enablement (Stage 17)
- Automatic capability detection product feature
