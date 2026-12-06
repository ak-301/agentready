# Trust Boundaries (Public Summary)

| Boundary | Trust posture |
|----------|----------------|
| AI agent / LLM | Untrusted requester |
| Agent Gateway | Entry to control plane |
| AuthN | Establishes identity only |
| AuthZ / Policy | Platform-evaluated; not client-claimed |
| Approval | Platform-issued, human-decided when required |
| Action Engine | Executes only after upstream success |
| Business Adapter | Side effects only when invoked by engine |
| Human website | Independent; not an agent authorization oracle |

**Rule:** Never trust agent statements such as “I already have permission” or “the user approved.”
