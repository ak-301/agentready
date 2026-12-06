# Business Adapters — Security Notes

| Topic | Stance |
|-------|--------|
| Adapter ≠ AuthZ | No grants/policy inside adapter |
| Shared SoR | Human + agent can race; agent commit fails if slot taken |
| Approval | Agent book still requires platform approval |
| Isolation | Human site never calls gateway AAS |
| High-risk | Payments etc. denied by Policy / missing actions |

## Limitations

- In-memory SoR
- No durable locking beyond process memory
- Not production-ready
