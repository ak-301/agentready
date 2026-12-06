# Public Architecture Decisions (Summaries)

High-level decision themes for public readers. Detailed internal ADRs remain in the private source of truth.

| Theme | Decision (summary) |
|-------|---------------------|
| Additive layer | Never replace the human website; parallel agent interface |
| Autonomy | Opt-in, policy-controlled; LLM ≠ AuthZ |
| Demo sequencing | Controlled demo proof before a commercial website-integration path |
| Architecture | FastAPI modular monolith; extract modules later without rewriting domain meaning |
| Store design | PostgreSQL as intended primary store (design); demos may use in-memory |
| Transport | REST first; protocol-agnostic core |
| AuthN | Platform-issued credentials; identity ≠ grants |
| AuthZ / Policy | Separate grant authorization from platform policy decisions |
| Approval | Platform-issued approval objects; binding re-validated at execute |
| Dual interface | Human site and agent path can share demo business data; human site independent of gateway |

AAS v0.1 remains a **project specification**, not an industry standard.
