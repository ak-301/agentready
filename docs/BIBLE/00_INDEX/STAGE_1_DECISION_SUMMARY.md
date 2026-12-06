# Stage 1 Decision Summary

**Date:** 2026-08-08  
**Status:** Stage 1 validation closed  
**Normative ADRs:** 007–012  
**Do not start Stage 2 until founder reviews this summary.**

---

## 1. Validated problem

Businesses lack a standardized, **controlled**, installable way to expose machine-actionable capabilities to software agents **without modifying or degrading** their human websites — and without granting unrestricted agent autonomy. Default agent access today is GUI/browser automation (flexible, brittle, weakly governed) or one-off tool servers (structured, narrow, often not an installable control layer).

### Control-layer refinement (ADR-012)

AgentReady is not “AI takes over the website.” It is a **control layer**: businesses decide what agents may discover, read, request, and execute; human approval is first-class; agents are untrusted requesters.

## 2. Strongest evidence

- GUI/computer-use agents are real, documented product directions (public platform docs).
- Structured booking-via-tools is an emerging pattern (public MCP booking demos), validating *action shape* not our distribution.
- WordPress remains the largest CMS beachhead in secondary market-share summaries; open plugin distribution exists.
- Appointment booking is a transactional workflow that can avoid payments/PCI in v1 while supporting approvals.

## 3. Biggest uncertainty

**Whether real businesses (or agencies) will install and enable write actions** for an agent layer — **UNKNOWN** (no interviews). Also UNKNOWN: which WP booking plugin hooks are adequate; trademark clearance for the name.

## 4. Recommended MVP wedge

**Appointment booking workflow** + **controlled demo site first** for measurable proof, then **WordPress + one booking plugin** as first commercial integration.  
**Not** salon-exclusive. **Not** Calendly/Square-as-core.  
See ADR-007 + `010_Wedge_Decision_Matrix.md`.

## 5. Recommended initial customer

**Learning customers:** service businesses with scheduling (salon/barber/clinic/consultant as examples) **and** WP agencies — interview targets.  
**First distribution customer hypothesis (post-plugin):** agencies managing multiple WP service sites (ADR-010). Unvalidated.

## 6. Recommended distribution strategy

Hybrid: learn from SMB + agency interviews → distribute via **agency-first hypothesis** after plugin exists. No fabricated CAC/pricing.

## 7. Recommended research strategy

Maintain questions/methodology now; **write empirical paper after Stage 13–15** (ADR-008). Optional non-empirical AAS design notes with Stage 3.

## 8. Recommended external positioning

**Product-led** AgentReady business-outcome narrative; AAS developed in parallel, not marketed as a standard yet (ADR-011).

## 9. Name decision

Keep **AgentReady** as working name; final brand pending trademark/domain checks (ADR-009).

## 10. Conditions that would cause us to change the MVP

- Demo proof works but WP integration is infeasible → consider Square/Calendly adapters or Wix.
- Stage 26 shows target customers concentrated on non-WP platforms.
- Platforms ship governed merchant agent standards that obsolete our WP plugin.
- Interviews show zero willingness for agent write actions even with approvals.
- Trademark/domain forces rename (name only) or positioning tests fail.

---

## Decision index

| # | Topic | Decision | ADR |
|---|-------|----------|-----|
| 1 | Demo vs WordPress vs API-native | Demo-first proof; WP commercial next; not API-core | 007 |
| 2 | Research paper timing | After Stage 13–15 empirics | 008 |
| 3 | Name | Keep AgentReady (working) | 009 |
| 4 | GTM | Hybrid learn → agency-first distribution hypothesis | 010 |
| 5 | External lead | Product-led; AAS parallel | 011 |
| — | Autonomy / control | Opt-in autonomy; policy-controlled; approval first-class | 012 |

## Analysis documents

- `02_PROBLEM_AND_MARKET/009_Stage1_Decision_Framework.md`
- `02_PROBLEM_AND_MARKET/010_Wedge_Decision_Matrix.md`
- `29_RESEARCH/004_Paper_Timing_Decision.md`
- `31_PRODUCT_STRATEGY/004_Naming_Decision.md`
- `31_PRODUCT_STRATEGY/005_External_Positioning_Decision.md`
- `33_GO_TO_MARKET/001_GTM_Wedge_Decision.md`
