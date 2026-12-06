# Public Release Allowlist

**Status:** Active — post Public Release Review Gate (2026-08-09)  
**Classification:** INTERNAL  
**Target:** `ak-301/agentready` (when explicitly approved)  
**Rule:** Only files listed under **PUBLIC** are candidates. Everything else is out.

Related: [VISIBILITY_MANIFEST.md](./VISIBILITY_MANIFEST.md) · [PUBLIC_RELEASE_CHECKLIST.md](./PUBLIC_RELEASE_CHECKLIST.md) · `public-portfolio/PUBLIC_RELEASE_MANIFEST.md`

---

## PUBLIC (approved candidates after checklist)

These map to the public GitHub representation root (paths relative to `public-portfolio/` staging):

| Staging path | Public repo path |
|--------------|------------------|
| `README.md` | `README.md` |
| `LICENSE` | `LICENSE` |
| `PUBLIC_RELEASE_MANIFEST.md` | `PUBLIC_RELEASE_MANIFEST.md` |
| `docs/overview/PROJECT_OVERVIEW.md` | `docs/overview/PROJECT_OVERVIEW.md` |
| `docs/overview/PROBLEM.md` | `docs/overview/PROBLEM.md` |
| `docs/overview/SOLUTION.md` | `docs/overview/SOLUTION.md` |
| `docs/overview/RESUME_PROJECT_SUMMARY.md` | `docs/overview/RESUME_PROJECT_SUMMARY.md` |
| `docs/architecture/SYSTEM_ARCHITECTURE.md` | `docs/architecture/SYSTEM_ARCHITECTURE.md` |
| `docs/architecture/TRUST_BOUNDARIES.md` | `docs/architecture/TRUST_BOUNDARIES.md` |
| `docs/architecture/DATA_FLOW.md` | `docs/architecture/DATA_FLOW.md` |
| `docs/aas/AAS_OVERVIEW.md` | `docs/aas/AAS_OVERVIEW.md` |
| `docs/aas/AAS_V0_1_CONCEPTS.md` | `docs/aas/AAS_V0_1_CONCEPTS.md` |
| `docs/security/TRUST_MODEL.md` | `docs/security/TRUST_MODEL.md` |
| `docs/security/SECURITY_PRINCIPLES.md` | `docs/security/SECURITY_PRINCIPLES.md` |
| `docs/demo/DEMO_FLOW.md` | `docs/demo/DEMO_FLOW.md` |
| `docs/demo/DUAL_INTERFACE.md` | `docs/demo/DUAL_INTERFACE.md` |
| `docs/engineering/TECH_STACK.md` | `docs/engineering/TECH_STACK.md` |
| `docs/engineering/TESTING.md` | `docs/engineering/TESTING.md` |
| `docs/decisions/PUBLIC_ARCHITECTURE_DECISIONS.md` | `docs/decisions/PUBLIC_ARCHITECTURE_DECISIONS.md` |
| `docs/demo/assets/README.md` | `docs/demo/assets/README.md` (placeholder only; no image files yet) |
| `examples/README.md` | `examples/README.md` (states no public code examples yet) |

---

## REQUIRES HUMAN REVIEW

| Item | Why |
|------|-----|
| Any future screenshot under `docs/demo/assets/*` | Must not show tokens, private URLs, PII |
| Any future file under `examples/` or `safe-code/` | Empty today; code needs separate allowlist + review |
| Publishing GitHub topics / description text | Confirm wording before first create |
| Open-source license change | See LICENSE_RECOMMENDATION — human decision |
| Root SoT `README.md` / `ENGINEERING.md` / `SECURITY.md` | Not in allowlist; do not copy unless sanitized & approved |
| `apps/demo-business/` source | Demo narrative OK; full site source not approved |

---

## DO NOT PUBLISH

| Item | Why |
|------|-----|
| Entire private SoT (`services/`, `tests/`, `integrations/`, `apps/`, `plugins/`) | PRIVATE implementation |
| Full `docs/BIBLE/` | INTERNAL |
| `docs/STAGES/` | INTERNAL |
| `public-portfolio/SAFE_CODE_ALLOWLIST.md` | INTERNAL process (rejected-by-default lists) |
| `public-portfolio/PUBLICATION_MANIFEST.md` | Superseded / staging process; use PUBLIC_RELEASE_MANIFEST |
| `public-portfolio/safe-code/**` except empty policy | No approved code |
| `.env`, credentials, keys, certs | Secrets |
| Competitive / pitch / fundraising volumes | INTERNAL commercial IP |
| Auth/policy/approval implementation detail | PRIVATE |
| Unreleased WordPress implementation | PRIVATE |
| Fake/filler code | Forbidden |

---

## Recommended public repository structure

```text
agentready/
├── README.md
├── LICENSE
├── PUBLIC_RELEASE_MANIFEST.md
├── docs/
│   ├── overview/
│   ├── architecture/
│   ├── aas/
│   ├── security/
│   ├── demo/
│   │   └── assets/          # screenshots when reviewed
│   ├── engineering/
│   └── decisions/
└── examples/
    └── README.md            # no code examples yet
```

---

## Publication status

**Published:** 2026-08-09 → https://github.com/ak-301/agentready  
**Scope:** Allowlisted public representation only (see this file + `PUBLIC_RELEASE_ALLOWLIST.md`).  
**Not published:** private implementation, full Bible, internals, secrets.
