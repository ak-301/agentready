# Competitive Comparison Dimensions — Control Layer

**Status:** Framework for honest comparison. No unearned “we win” claims.

| Dimension | Browser/GUI agents | One-off tool servers | Raw API integration | AgentReady (intended) |
|-----------|--------------------|----------------------|---------------------|------------------------|
| Human website preservation | Usually yes (no install) | N/A / varies | N/A | Design goal: yes |
| Business-controlled permissions | Weak | Often ad hoc | App-specific | Design goal: first-class |
| User approval | Sometimes in agent UX | Varies | App-specific | Design goal: platform-scoped approvals |
| Capability discovery | Implicit/fragile | Tool list | OpenAPI/docs | Design goal: registry |
| Structured actions | Low | High | High | Design goal: high |
| Authentication | Site login / cookies | Tokens | OAuth/API keys | Design goal: agent identity layer |
| Authorization / policy | Weak | Varies | App-specific | Design goal: ALLOW/DENY/APPROVAL engine |
| Auditability | Weak | Varies | App logs | Design goal: action audit trail |
| Installability for SMBs | None needed | Low | Low | Design goal: plugin path |
| Integration complexity | Low for merchant | Medium | High | Medium (target: plugin) |

**FACT:** GUI agents and tool servers exist (public docs/demos).  
**HYPOTHESIS:** Merchants will value a permissioned control layer.  
**UNKNOWN:** Willingness to install and configure permissions.
