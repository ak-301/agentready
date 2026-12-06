# Stage Publication Policy (Stage 13+)

**Status:** Active  
**Classification:** INTERNAL

## Rule

From Stage 13 onward, every stage completion record MUST include:

### PUBLIC ARTIFACTS
List portfolio-safe items (docs, diagrams, verified claims) suitable for `public-portfolio/` after checklist review.

### PRIVATE ARTIFACTS
List implementation, tests, and sensitive material that remain in the private SoT only.

### INTERNAL ARTIFACTS
List Bible updates, research, strategy, and detailed ADRs not for public distribution.

### SECRETS CHECK
Confirm scan / `.gitignore` / no committed secrets. Record date and outcome.

### PUBLICATION RECOMMENDATION
One of:

- **HOLD** — do not update public portfolio  
- **UPDATE_PUBLIC_DOCS** — narrative/diagrams only  
- **PUBLISH_SUBSET** — explicitly listed files only  
- **DO_NOT_PUBLISH_CODE** — default for implementation stages  

Never automatically push private implementation to a public remote.

## Template addition

See `docs/TEMPLATES/STAGE_COMPLETION.md` § Artifact Visibility.
