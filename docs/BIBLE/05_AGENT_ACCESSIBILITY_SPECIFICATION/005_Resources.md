# Resources (AAS v0.1)

## Definition

A **Resource** is a structured entity an agent may read or reference in actions.

## MVP resources

### Service

MUST include: `service_id`, `name`  
SHOULD include: `duration_minutes`, `price`, `currency`

### Slot

MUST include: `slot_id` or unambiguous start/end + service binding, `service_id`, `start`, `end`  
SHOULD include: `availability` status

### Booking

MUST include: `booking_id`, `service_id`, `status`  
SHOULD include: start/end or `slot_id`, opaque `customer_ref` without unnecessary PII

## Requirements

1. Resource identifiers MUST be opaque strings and MUST be interpreted only within the bound `business_id`.
2. Responses MUST minimize PII. Implementations MUST NOT return payment card data, passwords, or government IDs.
3. Cross-tenant resource access MUST fail.
