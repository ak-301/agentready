# Competitor / Substitute Sheets

Each sheet is a category. Named products are examples, not exhaustive.

---

## A. GUI / computer-use agents

**Examples:** Platform computer-use / operator-style agents  
**Sources:** OpenAI CUA/Operator posts; computer-use API docs  

| Dimension | Notes |
|-----------|-------|
| Strength | Works on many sites without merchant integration |
| Weakness | Latency, fragility, weak merchant control |
| Threat to us | May reduce urgency if “good enough” |
| Opportunity | Merchants still need governed channel + analytics |

---

## B. Browser automation MCP / harnesses

**Examples:** Public MCP servers wrapping Playwright/stealth browsers for booking sites  
**Pattern:** Agent tools that still drive UI under the hood  

| Dimension | Notes |
|-----------|-------|
| Strength | Tool-shaped interface for agents |
| Weakness | Still brittle; anti-bot; poor business policy surface |
| Threat | Confused positioning (“agents can already book”) |
| Opportunity | Differentiate on first-party structured adapters + trust |

---

## C. Vertical structured booking tool servers

**Examples:** MCP servers for restaurant/table booking or commerce protocols  

| Dimension | Notes |
|-----------|-------|
| Strength | Correct architecture for reliability |
| Weakness | Often one vertical, one protocol, limited SMB install path |
| Threat | Protocol lock-in narratives |
| Opportunity | AAS + multi-protocol adapters + WordPress wedge |

---

## D. Metadata / discovery-only approaches

**Examples:** Schema.org ReserveAction; llms.txt  

| Dimension | Notes |
|-----------|-------|
| Strength | Cheap to publish; helps discovery |
| Weakness | Not a secure action runtime |
| Threat | Low — complementary |
| Opportunity | Detect/emit metadata as part of readiness score |

---

## E. Existing booking SaaS / WP plugins

**Examples:** LatePoint, Bookly, Easy Appointments  

| Dimension | Notes |
|-----------|-------|
| Strength | Own calendar/inventory; human booking UX |
| Weakness | Human-web oriented; agent channel secondary/absent |
| Threat | Could add agent features natively |
| Opportunity | Partner/adapt rather than replace scheduling |

---

## F. Custom agency APIs

| Dimension | Notes |
|-----------|-------|
| Strength | Fits one client perfectly |
| Weakness | Expensive; not a standard; weak cross-agent story |
| Threat | Status quo for sophisticated businesses |
| Opportunity | Productize the repeated pattern |
