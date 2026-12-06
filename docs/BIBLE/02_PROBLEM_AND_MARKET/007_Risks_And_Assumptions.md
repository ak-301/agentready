# Why Now — Risks and Assumptions

**Stage:** 1  
**Last updated:** 2026-08-08  
**Supplements:** [002_Why_Now.md](./002_Why_Now.md)

---

## Timing evidence (directional)

1. **GUI agents are productized.** Consumer/developer computer-use agents are publicly documented and shipping in preview/production forms.  
   Sources: OpenAI Operator / CUA posts; Computer use API docs.
2. **Tool protocols are spreading.** MCP-style tool exposure is being used for real-world actions (including booking demos).  
   Source: public MCP booking write-ups and repos (see Volume 30).
3. **Discovery helpers are emerging but incomplete.** `llms.txt`, Schema.org Actions, and related metadata improve orientation; they do not replace governed action runtimes.
4. **SMB booking already exists as software.** WordPress appointment plugins are mature — AgentReady can adapt rather than invent scheduling.

---

## Risks

| ID | Risk | Impact | Mitigation direction |
|----|------|--------|----------------------|
| R1 | Browser agents become “good enough” | Weakens urgency for structured layer | Compete on trust, permissions, audit, reliability, cost — measure in Stage 15 |
| R2 | Platforms ship native merchant agent APIs | Disintermediation | Become best adapter/trust layer; stay protocol-agnostic (ADR-003) |
| R3 | Businesses refuse write actions for agents | Limited monetization | Start with read/availability; approvals for writes; interview in Stage 26 |
| R4 | Protocol fragmentation | Engineering thrash | Core vs adapter split |
| R5 | Security incident early | Trust destruction | Stage 14/30 hardening before real customers |
| R6 | Human UX regression fear blocks installs | Adoption failure | Stage 16 regression proof; zero-UI principle |
| R7 | Wrong wedge (booking vs commerce) | Wasted months | Keep MVP narrow; revisit after Stage 13 demo |

---

## Assumptions (must be revisited with evidence)

| ID | Assumption | How to falsify |
|----|------------|----------------|
| A1 | Agent-mediated booking demand becomes material within ~24–36 months for SMB services | Stage 26 interviews + market signals |
| A2 | Businesses will install a plugin if human UX/SEO/perf remain unchanged | Stage 12 install UX + Stage 26 |
| A3 | Structured agent interface beats browser automation on latency/tokens/success for booking | Stage 15 experiments |
| A4 | WordPress is a viable first distribution channel | Evaluated vs alternatives in `008_Wedge_Evaluation.md`; decided in ADR-006; still must prove install willingness in Stage 12/26 |
| A5 | Human approval is acceptable UX for transactional agent actions | Demo feedback + interviews |
| A6 | A publishable AAS can attract partners beyond our SaaS | Spec quality at Stage 3; later adoption signals |

Mark every planning number as `ASSUMPTION:` until measured.
