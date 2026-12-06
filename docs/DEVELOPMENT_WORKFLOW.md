# Development Workflow

How AgentReady is built in controlled stages.

## Principles

- One stage at a time
- Documentation and decisions stay in sync with implementation
- Human website experience must not regress
- Compiling code is not the definition of done

## Loop

```text
Check CURRENT_STATE → open stage spec → implement → test → update Bible → review → next stage
```

## Every work session

1. Read `ENGINEERING.md`
2. Read `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. Open the next approved file under `docs/STAGES/`
4. Complete required work and documentation updates
5. Fill `docs/TEMPLATES/STAGE_COMPLETION.md` into `docs/STAGES/completions/`
6. Update change log and ADRs when decisions change
7. Stop for review before the next stage

## Documentation updates required each stage

1. Touched volumes under `docs/BIBLE/`
2. `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. ADR(s) if decisions were made
4. Change log entry under `docs/BIBLE/40_CHANGE_LOG/`
5. Stage completion record

## Suggested sequencing

| Phase | Focus |
|-------|-------|
| Foundation | Stages 0–3 (docs, requirements, specification) |
| Design | Stages 4–5 (architecture, data) |
| Core build | Stages 6–13 (gateway through first end-to-end demo) |
| Hardening | Stages 14–21 (security, eval, UX, ops, performance) |
| Expansion | Stages 22–30 (tenancy, integrations, adapters, GTM, launch) |

Stages are logical units, not fixed calendar days.

## Quality bar

A change is complete only when implementation (if any), tests, security considerations, and Engineering Bible updates are done.
