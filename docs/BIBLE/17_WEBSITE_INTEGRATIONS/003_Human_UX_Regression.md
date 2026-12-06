# Human UX Regression (Stage 16)

**Status:** Active  

Automated demo checks (`demo_ux`) compare:

1. Human site alone  
2. Human site while AgentReady dual-interface pair exists  

Checks: brand/title, viewport/mobile, skip link/main a11y, SEO title signal, JS asset load, no gateway URLs in HTML, human book without gateway, `control_plane_required: false`.

**Not** a Lighthouse product claim or production theme parity certificate.

See `apps/ux-regression/` and `tests/e2e/ux_regression/`.
