# Sequence Diagrams

**Bound by:** [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

Sequences below use the **first demo workflow** (appointment booking). The same AuthN → AuthZ → Policy → Approval → Execution → Audit shape applies to future capabilities.

## A. Happy path — demo book with approval

```mermaid
sequenceDiagram
  participant U as End User
  participant A as Agent Client
  participant G as Gateway
  participant Z as AuthZ
  participant P as Policy
  participant AP as Approval
  participant E as Action Engine
  participant B as Demo Adapter

  A->>G: AuthN + list_services
  G->>Z: grants check
  G->>P: evaluate
  G-->>A: services
  A->>G: check_availability
  G-->>A: slots
  A->>G: prepare_booking(params)
  G->>Z: grants check
  G->>P: evaluate
  P-->>G: REQUIRES_APPROVAL path
  G->>AP: create PENDING approval
  AP-->>G: approval_id
  G-->>A: approval_id (no commit)
  A->>U: present scoped confirm
  U->>AP: APPROVE
  AP-->>U: APPROVED
  A->>G: book_appointment(approval_id, params, idem_key)
  G->>Z: grants check
  G->>P: re-evaluate
  G->>AP: validate approval+digest
  G->>E: execute
  E->>B: re-check availability + commit
  B-->>E: booking_id
  E->>AP: mark EXECUTED
  G-->>A: confirmation
```

## B. Anti-path — execute without approval

```mermaid
sequenceDiagram
  participant A as Agent Client
  participant G as Gateway
  participant P as Policy
  A->>G: book_appointment(no approval_id)
  G->>P: evaluate
  P-->>G: REQUIRES_APPROVAL / DENY
  G-->>A: structured error (no booking)
```

## C. Anti-path — parameter substitution

```mermaid
sequenceDiagram
  participant A as Agent
  participant G as Gateway
  participant AP as Approval
  A->>G: book_appointment(approval_id, ALTERED params)
  G->>AP: digest check
  AP-->>G: MISMATCH
  G-->>A: APPROVAL_DIGEST_MISMATCH
```

## D. Fail-safe (human site)

Human browser loads demo website HTML without calling AgentReady gateway. Control plane down MUST NOT take down the human website.
