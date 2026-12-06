# Competitive Landscape (Stage 1)

## Categories (not a single competitor list)

```text
                    Agent demand for booking/tasks
                                 │
        ┌────────────────────────┼────────────────────────┐
        ▼                        ▼                        ▼
 GUI / browser agents     Structured tool servers    Site metadata only
 (pixels → clicks)        (typed actions)            (llms.txt / schema)
        │                        │                        │
   Flexible, brittle        Reliable if integrated   Discoverable, weak exec
```

## Where AgentReady sits

Business-facing **installable trust + capability + action layer** that:

- preserves human websites
- exposes governed machine actions
- stays protocol-agnostic at the core

Not primarily:

- a browser automation company
- a chat widget
- a single-protocol merchant demo
- a search-only metadata file

## Competitive forces

1. **Do nothing** — still the default for most SMBs
2. **Platform-native agent features** — Shopify/etc. may add agent channels later
3. **Agency custom APIs** — high cost, low standardization
4. **Browser agent vendors / open harnesses** — solve access without business governance
5. **Protocol-specific MCP servers** — solve one integration path, often one vertical
6. **Metadata standards** — Schema.org Actions, llms.txt — partial discovery

## Stage 1 conclusion (updated)

GUI agents and one-off tool servers leave a gap for an installable **website-owned** trust layer.  

Weighted comparison (`010_Wedge_Decision_Matrix.md`) selected **demo-first proof** and **WordPress as commercial target**, rejecting API-native schedulers as the *core* MVP because they under-demonstrate the human-website additive thesis.

Willingness-to-install remains **UNKNOWN** until Stage 26.
