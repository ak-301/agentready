# 2026-08-09 — Stage 14 Security Hardening

- **Stage:** 14
- **Date:** 2026-08-09
- **Reason:** Systematic attack suite + formal threat model

## Changes

- Added `tests/security/stage14` attack suite
- Formalized V15 threat model / controls / abuse cases
- V16 data classes + non-claim compliance notes
- ADR-026 layered approval replay
- Version 0.14.0

## Architecture impact

Documented layered replay; no pipeline reorder

## Security impact

Expanded negative-path coverage; residual risks recorded honestly

## Migration required

None
