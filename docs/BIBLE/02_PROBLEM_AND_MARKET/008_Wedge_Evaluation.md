# MVP Wedge Evaluation (Stage 1)

**Status:** Evaluation complete — decision recorded in ADR-006  
**Date:** 2026-08-08  
**Method:** Hypothesis → desk research → compare alternatives → decide → ADR  

This document exists because early drafts treated “WordPress + appointment booking / salons” as settled. That was premature. Stage 1’s job is to **test** the wedge.

---

## 1. Starting hypothesis (not a decision)

> **H-WEDGE:** WordPress sites that already run appointment booking (salons and similar service businesses) are a good initial wedge for AgentReady.

Falsifiable if another platform/workflow scores significantly better on the criteria below, or if WordPress fails key criteria.

---

## 2. Decision criteria (MVP)

Weight for a **first wedge** (not long-term platform strategy):

| ID | Criterion | Why it matters |
|----|-----------|----------------|
| C1 | Matches additive principle (human site unchanged) | Core product rule |
| C2 | One-click / low-friction install path | Adoption |
| C3 | Avoids payments/PCI in v1 | Speed + risk |
| C4 | Clear Discover → Act → Approve demo | Proof |
| C5 | Realistic for a small team in ~90 days | Execution |
| C6 | Reach among target businesses | Learning speed / distribution |
| C7 | Low platform gatekeeping for v1 | Independence |
| C8 | Differentiates vs “just use browser agents” | Why we exist |
| C9 | Leaves a path to expand later | Strategy |

Scoring: **H** high / **M** medium / **L** low fit. Judgments are reasoned, not numerical TAM claims.

---

## 3. Alternatives considered

### A. Workflow alternatives

| Option | C3 Payments | C4 Demo clarity | C8 Differentiation | Notes |
|--------|-------------|-----------------|--------------------|-------|
| **A1 Appointment booking** | H | H | H | Natural risk tiers; inventory = slots |
| **A2 E-commerce checkout** | L | H | H | PCI/payments; deferred |
| **A3 Restaurant table booking** | H | H | H | Valid; inventory similar; less WP-plugin density than general appointments (directional) |
| **A4 Read-only FAQ/search** | H | L | L | Too weak as killer demo |
| **A5 Universal “any website”** | M | L | M | Explicitly too broad for MVP |

**Workflow conclusion:** Appointment booking remains the best *workflow* family. Salons are an **example ICP**, not the only business type inside that family (clinics, barbers, consultants, tutors also fit).

---

### B. Platform / distribution alternatives

| Option | C1 Additive | C2 Install | C5 Speed | C6 Reach | C7 Gatekeeping | Notes / sources |
|--------|-------------|------------|----------|----------|----------------|-----------------|
| **B1 WordPress + booking plugins** | H | H (plugin) | H | H for service SMBs | L (self-hosted plugin) | WP still ~42–43% of sites / ~60% of CMS (W3Techs-class reports 2025–2026). SMB audits show WP dominant for service businesses. Booking plugins exist (LatePoint, Easy Appointments, Bookly). |
| **B2 Wix (salon-heavy)** | M | M (app store) | M | M; **salon-skewed** | H | One SMB audit reports Wix ~13% among salons vs lower elsewhere — strong *salon* signal, weaker open install story. |
| **B3 Squarespace** | M | M | M | L–M | H | Smaller share; closed ecosystem. |
| **B4 Shopify** | H (app) | H (app store) | M | H retail | M | Commerce-first; appointments secondary; pulls toward payments. |
| **B5 Square Appointments API** | M | M (OAuth) | M | Square sellers | M | Real Bookings API; more “POS ecosystem app” than website agent layer. Seller-level writes need paid plans/scopes. https://developer.squareup.com/docs/bookings-api/what-it-is |
| **B6 Calendly API / MCP** | L–M | H (OAuth) | H | Calendly users | M | Already structured; Calendly ships developer APIs and MCP. Less aligned with “convert human websites.” https://developer.calendly.com/ |
| **B7 Mindbody / Booksy partner APIs** | M | L–M | L | Dense vertical | H | Partner approval, marketplace dynamics; slower MVP. https://developers.mindbodyonline.com |
| **B8 Controlled demo site only** | H | N/A | H | L (zero distribution) | N/A | Excellent for engineering/research demo; **does not validate install willingness**. |

**Market-share sources (directional; methods differ across publishers):**

- W3Techs-style CMS share summaries reporting WordPress ~42–43% of websites (2025–2026), with SaaS builders growing.  
  e.g. https://www.searchenginejournal.com/cms-market-share-spa/454039/  
  https://colorlib.com/wp/cms-market-share/
- Small-business CMS audit claiming WP ~43.6% overall; Wix elevated in salons (~13.1%).  
  https://elevatewebdesign.ca/blog/small-business-cms-statistics-2026

**ASSUMPTION:** Third-party CMS share figures are approximate. We use them for relative ranking, not precise TAM.

---

## 4. Comparison matrix (shortlist)

| Candidate | Keep? | Why |
|-----------|-------|-----|
| WP + appointment booking plugins | **Yes — recommended** | Best balance of additive install, workflow fit, reach, speed, low gatekeeping |
| Wix + salons | Strong runner-up for *salon-only* | Better salon concentration in one audit; worse open plugin path; gatekeeping |
| Square / Calendly / Mindbody | Later adapters | Faster structured APIs, but weaker fit to “human website + agent layer” thesis for v1 |
| Shopify commerce | Later | Payments + different workflow |
| Demo-only | Engineering aid | Use if needed to unblock Stage 12–13, not as the commercial wedge |

---

## 5. What would have changed our mind

We would pick a different wedge if research showed any of:

1. WordPress booking plugins cannot expose availability/book without rewriting the human UI (fails C1/C2)
2. A closed platform offers dramatically faster partner distribution *and* allows additive non-UI changes
3. Appointment booking is already solved end-to-end by a dominant open standard businesses already install
4. Salons overwhelmingly live on one closed SaaS with no WP path — forcing a salon-only Wix/Mindbody strategy

**Finding:** None of (1)–(4) is clearly true from Stage 1 desk research. Wix salon skew is real but not decisive enough to abandon WordPress’s broader service-SMB + open-plugin advantages.

---

## 6. Decision (summary)

See **ADR-006** for the normative decision.

Working outcome:

1. **Workflow:** Appointment booking (not salon-exclusive).
2. **Platform:** WordPress plugin as first commercial integration path.
3. **ICP example:** Salons/barbers/clinics/consultants — salons are illustrative, not exclusive.
4. **Engineering escape hatch:** Controlled demo site allowed to prove Stage 13 metrics earlier, without pretending it validates install willingness.
5. **Explicit non-choices for v1:** Shopify checkout, Calendly-as-core, Mindbody partner track, Wix-first.

---

## 7. Residual risks

| Risk | Note |
|------|------|
| Wix may win more *salons* than WP in some geographies | Expand later; don’t narrow v1 to salon-only |
| WP share is slowly declining vs SaaS builders | Still largest beachhead; revisit yearly |
| Calendly/Square may ship agent features | Compete on multi-site trust layer + website-owned businesses |
| Plugin fragmentation (LatePoint vs Bookly vs …) | Stage 12 must pick one adapter first |
