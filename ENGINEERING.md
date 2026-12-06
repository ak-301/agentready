# Engineering Standards — AgentReady

Read this before contributing code or documentation.

---

## Project identity

AgentReady is a **control and accessibility layer**: businesses expose selected, permissioned capabilities to software agents — without changing the human-facing website and without granting unrestricted agent control.

It is developed as:

1. **Product** — installable control infrastructure for businesses
2. **Engineering system** — reliable, secure, testable platform
3. **Specification effort** — Agent Accessibility Specification (AAS)

When priorities conflict: **safety & trust > human UX preservation > product clarity > specification elegance > shipping speed**.

---

## Non-negotiable product principles

1. **Zero UI changes for humans.** Installing AgentReady must never alter how the website looks to visitors.
2. **Additive, not destructive.** Parallel agent interface; do not replace the website.
3. **SEO untouched.** Crawlability and rankings of the human site must not degrade.
4. **Performance nearly identical.** Human page load must not meaningfully slow.
5. **Fallback mode.** If AgentReady is down, the human website continues normally.
6. **One-click installation mindset.** Prefer install → activate → done.
7. **Automatic capability detection** where practical.
8. **Fine-grained permissions.** READ ≠ DISCOVER ≠ REQUEST ≠ EXECUTE.
9. **Agent autonomy is opt-in and policy-controlled (ADR-012).** Businesses decide what agents may do; human approval is first-class.
10. **Agents are untrusted requesters.** Never trust agent claims of permission or consent; policy engine ≠ LLM.
11. **Protocol-agnostic core.** External protocols are adapters, not the product core.
12. **Vendor-agnostic agent support.** Do not hard-lock to one model provider.
13. **Privacy by default.** Sensitive data stays out unless explicitly allowed.
14. **Measurable value.** Prefer experiments and benchmarks over marketing claims.
15. **High-risk actions out of MVP.** Payments, account deletion, sensitive PII changes, medical/legal irreversible ops — deny/restrict; document as future requirements only.

---

## Definition of done

A feature is complete only when implementation, tests, security considerations, documentation, architecture records, and Engineering Bible updates are complete. Compiling is not enough.

---

## Development workflow

### Session start

1. Read this file
2. Read `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. Read `docs/BIBLE/00_INDEX/MASTER_INDEX.md`
4. Identify the next approved stage in `docs/STAGES/`
5. Confirm you are not skipping stages or inventing scope

### Scope discipline

- Implement only the current stage objectives
- Do not build payments, healthcare, banking, Kubernetes-for-prestige, dozens of integrations, mobile apps, or universal browser automation in early stages
- Prefer the smallest vertical slice that proves the principle
- If something is unclear, record an **Open Question** in the Bible instead of guessing silently

### Documentation discipline

At the end of every stage, update:

- Relevant Bible volumes under `docs/BIBLE/`
- `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
- `docs/BIBLE/39_DECISION_LOG/` (ADRs for non-trivial decisions)
- `docs/BIBLE/40_CHANGE_LOG/`
- Stage completion record using `docs/TEMPLATES/STAGE_COMPLETION.md`

### Code discipline

- Match existing style once code exists
- Prefer clear names over clever abstractions
- No drive-by refactors unrelated to the stage
- No secrets in the repository
- Classify significant artifacts as PUBLIC / PRIVATE / INTERNAL (`docs/BIBLE/00_GOVERNANCE/`)
- Do not auto-publish private implementation to a public GitHub remote
- No invented customer quotes or fabricated benchmark numbers
- Mark assumptions explicitly with `ASSUMPTION:` tags

---

## Stage completion checklist

```text
[ ] Code implemented (if this stage includes code)
[ ] Tests written (if this stage includes code)
[ ] Tests passed
[ ] Integration tests passed where applicable
[ ] Security reviewed for this stage's surface
[ ] Performance considered
[ ] API documentation updated (if applicable)
[ ] Architecture documentation updated (if applicable)
[ ] Data documentation updated (if applicable)
[ ] Bible volumes updated
[ ] Decision log updated (ADRs)
[ ] Change log updated
[ ] Known limitations recorded
[ ] TODOs recorded
[ ] Open questions recorded
[ ] CURRENT_STATE.md updated
[ ] Repository remains understandable
[ ] Stage completion report generated
```

Then stop. Do not start the next stage until review approves it.

---

## Engineering Bible rules

The Founder & Engineering Bible lives at `docs/BIBLE/`.

### Growth model

- Do not produce large speculative documentation dumps
- Grow volumes as architecture, experiments, decisions, and implementation earn content
- Prefer precise operational language
- Never overwrite old ADRs; supersede them
- Keep `CURRENT_STATE.md` honest and current
- Archive obsolete docs to `99_ARCHIVE/` with a pointer from the original location

See `docs/BIBLE/00_INDEX/MASTER_INDEX.md`.

---

## Architecture north star

```text
                     AGENT CLIENT (untrusted)
                         │
                         ▼
                ┌─────────────────┐
                │  Agent Gateway  │  FastAPI modular monolith (ADR-014)
                └────────┬────────┘
                         │
                Authentication
                         │
                Authorization
                         │
                Policy Engine
                         │
                         ▼
                Capability Registry
                         │
                         ▼
                  Action Engine (+ Approval)
                         │
                         ▼
                 Business Adapter
                         │
                         ▼
                  Demo / WP backend
```

REST first (ADR-016). Postgres system of record (ADR-015). Protocol adapters later.

---

## MVP boundary (until Stage 13+ succeeds)

**Decided program (ADR-007):**

1. Workflow = appointment booking (not salon-exclusive)
2. Engineering/research path = **controlled demo site first**
3. Commercial integration target = **WordPress + one booking plugin** (after/alongside proof, not as the blocker to first measurement)
4. Not v1 core = Calendly/Square-as-MVP, Wix-first, e-commerce checkout, universal websites

See `docs/BIBLE/00_INDEX/STAGE_1_DECISION_SUMMARY.md`.

**Allowed early**

- Demo site + gateway/actions/approvals
- Discover → availability → **approval** → book → confirmation
- One agent client for demo
- Structured API + audit + permissions/policy skeleton
- WordPress plugin work once core is stable

**Deferred / DENY in MVP**

- Payments and financial transactions
- Account deletion / password / sensitive profile changes
- Medical/legal irreversible workflows
- Unrestricted autonomous EXECUTE without policy
- Healthcare product claims; banking; Kubernetes-for-prestige
- Marketing AAS as an industry standard (ADR-011)
- Empirical research paper before measurements (ADR-008)

---

## Research and evidence

- Benchmarks must be measured, not invented
- Competitive claims must cite sources
- Customer validation must use real interviews
- Spec changes need ADR + version note
- If evidence is missing, say so

---

## Security defaults

Assume hostile clients and compromised tokens until proven otherwise.

Always consider:

- Authentication and authorization
- Tenant isolation
- Input and output validation
- Rate limits
- Idempotency for write actions
- Replay protection
- Approval for transactional/high-risk actions
- Audit trail completeness
- Least privilege
- Secrets management
- Tool-abuse risks where agents invoke actions

---

## File naming

- Bible docs: numbered markdown, e.g. `001_Vision.md`
- ADRs: `ADR-001-title.md` in `39_DECISION_LOG/`
- Change log entries: `YYYY-MM-DD-stage-XX-short-slug.md` in `40_CHANGE_LOG/`
- Stage specs: `STAGE_XX_TITLE.md` in `docs/STAGES/`
- Completion records: under `docs/STAGES/completions/`

---

## First action when opening the repo

1. Read `ENGINEERING.md` (this file)
2. Read `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. Confirm next stage and blockers before writing code
