# Problem — Deepened Research Notes

**Stage:** 1  
**Last updated:** 2026-08-08  
**Related:** [001_Problem.md](./001_Problem.md)

---

## Restated problem

Businesses lack a standardized, secure, installable way to expose machine-actionable capabilities to software agents without modifying or degrading their human websites.

---

## Failure modes of the current default (browser / GUI agents)

Major platforms are shipping agents that operate websites through screenshots and UI actions (click, type, scroll). Public materials describe this as flexible because it does not require site-specific APIs — and simultaneously acknowledge reliability limits in early previews.

Evidence / references:

- OpenAI Computer-Using Agent / Operator materials: GUI interaction without specialized APIs; research-preview limitations acknowledged.  
  https://openai.com/index/computer-using-agent/  
  https://openai.com/index/introducing-operator/
- OpenAI Computer use API guide: screenshot → action loop; recommends human-in-the-loop for high-impact actions; treat page content as untrusted.  
  https://developers.openai.com/api/docs/guides/tools-computer-use

Observed consequences for businesses (analytical, not measured by us yet):

| Issue | Mechanism |
|-------|-----------|
| High cost / latency | Many visual steps per task |
| Fragility | UI redesigns break flows |
| Weak business control | Site cannot declare allowed actions |
| Weak audit | Hard to distinguish agent vs human behavior cleanly |
| Auth friction | CAPTCHA, OTP, cookie banners, popups |
| Safety ambiguity | Agents may attempt writes without business policy |

**Open measurement gap:** AgentReady has not yet run controlled experiments. Stage 15 owns benchmarks.

---

## Parallel emerging approach: tool / protocol servers for booking

Instead of driving HTML, some builders expose booking as typed tools (search → availability → create booking) over agent protocols.

Evidence / references:

- Restaurant booking MCP server write-up (search / availability / create booking; no page driving).  
  https://dev.to/blondedevrules/we-built-an-mcp-server-so-any-assistant-can-book-a-table-2le3
- Open-source and demo MCP booking / commerce projects show the same shape: discover → act via tools, often with human confirmation for payment/booking.  
  Examples: public GitHub projects implementing MCP around booking/commerce flows (landscape is fragmented; see Volume 30).

Implication for AgentReady:

- The **pattern** (structured actions + approval) is validated by early builders.
- The **gap** remains: most existing websites do not expose such an interface; each business reinvents it; trust/permissions/analytics for the business are immature.

---

## Partial substitutes that do not solve the full problem

| Approach | What it helps | What it misses for AgentReady’s thesis |
|----------|---------------|----------------------------------------|
| Schema.org `ReserveAction` / Actions | Declares that reservation is possible; URL templates | Not a governed runtime with authz, approvals, audit, idempotency |
| `llms.txt` / site summaries | Discovery / orientation for models | Not executable booking with permissions |
| Custom REST APIs | Reliable for one business | No shared install path, policy layer, or cross-agent standard |
| Browser automation products | Works on arbitrary sites | Fragile; hard for businesses to govern |
| Chat widgets on the site | Human-facing conversion | Does not standardize third-party agent access |

Schema.org Actions background: https://schema.org/docs/actions.html and https://schema.org/ReserveAction

---

## Why appointment booking is a sharp problem instance

Booking is:

1. Economically meaningful for SMBs
2. Short, understandable workflow
3. Naturally risk-tiered (read availability vs write booking)
4. Already present on many WordPress sites via plugins (LatePoint, Bookly, Easy Appointments, etc.)

WordPress plugin ecosystem signals (vendor claims; treat as directional):

- LatePoint: marketed for appointment businesses on WordPress (large install claim on plugin page).  
  https://wordpress.org/plugins/latepoint/
- Easy Appointments: free core + pro extensions; salon/clinic positioning.  
  https://wordpress.org/plugins/easy-appointments/

**ASSUMPTION:** WordPress + booking plugins is a reachable wedge for installable distribution.  

**Update (Stage 1 decision):** This assumption was evaluated against alternatives and accepted as the v1 wedge in ADR-006. Remaining validation (real installs, plugin feasibility) is Stage 12/26 — not desk-research complete.

---

## Problem statement (working, Stage 1)

> When software agents attempt real-world tasks on human websites, businesses face an ungoverned channel: agents either fail brittlely or succeed without business-defined permissions, approvals, audit, or a stable machine interface — and the default fix of redesigning the human site is unacceptable.
