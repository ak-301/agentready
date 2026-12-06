# Versioning (AAS v0.1)

## Version dimensions

1. **`aas_version`** — specification language version (`0.1`)
2. **`interface_version`** — business-exposed surface (semver recommended)
3. Optional per-action version

## Requirements

1. Discovery MUST advertise `aas_version` and `interface_version`.
2. Breaking removals of actions MUST NOT occur without a deprecation period advertised in discovery, except for emergency security disables (which MUST audit).
3. Additive actions/fields SHOULD be preferred.
4. Clients SHOULD pin or negotiate versions; servers MUST reject unsupported major versions with a clear error.
5. Approval objects MUST be bound to the action identity (name + version if versioned) used at prepare time.
