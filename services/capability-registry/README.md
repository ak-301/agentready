# Capability Registry (Stage 7)

Describes what capabilities and actions exist for a tenant. Does **not** authorize agents.

## Package

`agentready_registry` under `services/capability-registry/src/`.

## Principles

- Capability/action generic (not a salon registry)
- Booking is an optional AAS demo-workflow capability name only
- No AuthZ / Policy / Approval / Execution logic in this package
- Tenant isolation on all reads/writes

## Usage

```python
from uuid import uuid4
from agentready_registry.service import InMemoryCapabilityRegistry

reg = InMemoryCapabilityRegistry()
org = uuid4()
reg.provision_mvp_profile(org)
doc = reg.build_discovery_document(org)
```
