# WordPress Path

**Status:** Commercial target — **not implemented in Stage 12**

Per ADR-007: demo-first proof, then WordPress + one booking plugin.

## Compatibility shape (for later)

A WordPress plugin SHOULD:

1. Leave human WP theme/UX unchanged by default
2. Implement or call a `BusinessAdapter` against WP/plugin SoR
3. Register the business with AgentReady control plane (credentials, grants, capabilities)
4. Fail soft: if AgentReady is down, WP pages still render

Stage 12 deliberately omitted the plugin to keep the first validation honest and small.
