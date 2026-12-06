# Single Project, Public/Private Access Model

**Status:** Active  
**Date:** 2026-08-09  
**Classification:** INTERNAL (summary may appear in PUBLIC docs)

## One project

**AgentReady is ONE project and ONE product.**

Public vs private are **access levels** to the same AgentReady — not two branded products, not a “portfolio project” vs a “real project.”

| Term | Meaning |
|------|---------|
| **AgentReady PRODUCT** | The AI-agent accessibility & control layer concept and system |
| **AgentReady APPLICATION** | Runtime surfaces humans/agents use (gateway, demo site, future dashboards) |
| **AgentReady PUBLIC SURFACE** | Unauthenticated product/info pages recruiters can open |
| **AgentReady PRIVATE SURFACE** | Authenticated founder/internal product area (future) |
| **AgentReady PUBLIC GITHUB REPRESENTATION** | `ak-301/agentready` — public-safe engineering view only |
| **AgentReady PRIVATE SOURCE OF TRUTH** | Complete local/development tree (full code, Bible, IP) |

All of the above refer to the **same** AgentReady.

## Identity

- **Name:** AgentReady  
- **Descriptor:** AI-Agent Accessibility & Control Layer for Existing Websites  
- **Classification:** Personal Engineering & Research Project with future startup/company potential  

Do not claim incorporation, funding, or production SaaS unless true.  
Do not present AgentReady as a salon booking product. Booking = first controlled demonstration workflow.

## Why GitHub looks like “two repos”

GitHub cannot make folders public/private inside one repo.

Therefore:

- **Public GitHub** = intentionally public-safe representation of AgentReady  
- **Private source of truth** = complete AgentReady (not pushed wholesale to public GitHub)  

That is a **distribution/access constraint**, not a product split.

## Public product surface (no auth)

Suggested navigation: Home · Problem · Solution · Architecture · AAS · Security · Demo · Engineering · About · (optional Sign In)

Recruiters must understand without an account: what it is, why it matters, how it works, what was built, stack, security principles, demo.

## Private product surface (future; authenticated)

Conceptual areas: Project Status · Founder Bible · Architecture · Research · Experiments · Roadmap · Internal Decisions · Security · Future Product  

Still branded **AgentReady**. Not a second product.

### Critical security rule

Private areas MUST NOT rely on hidden URLs, frontend-only hiding, JS-only checks, or UI visibility.

Every private API/resource MUST enforce **server-side** AuthN + AuthZ. Fail closed. Unauthenticated → deny. Wrong role → deny.

## Future RBAC (document now; do not hard-code into MVP unless a stage requires it)

| Role | Access |
|------|--------|
| `PUBLIC` | High-level AgentReady information |
| `AUTHENTICATED_USER` | Private project information explicitly granted |
| `PROJECT_ADMIN` | Founder/internal administrative capabilities |

Preserve multi-user/multi-tenant evolution without building full SaaS now.

## Staging

Public-safe materials for the public GitHub representation are curated under `public-portfolio/` inside the private source of truth. That folder is **content for the public surface/representation**, not a second product name.
