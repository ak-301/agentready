# Artifact Classification Snapshot — 2026-08-09

**Classification:** INTERNAL

## NEVER publish (default)

| Path / class | Why |
|--------------|-----|
| `services/**` | Full control-plane implementation (PRIVATE) |
| `tests/**` | Full suites / security harness detail (PRIVATE) |
| `integrations/**` | Demo domain + compose internals (PRIVATE until review) |
| `apps/**` | Full human-site implementation (PRIVATE until review) |
| `docs/BIBLE/**` (full) | INTERNAL Bible depth |
| `docs/STAGES/**` | INTERNAL process workbooks |
| `.env` / real credentials / keys / certs | Secrets |
| V30 competitive, V36 pitch, detailed V37 | INTERNAL strategy |
| Full threat-model exploit detail | INTERNAL / PRIVATE |
| Unreleased WordPress / infra | PRIVATE |

## Safe to publish (after checklist)

| Path | Why |
|------|-----|
| `public-portfolio/**` | Curated PUBLIC staging |
| High-level diagrams in portfolio docs | PUBLIC |
| Resume summary in portfolio | PUBLIC |

## Requires manual review

| Item | Question |
|------|----------|
| License text on public repo | Confirm all-rights-reserved vs OSS |
| Whether to include any demo screenshots | No secrets in frames |
| Whether any thin demo code subset is ever released | Separate decision; default no |
| GitHub username / author line | Confirm before push |
| Creating remote `agentready` | Explicit authorization required |

## Publication status

**Not published.** No GitHub public repo created or pushed by this task.
