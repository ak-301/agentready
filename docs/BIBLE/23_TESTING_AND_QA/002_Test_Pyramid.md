# 002 Test Pyramid

**Status:** Active (Stage 15 lock — expands during implementation)

```text
                   /\
                  /  \  Eval / experiment trials (Stage 15)
                 /----\
                / E2E  \  Dual-interface + demo agent flows
               /--------\
              / Integr.  \  HTTP Gateway / Auth / Policy / Approval / AE
             /------------\
            /    Unit       \  Domain, lifecycle, grants, validation
           /----------------\
          /   Security       \  Stage 14 attack suite + ongoing
         /--------------------\
```

**Stage 15 addition:** evaluation harness tests (schema, redaction, Arm A/B runners) sit above integration; they must not replace security or unit layers.

**Regression:** Stages 6–15 suites must remain green. Stage 15 initial experiment = pilot/harness validation (n=1); not a performance benchmark suite.

See `001_Strategy.md` and ADR-027.
