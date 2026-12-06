# Four Fundamental Agent Access Levels

**Status:** Normative product model (ADR-012)  
**Note:** Related to, but cleaner than, older “risk levels 0–3” sketches. Map both during Stage 3 AAS formalization.

---

## Overview

| Level | Name | Agent may… | Side effects |
|------:|------|------------|--------------|
| 1 | **READ** | Retrieve approved information | None |
| 2 | **DISCOVER / RECOMMEND** | Search, filter, compare, calculate, find availability, prepare recommendations | None (or ephemeral compute only) |
| 3 | **REQUEST / PREPARE** | Create a structured action intent / approval request | No business commit until approved+execute |
| 4 | **EXECUTE** | Perform explicitly authorized actions | Yes — only after authn/authz/policy/validation/(approval)/idempotency |

AI autonomy at Level 4 is **optional** and business-configured. Default for transactional MVP actions: Level 3 then approval, then Level 4.

---

## Level 1 — READ

Examples: business info, services, prices, hours, availability snapshots, public policies, FAQs (when exposed).

Denied by default if not listed in capability registry.

---

## Level 2 — DISCOVER / RECOMMEND

Examples: search services, filter slots, compare options, compute “after 5 PM” matches.

Still no booking commit.

---

## Level 3 — REQUEST / PREPARE

Examples: prepare appointment, prepare cancellation, prepare order (future).

Returns structured **approval request** when policy says REQUIRES_APPROVAL.

---

## Level 4 — EXECUTE

Examples (MVP): `book_appointment` only when permitted.

Must pass pipeline:

1. Authentication  
2. Authorization  
3. Policy evaluation  
4. Input validation  
5. Business rules  
6. Risk checks  
7. Approval requirement (if any) — scoped approval presented & valid  
8. Idempotency checks  
9. Audit logging  

Re-check authorization and (where appropriate) availability **after** approval, before commit.

---

## MVP mapping

| Capability | Max level in MVP |
|------------|------------------|
| Service info / availability | 1–2 |
| Prepare booking | 3 |
| Book appointment | 4 with **REQUIRES_APPROVAL** default |
| Cancel appointment | Document; optional later; likely approval |
| Payments / account / sensitive | **DENY** |

---

## Relation to policy decisions

| Policy result | Typical level interaction |
|---------------|---------------------------|
| ALLOW | May EXECUTE if action is Level 4 and grants exist |
| DENY | Stop; structured error |
| REQUIRES_APPROVAL | Stay at Level 3 until approval, then re-enter Level 4 pipeline |
