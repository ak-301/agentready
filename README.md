# AgentReady

Infrastructure that sits between the human web and the agentic web.

AgentReady lets businesses expose secure, structured, **permission-controlled** capabilities to software agents — without rebuilding or degrading their existing websites, and without granting unrestricted agent autonomy.

```
                EXISTING WEBSITE
               (Human Experience)
                     │
         ┌───────────┴───────────┐
         │                       │
         ▼                       ▼
Human Browser            Agent Layer
   HTML/CSS              Structured Interface
```

The human website remains unchanged. Agents receive a separate, governed interface.

---

## Why it exists

Businesses care about bookings, sales, and customer acquisition. As assistants begin shopping, booking, and researching on behalf of users, sites need a trustworthy way to participate — without a redesign.

**Positioning:** readiness for agent-mediated demand, without rebuilding the website.

---

## Design principles

- Additive agent layer — never replace the human site
- Zero visual change for human visitors
- SEO and page performance preserved
- Fine-grained permissions and human approval for risky actions
- Fallback: if AgentReady is unavailable, the website still works
- Protocol-agnostic core with adapters

---

## Repository layout

| Path | Purpose |
|------|---------|
| `docs/BIBLE/` | Founder & Engineering Bible (source of truth) |
| `docs/STAGES/` | Phased delivery specifications |
| `docs/TEMPLATES/` | ADR, changelog, stage completion templates |
| `ENGINEERING.md` | Engineering standards and definition of done |
| `apps/` | Dashboard, demo agent, demo-business website |
| `services/` | Gateway, registry, action engine, auth, policy, approval, analytics, audit |
| `packages/` | Shared schemas, SDK, client, common libs |
| `plugins/` | WordPress (MVP) and future platform plugins |
| `integrations/` | Business system adapters |
| `tests/` | Unit, integration, e2e, security, performance, evaluation |
| `research/` | Experiments, benchmarks, papers |
| `infrastructure/` | Docker, CI, staging, production |

---

## MVP focus

**Decided in ADR-007 after weighted Stage 1 comparison (not prior recommendation):**

- Workflow: Appointment booking (not salon-exclusive)
- First proof path: Controlled demo site
- Commercial path: WordPress + one booking plugin
- Outcome: Measurable improvement vs browser automation, zero human UX regression

See `docs/BIBLE/00_INDEX/STAGE_1_DECISION_SUMMARY.md`.

---

## Documentation

- Start: [`docs/BIBLE/00_INDEX/MASTER_INDEX.md`](./docs/BIBLE/00_INDEX/MASTER_INDEX.md)
- Current status: [`docs/BIBLE/00_INDEX/CURRENT_STATE.md`](./docs/BIBLE/00_INDEX/CURRENT_STATE.md)
- How we build: [`docs/DEVELOPMENT_WORKFLOW.md`](./docs/DEVELOPMENT_WORKFLOW.md)
- Standards: [`ENGINEERING.md`](./ENGINEERING.md)

Documentation grows with the product. Prefer accurate, decision-backed pages over volume.

---

## Development

1. Read [`ENGINEERING.md`](./ENGINEERING.md)
2. Check [`CURRENT_STATE.md`](./docs/BIBLE/00_INDEX/CURRENT_STATE.md)
3. Execute the next stage under [`docs/STAGES/`](./docs/STAGES/)
4. Complete definition of done (tests + docs + ADRs as needed)
5. Review before starting the next stage

See also [`CONTRIBUTING.md`](./CONTRIBUTING.md).

---

## Status

See [`docs/BIBLE/00_INDEX/CURRENT_STATE.md`](./docs/BIBLE/00_INDEX/CURRENT_STATE.md).

---

## License

TBD — see `docs/BIBLE/34_LEGAL_AND_RISK/`.
