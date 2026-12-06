# Stage 2 PRD Checklist

**Status:** Satisfied by Stage 2 documents (`001`–`006`).

## Functional requirements — covered in PRD §6

- [x] Agent discovery  
- [x] Capability discovery  
- [x] Structured data  
- [x] Action requests  
- [x] Authentication  
- [x] Authorization  
- [x] Policy evaluation  
- [x] Human approval  
- [x] Action execution  
- [x] Audit logging  
- [x] Error handling  

## Non-functional requirements — covered in `006_Non_Functional_Requirements.md`

- [x] Security, reliability, observability, performance, privacy  
- [x] Human UX preservation, backward compatibility, fail-safe  

## MVP behavior constraints (ADR-007 + ADR-012)

- [x] READ/DISCOVER services + availability  
- [x] REQUEST prepare booking  
- [x] APPROVAL required before book (default)  
- [x] EXECUTE book only  
- [x] DENY payments / account / sensitive / high-risk  
