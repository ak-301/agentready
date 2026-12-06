# License Recommendation (Human Decision Required)

**Status:** Recommendation only — **not** a legal opinion  
**Date:** 2026-08-09  
**Classification:** INTERNAL

## Current state

Root `LICENSE` file states: license TBD; **all rights reserved** until chosen.

No open-source license has been selected for the private source of truth.

## Recommendation (for human review)

| Repo | Suggested approach | Why |
|------|-------------------|-----|
| **Private SoT** | Keep **All Rights Reserved** / proprietary until commercialization decision | Protects full implementation + future commercial option |
| **Public portfolio** (`agentready`) | Prefer **All Rights Reserved** or “source-available documentation / no code license grant” for docs-only publish | Avoids accidentally granting broad OSS rights to proprietary ideas **if** code is later added carelessly |

### Options analyzed (not chosen)

1. **No license / all rights reserved** — safest default for portfolio docs; others may read but not assume reuse rights.  
2. **Open-source (MIT/Apache)** — only if you intentionally want others to reuse published materials; do **not** apply to private implementation without a deliberate dual-license strategy.  
3. **Source-available (custom)** — possible later; needs careful wording (not decided here).

## Flags for human review

- [ ] Confirm private SoT remains proprietary  
- [ ] Confirm public portfolio license text before first public push  
- [ ] Do not add SPDX MIT/Apache badges until a license is actually adopted  

**Do not treat this document as legal advice.**
