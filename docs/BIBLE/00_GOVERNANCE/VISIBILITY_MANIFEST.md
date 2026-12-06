# Visibility Manifest

**Status:** Active  
**Date:** 2026-08-09  
**Classification:** INTERNAL  
**Rule:** Every significant artifact has exactly one of PUBLIC | PRIVATE | INTERNAL.  
**Uncertain →** `REQUIRES HUMAN REVIEW` (do not publish).

Related: [ARTIFACT_VISIBILITY_POLICY.md](./ARTIFACT_VISIBILITY_POLICY.md) · [PRODUCT_ACCESS_MODEL.md](./PRODUCT_ACCESS_MODEL.md)

## Legend

| Classification | Public? |
|----------------|---------|
| PUBLIC | Yes (after checklist) |
| PRIVATE | No |
| INTERNAL | No (not for public distribution) |
| REQUIRES HUMAN REVIEW | No until decided |

---

## Bible volumes

| Artifact | Classification | Public? | Reason |
|----------|---------------|---------|--------|
| V00 Index / CURRENT_STATE | INTERNAL | No | Internal session/state tracker |
| V00 Governance (this folder) | INTERNAL | No | Process; summaries may be paraphrased PUBLIC |
| V01 Founder Vision | INTERNAL | No | Founder depth; high-level vision themes → PUBLIC via portfolio |
| V02 Problem & Market | INTERNAL | No | Contains research depth; high-level problem → PUBLIC |
| V03 Product Requirements | INTERNAL | No | Detailed PRD; MVP themes → PUBLIC |
| V04 Personas | INTERNAL | No | Internal product detail |
| V05 AAS (full normative set) | INTERNAL | No | Full spec text stays SoT; **concepts** → PUBLIC overview |
| V06 System Architecture | INTERNAL | No | Full arch docs; **overview diagrams** → PUBLIC |
| V07 Data Architecture | PRIVATE | No | Entity/schema detail can aid attackers / IP |
| V08 API & Protocols | REQUIRES HUMAN REVIEW | No | Public-safe API overview OK; full error/auth shapes need review |
| V09 Agent Gateway | PRIVATE | No | Implementation-adjacent |
| V10 Capability Registry | PRIVATE | No | Implementation-adjacent |
| V11 Action Engine | PRIVATE | No | Implementation-adjacent |
| V12 Authentication | PRIVATE | No | Security-sensitive |
| V13 Authorization & Policy | PRIVATE | No | Security-sensitive |
| V14 Consent & Approval | PRIVATE | No | Security-sensitive |
| V15 Security (incl. threat model) | INTERNAL / PRIVATE | No | Public **principles** only; full threat model INTERNAL |
| V16 Privacy & Compliance | INTERNAL | No | Scaffold / legal-adjacent |
| V17 Website Integrations | INTERNAL | No | Demo narrative themes → PUBLIC |
| V18 Plugin & SDK | INTERNAL | No | WP path deferred; not public implementation |
| V19 Business Adapters | PRIVATE | No | Adapter IP / seams |
| V20–V22 Dashboard / Analytics / Observability | INTERNAL | No | Not built / scaffold |
| V23 Testing & QA | INTERNAL | No | Strategy themes → PUBLIC testing overview |
| V24–V25 Evaluation / Performance | INTERNAL | No | Scaffold |
| V27 Database & Migrations | PRIVATE | No | Persistence design detail |
| V28 Demo Agent | INTERNAL | No | Stage 13 complete; implementation PRIVATE |
| V30 Competitive Analysis | INTERNAL | No | Competitive IP |
| V34 Legal & Risk | INTERNAL | No | Legal |
| V36 Pitch & Fundraising | INTERNAL | No | Commercial strategy |
| V37 Roadmap (detailed) | INTERNAL | No | High-level roadmap bullets → PUBLIC only |
| V39 Decision Log (full ADRs) | INTERNAL | No | **Summaries** → PUBLIC decisions doc |
| V40 Change Log (full) | INTERNAL | No | Internal engineering history |

---

## Implementation directories

| Artifact | Classification | Public? | Reason |
|----------|---------------|---------|--------|
| `services/gateway/` | PRIVATE | No | Control-plane implementation |
| `services/auth/` | PRIVATE | No | AuthN internals / crypto |
| `services/policy-engine/` | PRIVATE | No | AuthZ/Policy internals |
| `services/approval-service/` | PRIVATE | No | Approval internals |
| `services/action-engine/` | PRIVATE | No | Execution engine |
| `services/capability-registry/` | PRIVATE | No | Registry implementation |
| `integrations/demo-business/` | PRIVATE | No | Domain SoR / compose helpers |
| `apps/demo-business/` | REQUIRES HUMAN REVIEW | No | Human demo site; public **screenshots/narrative** OK; full source needs review before any code publish |
| `apps/demo-agent/` | PRIVATE | No | Stage 13 demo agent; do not publish source |
| `apps/demo-eval/` | PRIVATE | No | Stage 15 eval harness; do not publish |
| `research/experiments/` | PRIVATE/INTERNAL | No | Raw eval JSON gitignored |
| `packages/` | REQUIRES HUMAN REVIEW | No | Inspect before any public excerpt |
| `plugins/` | PRIVATE | No | Future WP / plugins |
| `tests/` | PRIVATE | No | Full suites; philosophy → PUBLIC |
| `pyproject.toml` / root tooling | REQUIRES HUMAN REVIEW | No | May appear in PUBLIC stack notes without full file dump |
| `.github/` | REQUIRES HUMAN REVIEW | No | Issue templates OK; no secrets found |
| `.env.example` | PUBLIC (carefully) | Yes* | Placeholders only; never real `.env` |
| `.env` (real) | PRIVATE secret | No | Gitignored; never publish |
| `LICENSE` (SoT) | PUBLIC | Yes | Currently all-rights-reserved / TBD |
| Root `README.md` (SoT) | REQUIRES HUMAN REVIEW | No | May differ from public GitHub README |
| `ENGINEERING.md` / `CONTRIBUTING.md` / `SECURITY.md` | REQUIRES HUMAN REVIEW | No | Sanitize before any public copy |
| `docs/STAGES/` | INTERNAL | No | Process workbooks |
| `docs/TEMPLATES/` | INTERNAL | No | Internal templates |
| `public-portfolio/` | PUBLIC | Yes | Curated public GitHub representation staging |
| `public-portfolio/safe-code/` | PUBLIC only if allowlisted | Default No | Empty allowlist |
| `agentready.egg-info/` | PRIVATE | No | Build artifact; should stay gitignored |

\* Publish `.env.example` only if it contains no real secrets (current scan: placeholders).

---

## Public GitHub representation (`ak-301/agentready`) — intended contents

| Artifact | Classification | Public? | Reason |
|----------|---------------|---------|--------|
| Polished README | PUBLIC | Yes | Recruiter entry |
| Architecture docs | PUBLIC | Yes | High-level |
| AAS overview | PUBLIC | Yes | Project spec concepts |
| Security principles / trust model | PUBLIC | Yes | Non-exploitable |
| Demo / dual-interface docs | PUBLIC | Yes | Controlled demo narrative |
| Engineering / testing overview | PUBLIC | Yes | Verified claims only |
| Resume project summary | PUBLIC | Yes | Recruiter |
| ADR summaries | PUBLIC | Yes | Non-sensitive |
| Screenshots | PUBLIC when reviewed | Conditional | No tokens/secrets |
| Selected safe code | PUBLIC when allowlisted | Default No | Empty today |

---

## Secrets / sensitive scan (2026-08-09)

| Item | Classification | Public? | Reason |
|------|---------------|---------|--------|
| Live API keys / cloud creds | — | No | **Not found** in tree |
| Private keys / certs | — | No | **Not found** |
| Real `.env` | PRIVATE secret | No | Not present / gitignored |
| In-memory demo tokens in tests | PRIVATE | No | Runtime-generated; do not publish dumps |
| Example `DATABASE_URL` in `.env.example` | PUBLIC example | Yes* | Local placeholder only |

Full write-up: [SECRETS_SCAN_2026-08-09.md](./SECRETS_SCAN_2026-08-09.md)

---

## Publication status

| Action | Status |
|--------|--------|
| Push to public GitHub `ak-301/agentready` | **DONE** — 2026-08-09 — allowlisted docs only |
| URL | https://github.com/ak-301/agentready |
| Visibility | PUBLIC |
| License | All Rights Reserved |
| Stage 13 started | **YES** — complete 2026-08-09; source PRIVATE |
| Private SoT mirrored | **NO** |
