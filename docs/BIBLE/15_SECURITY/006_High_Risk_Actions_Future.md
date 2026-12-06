# High-Risk Actions — Future Architecture (Not MVP)

**Status:** Document only. Do **not** implement in MVP.

## Examples

- Payments / financial transactions
- Account deletion
- Password changes
- Sensitive personal data changes
- Access to highly sensitive data
- Medical decisions/actions
- Legal commitments
- Other irreversible operations

## Architecture requirements (future)

- Explicit business enablement (off by default)
- Stronger authentication / step-up
- Mandatory human approval (or multi-party approval)
- Heightened audit retention
- Possible regulatory controls (PCI, HIPAA, etc.) — **no compliance claims now**

## MVP

All of the above: **DENY**.
