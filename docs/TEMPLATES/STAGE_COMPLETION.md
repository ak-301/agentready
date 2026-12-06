# Stage Completion Record Template

Copy to `docs/STAGES/completions/STAGE_XX_COMPLETION.md` (create folder if needed) **and** summarize into CURRENT_STATE + change log.

```markdown
# Stage Completion Record

## Stage

Stage XX — Title

## Date

YYYY-MM-DD

## Objective

...

## Implemented

- ...

## Architecture Changes

- ...

## API Changes

- ...

## Database Changes

- ...

## Security Changes

- ...

## Tests

- Unit:
- Integration:
- E2E:
- Security:
- Performance:
- Evaluation:

## Performance Notes

...

## Known Limitations

...

## Open Questions

...

## Decisions Made

- ADR-XXX

## Future Work

...

## Files Changed

...

## Bible Volumes Updated

- V0X
- V0Y

## Completeness Checklist

[ ] Code implemented (if applicable)
[ ] Tests written (if applicable)
[ ] Tests passed
[ ] Integration tests passed where applicable
[ ] Security reviewed
[ ] Performance considered
[ ] API documentation updated
[ ] Architecture documentation updated
[ ] Data documentation updated
[ ] Bible updated
[ ] Decision log updated
[ ] Change log updated
[ ] Known limitations recorded
[ ] TODOs recorded
[ ] Open questions recorded
[ ] CURRENT_STATE.md updated
[ ] Repository clean/understood
[ ] Stage completion report generated

## Artifact Visibility (required Stage 13+)

### PUBLIC ARTIFACTS

- ...

### PRIVATE ARTIFACTS

- ...

### INTERNAL ARTIFACTS

- ...

### SECRETS CHECK

- Date:
- Outcome: PASS | FAIL | PASS_WITH_NOTES
- Notes:

### PUBLICATION RECOMMENDATION

HOLD | UPDATE_PUBLIC_DOCS | PUBLISH_SUBSET | DO_NOT_PUBLISH_CODE

See `docs/BIBLE/00_GOVERNANCE/STAGE_PUBLICATION_POLICY.md` and `PUBLIC_RELEASE_CHECKLIST.md`.

## Status

COMPLETE | BLOCKED | PARTIAL

## Stop Line

Stage XX COMPLETE. Awaiting review before Stage XX+1.
```
