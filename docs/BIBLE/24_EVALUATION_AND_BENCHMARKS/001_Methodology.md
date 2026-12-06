# 001 Methodology

**Status:** Active (Stage 15 — locked by ADR-027; harness implementation pending authorization phrase)

## Contrast

```text
Arm A — AgentReady structured control path
        vs
Arm B — Deterministic scripted browser baseline (demo-business)
```

Same task family: appointment booking on the controlled demo site (AAS demonstration workflow only).

## Rules

- Do not invent numbers  
- Publish method before marketing results  
- Tokens / model calls / LLM cost = **N/A** for non-LLM AgentReady demo (not `0`)  
- Persist metric `tokens: "N/A"` without treating it as a secret; still redact real credentials  
- Store raw JSON under `research/experiments/`  
- Initial Stage 15 run = **pilot/harness validation, n=1 paired happy-path** — not statistical/performance conclusions  
- Never disable AuthN/AuthZ/Policy/Approval to improve scores  

## Threats to validity (early)

- Demo site cleaner than real SMB sites  
- Scripted baseline ≠ LLM GUI agent (explicitly deferred)  
- Network / machine variance  
- Lab approve hook ≠ production Approver UX  

See ADR-027 and `002_Browser_Baseline.md`.
