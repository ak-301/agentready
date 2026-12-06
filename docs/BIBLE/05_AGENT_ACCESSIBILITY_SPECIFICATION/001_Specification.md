# Agent Accessibility Specification (AAS) — v0.1

**Status:** Normative seed (Stage 3)  
**Date:** 2026-08-08  
**Bound by:** ADR-001, ADR-007, ADR-012, Volume 03 PRD  
**RFC 2119:** The key words MUST, MUST NOT, SHOULD, SHOULD NOT, MAY are to be interpreted as described in RFC 2119.

---

## 1. Purpose

AAS defines how a business exposes a **controlled**, machine-actionable interface to software agents:

- without changing the human website interface, and
- without granting unrestricted agent autonomy.

Agents **request**. The platform **decides** (`ALLOW` | `DENY` | `REQUIRES_APPROVAL`).

## 2. Scope

### In scope (v0.1)

- Identities, discovery, capabilities, resources, actions, schemas
- Authentication, authorization, policy, consent/approval
- Execution gating, idempotency, rate limits, errors, versioning, audit
- MVP appointment-booking conformance profile

### Out of scope (v0.1)

- Payments and high-risk irreversible workflows (MUST be denied or absent in MVP profile)
- Wire binding to a single transport (REST/MCP/etc. are adapters)
- Human website HTML semantics

## 3. Document map

| Doc | Topic |
|-----|-------|
| [001_Specification.md](./001_Specification.md) | This overview |
| [002_Discovery.md](./002_Discovery.md) | Discovery |
| [003_Capabilities.md](./003_Capabilities.md) | Capabilities |
| [004_Actions.md](./004_Actions.md) | Actions |
| [005_Resources.md](./005_Resources.md) | Resources |
| [006_Schemas.md](./006_Schemas.md) | Schemas & envelopes |
| [007_Errors.md](./007_Errors.md) | Errors |
| [008_Versioning.md](./008_Versioning.md) | Versioning |
| [009_Trust_Permission_Concepts.md](./009_Trust_Permission_Concepts.md) | Concept graph |
| [010_Authentication.md](./010_Authentication.md) | Authentication |
| [011_Authorization_Policy.md](./011_Authorization_Policy.md) | AuthZ & policy |
| [012_Consent_Approval.md](./012_Consent_Approval.md) | Consent & approval |
| [013_Idempotency.md](./013_Idempotency.md) | Idempotency |
| [014_Rate_Limits.md](./014_Rate_Limits.md) | Rate limits |
| [015_Auditability.md](./015_Auditability.md) | Audit |
| [016_Conformance_MVP.md](./016_Conformance_MVP.md) | MVP conformance profile |
| [017_Business_Identity.md](./017_Business_Identity.md) | Business identity |

## 4. Core normative principles

1. The human interface MUST remain independently usable if the agent interface is unavailable.
2. Implementations MUST treat agents as untrusted requesters.
3. Implementations MUST NOT trust client-supplied claims of permission, policy outcome, or user approval.
4. Policy evaluation MUST be performed by the platform, not by an LLM.
5. Transactional EXECUTE actions in the MVP profile MUST default to `REQUIRES_APPROVAL` unless a future revision explicitly changes that (MVP: MUST require approval for `book_appointment`).
6. Side-effecting EXECUTE MUST pass authentication, authorization, policy, validation, approval binding when required, idempotency checks, and MUST emit audit events.

## 5. Access levels

| Level | Name | Side effects |
|------:|------|--------------|
| 1 | READ | MUST NOT commit business state |
| 2 | DISCOVER / RECOMMEND | MUST NOT commit business state |
| 3 | REQUEST / PREPARE | MUST NOT finalize the business transaction |
| 4 | EXECUTE | MAY commit only after full pipeline |

## 6. Policy decisions

A policy decision MUST be exactly one of:

- `ALLOW`
- `DENY`
- `REQUIRES_APPROVAL`

## 7. Relationship to transports

AAS is protocol-agnostic. Adapters MUST preserve normative security semantics (especially policy and approval binding) when mapping to REST, MCP, or other protocols.
