# Naming Decision — “AgentReady”

**Date:** 2026-08-08  
**Question:** Keep **AgentReady** as working/product name vs alternatives?  
**ADR:** ADR-009 (after this analysis)

---

## Alternatives considered

| ID | Name | Notes |
|----|------|-------|
| N1 | **AgentReady** (current) | Describes outcome: business is “ready” for agents |
| N2 | AgentLayer | Emphasizes additive layer metaphor |
| N3 | SiteCapabilities / CapabilityGate | Emphasizes capability registry |
| N4 | WebAgent Bridge | Emphasizes bridging human web ↔ agents |
| N5 | Placeholder codename only until launch | Delay branding |

---

## Epistemic inventory

**FACTS**
- Repository and docs already use “AgentReady” consistently.
- No trademark clearance search is recorded in this repository.

**ASSUMPTIONS**
- Renaming before public launch is cheap; renaming after customers/PRs is expensive.
- A working name does not need to be final legal brand.

**HYPOTHESES**
- H-N1: Outcome-oriented names (“ready”) match business-outcome pitch better than protocol names.
- H-N2: Names that include “AI” or a single vendor are worse long-term.

**UNKNOWNs**
- Trademark availability in relevant classes/jurisdictions.
- Domain availability for ideal TLD(s).
- Pronunciation/confusion in non-English markets.
- Whether “AgentReady” is already used by another product (not exhaustively searched here).

---

## Decision criteria (qualitative)

| Criterion | Prefer |
|-----------|--------|
| Matches pitch (business outcome) | Ready / preparedness language |
| Does not imply replacing the website | Avoid “AI website builder” connotations |
| Protocol-agnostic | Avoid MCP-/vendor-locked names |
| Reversible | Working name OK if UNKNOWN legal status |

---

## Decision

**Keep `AgentReady` as the working product name** through Stage 13 demo.

**Do not treat it as final registered brand** until a basic trademark/domain check is done (pre-public launch gate).

## Rejected

- **Immediate rebrand (N2–N4):** No evidence current name blocks Stage 1–13; churn cost without legal data.
- **Codename-only (N5):** Reduces clarity across Bible/docs for little gain pre-launch.

## Revisit if

- Trademark conflict or domain impossibility discovered.
- Customer interviews show confusion (“ready for what?”).
- Positioning shifts to standard-first (AAS) and product name should subordinate.
