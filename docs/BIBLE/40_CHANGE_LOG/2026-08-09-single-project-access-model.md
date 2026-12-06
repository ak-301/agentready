# 2026-08-09 — Single-project public/private access model

- **Stage:** N/A (governance — not a product stage)
- **Date:** 2026-08-09
- **Reason:** Clarify AgentReady is one product; public/private are access levels; GitHub public = representation only

## Changes

- `PRODUCT_ACCESS_MODEL.md`, public/private application surface docs
- `VISIBILITY_MANIFEST.md` classification table
- Updated visibility policy + GitHub/SoT distribution wording (not two products)
- **No public push**; Stage 13 not started

## Architecture impact

Documented future RBAC (`PUBLIC` / `AUTHENTICATED_USER` / `PROJECT_ADMIN`) and server-side AuthZ rule for private app surface — not implemented in MVP

## Security impact

Private surface must not rely on hidden URLs or client-only checks (documented)

## Migration required

None
