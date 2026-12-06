# Discovery (AAS v0.1)

## Purpose

Discovery lets an agent learn what a business exposes **without scraping HTML**.

## Requirements

1. Implementations MUST provide a discovery document or endpoint that enumerates enabled capabilities and discoverable actions for the authenticated agent’s grants (or a documented public subset).
2. Discovery MUST NOT require modifying human-visible website UI.
3. Discovery MUST omit or mark `enabled: false` for capabilities the business has disabled.
4. Discovery MUST include, per discoverable action:
   - `name`
   - `description` (human-readable)
   - input schema reference
   - output schema reference
   - `access_level` (1–4)
   - `risk_level` (opaque string or int; informative to agents)
   - default policy hint SHOULD be included (`allow` | `deny` | `requires_approval`) but MUST NOT replace server-side evaluation
5. Agents MUST NOT treat discovery hints as authorization.
6. Automatic capability detection (product feature) MAY suggest capabilities; business enablement MUST still control what is exposed.
7. Discovery documents SHOULD include explicit notices that policy hints and required-permission lists are not grants.

## MVP discovery content

MUST include actions needed for the MVP conformance profile (`016_Conformance_MVP.md`).

**Implementation note (Stage 7):** REST discovery is served via gateway actions `get_discovery` / `list_capabilities` backed by the Capability Registry. AuthZ/Policy remain separate pipeline stages.
