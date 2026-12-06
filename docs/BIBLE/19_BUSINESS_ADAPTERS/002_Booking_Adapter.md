# Booking Adapter (Demo)

**Status:** Stage 12

Maps AAS demonstration actions to `DemoDomainStore`:

| Action | Adapter behavior |
|--------|------------------|
| `list_services` / `search_services` / `get_service` | Domain reads |
| `check_availability` | Domain slots |
| `prepare_booking` | Platform Approval PENDING + domain mirror |
| `book_appointment` | After approval validate → domain commit |

## Human cancel

Human site can cancel bookings via domain `cancel_booking`.  
**Agent `cancel_appointment` is not registered** in Stage 12 (deferred; would need policy/approval design).

## Not salon-core

Service names are demo copy. Control-plane packages remain generic.
