# Delegation Notes

**Status:** Design notes only (not implemented in Stage 9)

1. User/end-customer delegation (acting on behalf of a human) is **distinct** from agent authentication.
2. If added later, delegated user identity MUST be a separate verified binding — never an agent-claimed field.
3. Delegation MUST NOT collapse into agent AuthN tokens that mint permissions.
4. Approver authentication for human approval UX is Stage 11 (Approval Service), not Stage 9 agent AuthN.

Stage 9 implements **agent** authentication only.
