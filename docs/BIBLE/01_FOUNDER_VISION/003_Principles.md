# Principles (Non-Negotiable)

These principles outrank feature requests, demos, and temporary convenience.

## P1 — Zero UI Changes ⭐

Installing AgentReady must never make a business owner ask:

> "Will my website look different?"

Answer must always be: **No.**

## P2 — Additive Layer

```text
Before: Human → Website
After:  Human → Website
        Agent → AgentReady Layer → Business backend
```

## P3 — One-Click Installation Mindset

Prefer:

Install → Activate → Done

If setup takes days, adoption collapses.

## P4 — Automatic Capability Detection

Prefer scanning/discovery over questionnaires:

- products / services
- inventory / availability
- checkout / booking
- search
- login
- orders / appointments
- FAQ / contact / blog

## P5 — Fine-Grained Permissions

Read ≠ discover ≠ request ≠ execute.  
Example airline: search/prices/availability may be allowed; refunds/passport/delete denied.

## P5b — Agent Autonomy Is Opt-In (ADR-012)

AgentReady does **not** grant unrestricted agent control.  
Businesses decide what agents may discover, read, request, and execute.  
AI autonomy is optional. Human approval is first-class.

## P5c — Platform Authority Over Agents

Agents are untrusted requesters.  
Never trust an agent’s claim of permission or consent.  
Policy engine (ALLOW / DENY / REQUIRES_APPROVAL) is separate from any LLM.

## P6 — Human Approval for Risk

Access levels 1–4 (READ → DISCOVER → REQUEST → EXECUTE).  
Transactional MVP actions default to REQUIRES_APPROVAL.

## P7 — Capability Discovery as a First-Class API

Agents must learn what a business supports without scraping HTML.

## P8 — Versioning Without Breakage

`bookAppointment()` → `bookAppointmentV2()` must be manageable; agents should not silently die after a site change.

## P9 — Authentication as Infrastructure

Do not leave agents to fight CAPTCHA/OTP/cookie banners as the product strategy. Provide a standardized auth layer over time.

## P10 — Logging & Analytics

Businesses need agent traffic, success rates, latency, failures — like web analytics for the agent era.

## P11 — Agent Identity

Know which agent operator or client is calling (consumer assistants, enterprise agents, shopping agents, custom company agents). Permissions may differ by identity.

## P12 — Safety Limits

Max order value, max quantity, max reservations — business guardrails.

## P13 — Structured Error Recovery

Prefer:

- product unavailable
- alternative available
- restock estimate
- retry later

Over opaque 500s.

## P14 — Auto-Generated Documentation

Capabilities and actions should generate docs for developers/agents.

## P15 — Agent Testing / Readiness

"Test Agent" flows that score readiness with explainable gaps.

## P16 — SEO Untouched

Human SEO must not break.

## P17 — Human Performance Untouched

Human page performance must remain nearly identical.

## P18 — Privacy Defaults

No credit card / SSN / medical / private messages unless explicitly allowed.

## P19 — Compliance Path

Design so GDPR/CCPA/HIPAA/PCI can be addressed for relevant verticals later — without claiming compliance prematurely.

## P20 — Fallback Mode

Our outage must not take down the business website.

## P21 — Multi-Agent / Multi-Model

Model-agnostic and vendor-agnostic.

## P22 — Spec Before Empire

An elegant Agent Accessibility Specification can be more valuable than early code sprawl.

## P23 — Completeness Rule

Code compiling ≠ feature complete. Tests + security + Bible updates required.
