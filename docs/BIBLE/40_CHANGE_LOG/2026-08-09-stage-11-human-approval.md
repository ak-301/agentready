# 2026-08-09 — Stage 11 Human Approval

- **Stage:** 11
- **Date:** 2026-08-09
- **Reason:** Implement approval request lifecycle and wire `book_appointment` through real Approval Service

## Changes

- Package `agentready_approval` (store, lifecycle, digest, gateway adapter, audit hook)
- Gateway default Approval = `GatewayApprovalService`; demo adapter creates platform PENDING approvals
- ADR-023; Volume 14 seeded
- Tests: create/approve/reject/cancel/expire, digest mismatch, HTTP prepare→approve→book, audit

## Architecture impact

Approval is a live separate boundary after Policy; DemoApprovalGate no longer the default path

## Security impact

Platform-issued only; pending cannot execute; digest binding enforced; decisions + audit events recorded

## Migration required

None (in-memory)
