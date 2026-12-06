# The Core Problem

## How the web is designed today

```text
                 HUMAN
                   │
                   ▼
              Web Browser
                   │
                   ▼
          HTML / CSS / JS / UI
                   │
                   ▼
             Business
```

## How AI agents are forced to operate

```text
AI Agent → open browser → load page → parse HTML → understand UI
→ find button → click → wait → parse new page → repeat
```

## Consequences

| Failure mode | Why it hurts |
|--------------|--------------|
| High token usage | Agents burn context on HTML/DOM noise |
| High latency | Multi-step UI navigation |
| Fragility | UI changes break flows |
| Auth pain | CAPTCHA, OTP, cookies, popups |
| Permission chaos | No business-controlled agent permissions |
| Poor auditability | Hard to know what an agent did |
| Maintenance burden | Selectors and scripts constantly break |

## Deeper framing

Most startup ideas fail on small details. For agent commerce/services, deal-breakers include:

- changing the human website
- slow installation
- no permissions
- no approvals
- SEO/performance regressions
- outages cascading to the business site
- lack of agent identity
- opaque errors

## Our problem statement

**Businesses lack a standardized, secure, installable way to expose machine-actionable capabilities to AI agents without modifying or degrading their human websites.**
