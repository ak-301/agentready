# Agent Stories — MVP

These are requirements from the **agent client** perspective. Agents remain untrusted requesters.

| ID | Story | P |
|----|-------|:-:|
| AS-1 | As an agent, I want to authenticate to AgentReady, so that I can call tenant APIs. | P0 |
| AS-2 | As an agent, I want to discover business capabilities and action schemas, so that I do not guess HTML. | P0 |
| AS-3 | As an agent, I want to list/search services and fetch service details as structured data. | P0 |
| AS-4 | As an agent, I want to check availability for a service and date/time constraints. | P0 |
| AS-5 | As an agent, I want to prepare a booking and receive REQUIRES_APPROVAL with an `approval_id`, so that I can ask the user to confirm. | P0 |
| AS-6 | As an agent, I want to execute `book_appointment` only with a valid approval binding, so that policy is enforced by the platform. | P0 |
| AS-7 | As an agent, I want structured DENY/error responses when I lack grants or violate policy, so that I can stop or escalate. | P0 |
| AS-8 | As an agent, I must not be able to force execution by claiming “user already approved” without a platform approval object. | P0 |
| AS-9 | As an agent, I want idempotent execute semantics under retries, so that timeouts do not double-book. | P0 |
| AS-10 | As an agent, I want correlation/request IDs in responses, so that failures can be debugged. | P1 |

## Non-stories (MVP)

- Autonomous book without approval
- Payment tools
- Scraping the human DOM as the primary interface
- Trusting page content as authorization
