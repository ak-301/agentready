# GitHub vs Source-of-Truth Distribution

**Status:** Active  
**Classification:** INTERNAL  
**Date:** 2026-08-09

## Important

This document describes **where files live for GitHub’s visibility limits**.  
It does **not** create a second AgentReady product.

See [PRODUCT_ACCESS_MODEL.md](./PRODUCT_ACCESS_MODEL.md).

## Constraint

GitHub cannot publish only some folders of one repository as public while keeping others private.

Therefore AgentReady uses:

```text
ONE PROJECT: AgentReady
├── PRIVATE SOURCE OF TRUTH  (complete local/dev tree)
│   ├── Full code
│   ├── Full Bible
│   ├── Security implementation
│   ├── Future IP
│   ├── Internal strategy
│   └── public-portfolio/   ← curated PUBLIC materials (staging)
│
└── PUBLIC GITHUB REPRESENTATION  (ak-301/agentready — when approved)
    ├── README
    ├── Architecture / AAS / Security / Demo docs
    ├── Screenshots (reviewed)
    ├── Selected safe examples (allowlist; default none)
    └── Resume-ready documentation
```

## Rules

1. Public GitHub contains **only** intentionally approved PUBLIC material.  
2. Complete implementation stays in the private source of truth until intentionally released.  
3. Never push the complete SoT tree to a public remote.  
4. Never force-push; never auto-change visibility.  
5. Public GitHub is still **AgentReady**, not a differently branded project.

## Staging path

`public-portfolio/` inside the SoT = files prepared for the public GitHub representation and public product messaging.

**Publication:** not automatic — requires checklist + explicit human approval.
