# GTM Wedge Decision — SMB-Direct vs Agency-First

**Date:** 2026-08-08  
**Question:** First go-to-market motion: **SMB-direct** vs **agency-first**?  
**ADR:** ADR-010 (after this analysis)

---

## Alternatives

| ID | Motion | Description |
|----|--------|-------------|
| G1 | SMB-direct | Sell/install to salon/clinic/consultant owners one-by-one |
| G2 | Agency-first | Sell to WordPress/agencies that manage many service-business sites |
| G3 | Hybrid | Demo with SMBs for learning; distribute primarily via agencies |

---

## Epistemic inventory

**FACTS**
- No customer interviews or signed design partners exist in this repo yet.
- WordPress ecosystem historically includes agencies/freelancers who install plugins for clients (**industry pattern**, not our interview evidence).
- Our commercial integration target (per wedge matrix) is a WordPress plugin path after demo proof.

**ASSUMPTIONS**
- A1: Agencies care about installability, support burden, and not breaking client sites.
- A2: SMB owners care about bookings/revenue and fear SEO/design breakage.
- A3: Early stage founder bandwidth cannot support high-touch SMB sales at scale.

**HYPOTHESES**
- H-G1: Agency-first multiplies sites per relationship if the plugin is trusted.
- H-G2: SMB-direct yields faster qualitative learning about end-user trust/approvals.
- H-G3: Leading with agencies before proof invites “come back when it’s real” rejection.

**UNKNOWNs**
- Actual agency willingness to install an agent-layer plugin.
- CAC, sales cycle, pricing for either motion (no data — do not invent).
- Whether agencies require liability/insurance commitments we cannot offer yet.

---

## Comparison (decision-relevant)

| Dimension | G1 SMB-direct | G2 Agency-first | G3 Hybrid |
|-----------|---------------|-----------------|-----------|
| Learning about approvals/trust | H | M | H |
| Distribution leverage | L | H | M–H |
| Depends on unfinished plugin | H | H | M (demo first) |
| Sales bandwidth fit | L | M | M |
| Evidence available now | L | L | L |

All options are **evidence-poor**. Decision must be provisional.

---

## Decision

**Choose G3 Hybrid, sequenced:**

1. **Near term (through Stage 13–16):** Learn from founder-led conversations and demo walkthroughs with a small number of SMBs *and* agencies — **interviews, not sales**.
2. **First paid/distribution wedge after WP plugin exists:** **Agency-first** as primary distribution hypothesis (leverage), with SMB-direct as secondary for storytelling and feedback.
3. Do **not** claim either channel is validated until Stage 26 interviews produce evidence.

## Rejected

- **Pure SMB-direct as only plan:** Weak leverage; founder bandwidth risk (ASSUMPTION A3).
- **Pure agency-first immediately:** Premature without product proof; UNKNOWN liability/trust barriers.

## Revisit if

- Stage 26 shows agencies refuse agent write-access plugins → SMB-direct or marketplace partnerships.
- One agency design partner brings ≥N production sites quickly → double-down agency.
- SMBs self-serve install with low support → product-led SMB motion becomes viable.
