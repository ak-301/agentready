# Vision — AgentReady

## One-sentence vision

We are building a **control and accessibility layer** that lets businesses expose selected website capabilities to software agents — securely, with permissions and human approval — without rebuilding or degrading their existing websites.

## Stronger positioning (candidates — not final copy)

- Make businesses **safely** accessible to AI agents while keeping businesses and users in control.
- “AI agents can access your business — on your terms.”
- AgentReady does **not** give agents unrestricted control. It gives businesses a secure control layer.

## The picture

```text
                 EXISTING WEBSITE
                       │
             ┌─────────┴─────────┐
             │                   │
             ▼                   ▼
       HUMAN INTERFACE      AGENT INTERFACE
       HTML/CSS/JS          Structured/API
             │                   │
          Humans          Agents (untrusted requesters)
                               │
                    AgentReady Control Layer
                    (authn, authz, policy, approval, audit)
```

Product model:

```text
Existing Human Website
        +
AgentReady Control Layer
        ↓
Controlled Agent Accessibility
```

## What we are not

- Not a website builder
- Not a chatbot bolted onto a site
- Not “AI takes over the website”
- Not unrestricted agent automation
- Not a browser automation company as the core product
- Not a single-protocol company

## What we are

- An **additive** agent interface
- A **permission, policy, and approval** control layer
- A **capability discovery & governed action runtime**
- Eventually a **standard + integrations + analytics** business

## Business outcome framing

Businesses buy readiness **with control**: bookings/revenue opportunity without surrendering the site to autonomous agents.

See ADR-012 and Trust Model.
