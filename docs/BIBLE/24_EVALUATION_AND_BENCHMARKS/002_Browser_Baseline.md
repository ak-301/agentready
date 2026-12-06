# 002 Browser Baseline

**Status:** Active definition (Stage 15 implemented)

## MVP definition

**Deterministic scripted interactions** against `apps/demo-business` (Cedar & Co. human site), treating the site as a **black box**.

Implementation: `demo_eval.arm_b.run_browser_baseline_trial` (HTTP scripted: home → services → book form → availability → POST book → confirmation).

## What it is

- A controlled **measurement instrument** for Arm B  
- Comparable task family: appointment booking  

## What it is not

- An AgentReady product feature  
- A browser automation product  
- An LLM GUI / browser agent (**explicitly deferred**)  
- A customer-facing product  
- An autonomous agent  

## Boundaries

- Must not call AgentReady Gateway for the baseline arm’s “success path” definition  
- Must not bypass Arm A’s control architecture when measuring AgentReady  
- Human UX visual/SEO/perf regression belongs to **Stage 16**, not Stage 15  

See ADR-027.
