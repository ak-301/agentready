# Demo Eval (Stage 15)

Evaluation harness comparing:

- **Arm A — AgentReady** (demo agent through the full control plane)
- **Arm B — deterministic scripted baseline** against `apps/demo-business`

See ADR-027. Not a product feature. Not an LLM browser agent.

## Run (library)

```python
from demo_eval import run_comparison

summary = run_comparison(write=True)
```

## CLI

```bash
demo-eval --trials 1
```

Results: `research/experiments/` (gitignored payloads; never contains bearer tokens).
