# Idempotency (AAS v0.1)

## Requirements

1. Level 4 EXECUTE requests that create bookings MUST accept an idempotency key from the client (`Idempotency-Key` header or documented field).
2. Retries with the same key and equivalent payload MUST NOT create duplicate bookings.
3. Retries with the same key and different payload MUST fail with a conflict error.
4. Idempotency scope MUST be per `business_id` (+ action) at minimum.
5. READ/DISCOVER actions SHOULD be naturally idempotent; they MAY omit idempotency keys.
6. `prepare_booking` SHOULD be safe to retry; it MUST NOT finalize bookings. Multiple PENDING approvals MAY exist; implementations SHOULD document cleanup/expiry behavior.
