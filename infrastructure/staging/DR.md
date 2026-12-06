# Disaster recovery notes (Stage 20)

Current demo stores are **in-memory**. DR posture:

1. Rebuild from git + `pip install -e .`
2. Re-provision demo pair / seed domain
3. No durable backup restore until Postgres lands

Rollback: redeploy previous git SHA via compose rebuild.

ASSUMPTION: durable backups require Stage 20+/27 Postgres work beyond demo.
