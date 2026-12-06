# Business Identity (AAS v0.1)

## Definition

A **Business** is the tenant that owns capabilities, resources, policies, and audit scope.

## Requirements

1. Every agent request that targets tenant data MUST be bound to a `business_id` (or equivalent tenant identifier) established by the platform after authentication/routing.
2. Clients MUST NOT be able to select another tenant’s `business_id` to escalate access. Mismatch MUST result in `DENY` / error.
3. Discovery responses MUST include:
   - `business_id`
   - `name` (display)
   - `aas_version` supported
   - `interface_version` (business surface version)
4. Discovery SHOULD include timezone when scheduling actions exist.
5. Business identity MUST NOT imply that the human website was modified.

## Example (informative)

```json
{
  "business_id": "biz_demo_001",
  "name": "Demo Service Studio",
  "timezone": "America/New_York",
  "aas_version": "0.1",
  "interface_version": "1.0.0"
}
```
