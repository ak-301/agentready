# Data Flows

**Bound by:** [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

Control-plane flows are capability/action generic. Booking-named steps below are the **first demo workflow**, not the product identity.

## Pipeline order (side-effecting)

AuthN → AuthZ (grants) → Policy → Approval binding (when required) → Execution → Audit. These remain separate checks.

## 1. Discovery / read path

```text
Agent → Gateway (AuthN) → AuthZ → Policy ALLOW (typical)
      → Registry/Action (list/get/availability)
      → Adapter read
      → Envelope result + Audit (optional for pure reads; SHOULD audit denies)
```

No domain write.

## 2. Prepare path (demo: `prepare_booking`)

```text
Agent → Gateway (AuthN, validate)
     → AuthZ (grants) + Policy
     → prepare_booking (Level 3 REQUEST/PREPARE — first demo workflow)
     → Approval Service creates PENDING approval (digest, expiry)
     → Result includes approval_id
     → Audit approval.created
     → NO transactional commit
```

## 3. Approve path

```text
Approver → Approval UX/API (authenticate approver)
        → Approval APPROVED
        → Audit approval.approved
```

## 4. Execute path (demo: `book_appointment`)

```text
Agent → Gateway (AuthN, idempotency key, approval_id, params)
     → AuthZ + Policy + approval/digest re-check
     → Availability re-check (demo domain)
     → Action Engine → Adapter commit (demo booking)
     → Approval → EXECUTED
     → Audit execution.success
     → Confirmation result
```

LLM is never consulted for AuthZ or policy on these paths.

## 5. Deny / fail paths

Any authn/authz/policy/digest/expiry/tenant failure → structured error + audit; no commit.

## Data stores (logical)

| Store | Data |
|-------|------|
| Postgres (control plane) | organizations (tenants), agents, grants, policies, approvals, executions, audit_events, idempotency_records |
| Postgres (demo domain) | `demo_services`, `demo_bookings` (first workflow only — not core product schema) |
| Demo site static | human HTML assets (not agent authority; independent of control plane) |
