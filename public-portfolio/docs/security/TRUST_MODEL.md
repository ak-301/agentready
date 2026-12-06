# Trust Model (Public)

**Agents are untrusted requesters. AgentReady is the authority.**

**The LLM does not determine its own permissions.**

| Party | Posture |
|-------|---------|
| Agent | Untrusted |
| Authenticated agent identity | Known identity ≠ grants |
| Business policy config | Trusted as business intent once set through proper admin paths |
| Human approval signal | Trusted only if platform-issued/verified |
| Human website | Not an authorization oracle for agents |
