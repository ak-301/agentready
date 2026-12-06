# Wedge Decision Matrix (Stage 1 Validation)

**Date:** 2026-08-08  
**Status:** Analysis complete → decision in ADR-007  
**Prior note:** ADR-006 is treated as a *draft conclusion*, not binding, until this matrix completes. ADR-007 supersedes it.

---

## 1. Question

What should be our **initial MVP wedge** (workflow + platform approach), and specifically how should we sequence **WordPress** vs a **controlled demo site**?

We do **not** accept “WordPress + salons” because it was previously recommended.

---

## 2. Candidates (minimum three)

| ID | Candidate | Description |
|----|-----------|-------------|
| **W1** | Controlled demo site first | Build a normal human salon/service website + AgentReady layer; prove booking E2E and benchmarks before any CMS plugin |
| **W2** | WordPress + appointment booking plugin | Ship/install a WP plugin that adapts an existing booking plugin; commercial path from day one of integration work |
| **W3** | API-native scheduler first (Calendly or Square Bookings) | Integrate AgentReady to an existing structured booking API/OAuth app; skip human-website HTML adaptation initially |

Salon vertical is **not** a separate candidate; it is only an example service-booking ICP that can appear inside W1 or W2.

---

## 3. Epistemic inventory by candidate

### W1 — Controlled demo site first

**FACTS**
- The repository currently has no production plugin, gateway, or customer installs (`CURRENT_STATE.md`).
- A controlled site can be built to keep the human UI unchanged while adding a parallel agent interface (product principle ADR-001).
- Public materials document GUI/computer-use agents that operate websites without merchant APIs (e.g., OpenAI Computer-Using Agent / Operator posts; Computer use API docs).
- Structured booking tool demos exist in the wild (e.g., public MCP booking write-ups), showing the *pattern* of search → availability → book.

**ASSUMPTIONS**
- We can implement a faithful human booking UX on a demo site without needing a real CMS in v0.
- Benchmarks on a demo site will transfer directionally to WP later (not identical).

**HYPOTHESES**
- H1: A controlled demo yields cleaner causal measurement (AgentReady vs browser agent) than a messy production WP install.
- H2: Demo-first reduces time-to-first-measurable-demo versus building WP plugin + adapter first.

**UNKNOWNs**
- Exact engineering days for demo vs WP (no timesheet evidence yet).
- Whether investors/customers discount a demo as “not real.”
- Whether demo work creates throwaway code vs reusable adapters.

---

### W2 — WordPress + appointment booking plugin

**FACTS**
- Multiple independent CMS-share summaries for 2025–2026 report WordPress as the largest CMS by share of websites (commonly cited ~42–43% of sites / ~60% of CMS). Sources differ in method; treat as **order-of-magnitude**, not precise TAM.  
  Examples: Search Engine Journal W3Techs summary (Oct 2025); Colorlib CMS share compilation.
- At least one SMB-site audit reports WordPress as the plurality CMS among small businesses audited, with Wix elevated in salons specifically.  
  Source: Elevate Web Design SMB CMS statistics 2026 (salon Wix share claimed higher than WP in that salon slice — important counter-signal).
- WordPress.org hosts appointment booking plugins (e.g., LatePoint, Easy Appointments) with public plugin pages describing booking features.
- WordPress plugins can be distributed without a proprietary app-store approval gate (contrast closed SaaS app stores).

**ASSUMPTIONS**
- A non-trivial set of appointment businesses run booking via WP plugins (plausible from plugin existence; **count unknown**).
- Plugin install can remain additive (no human UI change) if engineered carefully.
- Agencies install plugins for many clients (common WP ecosystem pattern; **not interview-validated here**).

**HYPOTHESES**
- H3: WP plugin is the fastest *distribution* path among open website platforms for AgentReady’s thesis.
- H4: Adapting one booking plugin is feasible without rewriting the human theme.

**UNKNOWNs**
- Number of businesses with WP + booking plugin that would install AgentReady.
- Willingness to enable write actions for agents.
- Which booking plugin’s APIs/hooks are adequate (LatePoint vs Bookly vs Easy Appointments vs others) — not reverse-engineered in Stage 1.
- Actual support burden of WP version matrix.

---

### W3 — API-native scheduler first (Calendly or Square Bookings)

**FACTS**
- Calendly publishes developer APIs (REST, webhooks, embed) and publicly documents an MCP server for scheduling actions.  
  Sources: https://developer.calendly.com/ ; Calendly developer blog on APIs/MCP.
- Square publishes a Bookings API for appointment create/manage, with plan/permission nuances for seller-level writes.  
  Source: https://developer.squareup.com/docs/bookings-api/what-it-is
- These systems are already machine-structured; they are not primarily “HTML websites needing an additive layer.”

**ASSUMPTIONS**
- OAuth app review / partner constraints are non-trivial but solvable.
- End users of Calendly/Square overlap partially with “businesses that have websites.”

**HYPOTHESES**
- H5: API-first yields fastest transactional integration *if* the product thesis were “agent connector to schedulers.”
- H6: API-first is a **weak proof** of AgentReady’s core thesis (additive layer on human-first websites).

**UNKNOWNs**
- Rate limits, partner approval timelines, commercial terms (not researched in depth here).
- Whether Calendly/Square will productize competing agent surfaces that obsolete a thin wrapper.

---

## 4. Criteria and weights

Score each criterion **1–5** where **5 = better for Stage 1→13 goals** (for complexity criteria, 5 = lower complexity / easier).

Weights sum to 100.

| Criterion | Weight | Rationale for weight |
|-----------|-------:|----------------------|
| Ability to demonstrate the core problem (human site + agent layer) | 12 | Load-bearing thesis |
| Time to MVP / first E2E demo | 10 | Stage 1–13 execution |
| Ability to measure improvement vs browser agents | 10 | Research + proof |
| Research value (clean experiments) | 8 | University / evidence track |
| Technical complexity (lower=better) | 7 | Small-team constraint |
| Integration difficulty (lower=better) | 7 | Same |
| Availability of existing APIs/hooks | 6 | Speed |
| Authentication complexity (lower=better) | 5 | Risk |
| Security complexity (lower=better) | 5 | Risk |
| Transaction complexity (lower=better) | 5 | Avoid payments |
| Market accessibility | 6 | Can we reach someone |
| Number of potential businesses (directional) | 5 | Upside |
| Ability to expand later | 5 | Strategy |
| Startup potential (path to a company) | 5 | Founder goal |
| Competitive pressure (lower pressure=better) | 4 | Room to learn |

**Note:** Scores below are **reasoned judgments grounded in the FACT/ASSUMPTION/UNKNOWN inventory**, not measured KPIs. Where UNKNOWN dominates, scores are conservative and flagged.

---

## 5. Scores

### Scoring table

| Criterion | W | W1 Demo | W2 WordPress | W3 API-native |
|-----------|--:|--------:|-------------:|--------------:|
| Demonstrate core problem | 12 | **5** | 4 | **2** |
| Time to MVP | 10 | **5** | 3 | 4 |
| Measure improvement | 10 | **5** | 3 | 3 |
| Research value | 8 | **5** | 3 | 2 |
| Tech complexity (ease) | 7 | **4** | 3 | 4 |
| Integration difficulty (ease) | 7 | **4** | 2 | 4 |
| Existing APIs/hooks | 6 | 3 | 3 | **5** |
| Auth complexity (ease) | 5 | **4** | 3 | 3 |
| Security complexity (ease) | 5 | **4** | 3 | 3 |
| Transaction complexity (ease) | 5 | **4** | 4 | 4 |
| Market accessibility | 6 | 1 | **5** | 4 |
| Potential businesses | 5 | 1 | **4** | 3 |
| Expand later | 5 | 3 | **5** | 4 |
| Startup potential | 5 | 2 | **5** | 3 |
| Competitive pressure (ease) | 4 | **4** | 3 | **2** |
| **Weighted total** | 100 | **392** | **345** | **327** |

Weighted total = Σ (weight × score). Max possible = 500.

### Interpretation

- **W1 scores highest** for proving the product thesis quickly and cleanly.
- **W2 scores highest** on market/startup expansion dimensions but loses on time-to-proof and measurement cleanliness.
- **W3** has strong APIs but **fails the core-problem demonstration criterion** hardest — it risks building a scheduler connector, not a human-website agent layer.

---

## 6. Decision (analysis conclusion — ADR-007 formalizes)

### Recommended MVP shape (split sequencing intentionally)

1. **Workflow (all paths):** Appointment booking (read availability → approve → book). Not e-commerce checkout for v1.
2. **First build path (engineering / research MVP):** **W1 controlled demo site first** to reach Stage 13–16 proof (E2E + measurement + human UX non-regression on a site we control).
3. **First commercial integration target:** **W2 WordPress + one booking plugin**, started once core gateway/actions are proven on the demo (or thin-parallel after Stage 8–11, but not as the blocker to first measurement).
4. **Not v1 core:** W3 as primary wedge (keep as later adapter).

### Why this is not “WordPress + salons because it was recommended”

- Salons are **not** selected as an exclusive vertical; they are an optional demo skin.
- WordPress is selected as **commercial target** after comparison, not as the first engineering artifact.
- Demo-first won the weighted matrix on thesis-proof criteria; WordPress won distribution criteria — the decision combines them by **sequence**, rather than pretending one candidate wins every criterion.

### Alternatives rejected

| Rejected | Why |
|----------|-----|
| WordPress plugin as *first* engineering work | Slower to first clean benchmark; plugin matrix UNKNOWN; blocks research proof |
| API-native Calendly/Square as MVP core | Weak demonstration of additive human-website layer; higher competitive pressure from platform-native agent features |
| Salon-only Wix-first | Not scored as full candidate here; prior audit shows salon Wix skew but closed distribution + gatekeeping; revisit if Stage 26 shows salon ICP unreachable on WP |
| Universal any-website | Out of scope (too broad) |
| E-commerce checkout | Payments/PCI transaction complexity |

### What would cause revisit

- Demo benchmarks succeed but **no WP path is technically feasible** after Stage 12 spike → reconsider W3 adapters or Wix.
- Stage 26 interviews show target customers are overwhelmingly on Wix/Square, not WP → revisit platform.
- A platform ships a governed merchant agent standard that makes our WP plugin redundant → revisit positioning/wedge.
- Demo is discounted so heavily by design partners that commercial learning is blocked → pull WP earlier.

---

## 7. Mapping to open question #1

**Q:** WordPress vs controlled demo site first?  
**A:** **Controlled demo site first** for proof; **WordPress next** as commercial integration. Both are part of the MVP program; sequencing is demo → WP.

---

## 8. Sources (non-fabricated)

- Repo state: `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
- ADR-001 additive principle
- OpenAI CUA/Operator / computer-use documentation (GUI agent baseline existence)
- Calendly developer portal / MCP announcement materials
- Square Bookings API documentation
- CMS share secondary summaries (W3Techs via SEJ; Colorlib compilation)
- Elevate Web Design SMB CMS audit 2026 (includes salon × Wix signal)
- WordPress.org plugin directory pages for appointment plugins
- Prior Stage 1 notes: `006_Research_Notes.md`, `008_Wedge_Evaluation.md`
