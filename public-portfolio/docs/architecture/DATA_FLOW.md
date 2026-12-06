# Data Flow (Public Summary)

## Agent path (demonstration)

```text
Agent → Gateway → AuthN → AuthZ → Policy
  → prepare (approval material)
  → human approve
  → book (re-validate binding) → Adapter → Business system → Audit
```

## Human path

```text
Human browser → Human website → Business system
```

Human booking does not replace AAS approval requirements for agents.
