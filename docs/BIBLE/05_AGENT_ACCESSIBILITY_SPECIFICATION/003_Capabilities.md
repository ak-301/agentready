# Capabilities (AAS v0.1)

## Definition

A **Capability** is a named business ability that groups related actions (e.g., `services`, `availability`, `booking`).

## Requirements

1. Each capability MUST have a stable `name` within an `interface_version`.
2. A capability MUST list zero or more actions.
3. If a capability is disabled, all of its actions MUST be non-executable (`DENY` or equivalent).
4. Enabling a capability MUST NOT by itself grant Level 4 EXECUTE for contained actions; action-level permissions and policy still apply.
5. MVP capabilities SHOULD include at least: `services`, `availability`, `booking`.
6. Capability catalogs are **descriptive**. Implementations MUST NOT treat capability enablement or discovery metadata (`required_permissions`, `default_policy_hint`, `risk_level`) as an authorization decision for a particular agent (see Stage 7 Capability Registry / ADR-019).

**Implementation note (Stage 7):** `agentready_registry` stores tenant-owned capability/action definitions. `booking` is the first demonstration workflow capability name from the MVP conformance profile — not a salon-specific registry product.
