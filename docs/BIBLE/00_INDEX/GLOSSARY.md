# Glossary — AgentReady

Shared vocabulary. Update this file whenever a new term becomes load-bearing.

---

## Product Terms

| Term | Definition |
|------|------------|
| **AgentReady** | Working product name for the agent control and accessibility infrastructure layer |
| **Agent Layer** | Parallel machine interface added beside the human website |
| **Human Interface** | Existing HTML/CSS/JS website experience for people |
| **Agent Interface** | Structured, permissioned API/capability surface for AI agents |
| **Additive Principle** | AgentReady must add capability without degrading human UX, SEO, or performance |
| **Agent Accessibility Specification (AAS)** | Formal standard describing discovery, actions, auth, consent, errors, versioning |
| **Capability** | A declared business ability agents can discover (e.g., booking, search, tracking) |
| **Action** | An executable operation under a capability (e.g., `check_availability`) |
| **Resource** | A structured entity agents can read (e.g., Service, Slot, Booking) |
| **Business Adapter** | Connector that maps AgentReady actions to an existing business backend |
| **Agent Gateway** | Front door that authenticates, authorizes, validates, executes, audits |
| **Capability Registry** | Machine-readable catalog of what a business exposes |
| **Action Engine** | Runtime that validates and executes actions with timeout/idempotency/audit |
| **Policy Engine** | Component that returns ALLOW / DENY / REQUIRES_APPROVAL |
| **Human Approval** | Explicit user/business confirmation before risky actions execute |
| **Agent Readiness Score** | Explainable score of how ready a site is for reliable agent interaction |
| **Fallback Mode** | Behavior when AgentReady is unavailable: human site still works normally |

---

## Access Levels (normative)

| Level | Name | Side effects |
|------:|------|--------------|
| 1 | READ | None |
| 2 | DISCOVER / RECOMMEND | None |
| 3 | REQUEST / PREPARE | No commit until approved+execute |
| 4 | EXECUTE | Yes, after full pipeline |

Legacy risk-level sketches (0–3) are superseded conceptually by access levels + policy decisions (ADR-012).

---

## Actors

| Actor | Definition |
|-------|------------|
| **Human Visitor** | End customer using the normal website |
| **End User (Principal)** | Person on whose behalf an agent acts |
| **Business Owner** | Organization that installs/configures AgentReady |
| **Developer** | Integrates plugin/SDK/adapters |
| **AI Agent** | Software agent that discovers and acts via AgentReady (**untrusted requester**) |
| **Agent Operator** | Organization that runs an agent client (consumer assistants, enterprise agents, shopping agents, etc.) |

---

## Engineering Terms

| Term | Definition |
|------|------------|
| **Bible** | Founder & Engineering documentation system under `docs/BIBLE/` |
| **Stage** | Sequenced development unit with a written specification and completion checklist |
| **Access Level** | READ (1), DISCOVER/RECOMMEND (2), REQUEST/PREPARE (3), EXECUTE (4) |
| **Policy Decision** | ALLOW, DENY, or REQUIRES_APPROVAL from the policy engine |
| **Permission Center** | Business configuration surface for what agents may read/write/approve |
| **Trust Model** | Agents are untrusted requesters; platform is authorization authority |
| **Approval** | Scoped, expiring, platform-issued authorization for a prepared action |
| **Business Authorization** | What the business allows under policy |
| **User Consent** | What the user approved for a scoped request |
| **Agent Identity** | Which agent/operator is requesting |
| **ADR** | Architecture Decision Record in Volume 39 |
| **CURRENT_STATE** | Always-current snapshot of what works / doesn't / next stage |
| **Tenant** | Isolated business/organization boundary |
| **Idempotency Key** | Client-supplied key preventing duplicate side effects |
| **Correlation ID** | ID tying logs/traces across a request lifecycle |
| **Protocol Adapter** | Translation layer from MCP/other protocols into AgentReady core |

---

## Outcome Metrics (Evaluation)

| Metric | Meaning |
|--------|---------|
| **Task Success Rate** | Fraction of agent tasks completed correctly |
| **Latency** | Time to complete a task end-to-end |
| **Token Consumption** | Tokens spent by the agent to complete the task |
| **Interaction Count** | Number of tool/API/browser steps |
| **Failure Rate** | Fraction of failed attempts |
| **Human Approval Rate** | Fraction of actions needing/receiving approval |
| **Security Violation Count** | Policy/auth breaches attempted or blocked |

---

## Anti-Patterns (named so we can reject them)

| Anti-pattern | Why forbidden |
|--------------|---------------|
| **AI Website Replacement** | Rebuilding the human site as a machine UI |
| **Protocol Lock-in** | Making the company equal one protocol (e.g., only MCP) |
| **Universal Day-One** | Claiming support for every website before proving one workflow |
| **Benchmark Fiction** | Inventing latency/token numbers without experiments |
| **Silent Scope Creep** | Implementing next-stage features without approval |
