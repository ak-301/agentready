# Tech Stack (Public)

| Layer | Technology | Notes |
|-------|------------|-------|
| Language | Python 3.11+ | Present |
| Web framework | FastAPI | Present |
| API style | REST | First AAS transport binding |
| Validation | Pydantic, JSON Schema | Present |
| Architecture | Modular monolith | Present (module boundaries) |
| Tests | pytest | Present — **99 passed** (verified) |
| Datastore | In-memory for current demo | PostgreSQL + Alembic are **design decisions** (documented ADRs); not claimed as live wired production persistence here |

Only list technologies that are actually used or clearly labeled as designed/planned.
