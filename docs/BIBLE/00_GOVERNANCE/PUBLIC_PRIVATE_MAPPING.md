# Public ↔ Private Mapping

**Status:** Active  
**Classification:** INTERNAL

Maps private Bible volumes to public-safe portfolio docs under `public-portfolio/docs/`.

| Private (INTERNAL / PRIVATE) | Public-safe (PUBLIC) |
|------------------------------|----------------------|
| V01 Founder Vision | `docs/overview/PROJECT_OVERVIEW.md` (high-level only) |
| V02 Problem & Market | `docs/overview/PROBLEM.md` (no confidential research dump) |
| V03 PRD / MVP | `docs/overview/SOLUTION.md`, README MVP section |
| V05 AAS (full normative) | `docs/aas/AAS_OVERVIEW.md`, `AAS_V0_1_CONCEPTS.md` (concepts only) |
| V06 Architecture | `docs/architecture/*` |
| V07 Data Architecture | Omit detailed schemas from PUBLIC unless reviewed |
| V09–V14 Control-plane volumes | High-level in architecture/security; **not** full implementation docs |
| V15 Security / threat model | `docs/security/*` principles only — not full threat-model exploit detail |
| V17–V19 Integrations / adapters | `docs/demo/*` dual-interface demo description |
| V23 Testing | `docs/engineering/TESTING.md` |
| V30 Competitive | **INTERNAL** — do not publish |
| V36 Pitch / fundraising | **INTERNAL** — do not publish |
| V37 Roadmap (detailed) | High-level roadmap in README only |
| V39 Full ADRs | `docs/decisions/PUBLIC_ARCHITECTURE_DECISIONS.md` (summaries) |
| V40 Change log (full) | Optional high-level “Current Status”; not full internal change dump |
| `services/**` implementation | **PRIVATE** by default |
| `tests/**` | **PRIVATE** by default (philosophy PUBLIC) |
| `public-portfolio/**` | **PUBLIC** staging for future portfolio repo |

## Runtime code

| Area | Classification |
|------|----------------|
| Gateway / Auth / Policy / Approval / Action Engine / Registry source | PRIVATE |
| Demo human site + domain store | PRIVATE until intentional demo release review |
| Curated diagrams & narrative in `public-portfolio/` | PUBLIC |

## Do not duplicate

Public docs are **summaries**, not copies of confidential internal documents.
