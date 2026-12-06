# Non-Functional Requirements — MVP

No fabricated numeric SLOs. Where targets are needed later, mark **TBD** and set in Stage 21/25 with measurement.

---

## NFR-Security

- Agents untrusted; server-side policy only (ADR-012)
- Fail closed on authz uncertainty
- Secrets not in repo; credential rotation design in Stage 9
- Threats in Volume 15 addressed by tests in Stage 14
- TLS for non-local deployments (Stage 20)

## NFR-Reliability

- Idempotent EXECUTE
- Approval state machine prevents unsafe reuse
- Adapter timeouts produce structured errors, not hangs (timeouts TBD Stage 8/21)

## NFR-Observability

- Correlation / request / action IDs
- Audit events for policy, approval, execute
- Metrics hooks for allow/deny/approval/execute counts (Stage 19)

## NFR-Performance

- Human site: no meaningful regression vs baseline (measured Stage 16; budget TBD)
- Agent API: optimize for correctness first; load targets TBD Stage 21

## NFR-Privacy

- Minimize PII in approval UI/logs
- No payment card / SSN / medical data in MVP surfaces
- Redact secrets from audit payloads

## NFR-Human UX preservation

- Additive agent interface only
- No required visual redesign of human site
- SEO/crawl posture preserved as design intent (checks Stage 16)

## NFR-Backward compatibility

- Versioned actions/schemas (AAS versioning)
- Additive capability changes preferred

## NFR-Fail-safe

- AgentReady outage must not take down human website
- No hard runtime dependency from human page render path to AgentReady for core content

## NFR-Compliance

- No PCI/HIPAA/GDPR certification claims in MVP
- Design so future compliance work is possible (data minimization, audit)

---

## Stage 2 security review note

This stage is requirements-only. Security content reviewed against ADR-012 and Trust Model; no runtime attack surface added.
