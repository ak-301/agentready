# System Architecture (Public Summary)

```text
                 ┌─────────────────────────────┐
                 │   Human Website (independent)│
                 │   Normal human UX            │
                 └──────────────┬──────────────┘
                                │ (direct to business system; not via gateway)
                                ▼
┌──────────┐   REST/AAS    ┌──────────────────────────────────────────┐
│ AI Agent │ ─────────────►│ AgentReady Control Plane (modular monolith)│
└──────────┘               │  Gateway → AuthN → AuthZ → Policy        │
                           │  → Approval → Action Engine → Adapter    │
                           │  → Audit                                 │
                           └───────────────────┬──────────────────────┘
                                               ▼
                                    Business System / Adapter
```

## Principles

- Additive agent layer (human site not replaced)
- Separate AuthN / AuthZ / Policy / Approval / Execution / Audit
- LLM is not an authorization oracle
- Fail closed when unsure
