# Methodology Sketch

**Stage:** 1 draft — formalize in Stage 25

## Experimental contrast (planned)

```text
Browser / GUI agent baseline
        vs
AgentReady structured interface
```

Same task family: appointment booking on a controlled demo site (and later a plugin-integrated site).

## Candidate metrics

- Task success rate
- End-to-end latency
- Interaction / step count
- Token or equivalent cost (when applicable)
- Failure rate and failure class distribution
- Human approval rate / correctness
- Security policy violations attempted vs blocked
- Human site: Lighthouse/perf deltas, visual diff, basic SEO checks

## Rules

- No invented numbers
- Publish method before results
- Separate pilot runs from reported runs
- Store raw logs under `research/experiments/`

## Threats to validity (early list)

- Demo site too clean vs real sites
- Agent prompt quality confounds
- Network variance
- Learning effects across retries
