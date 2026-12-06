# Public Release Checklist

**Status:** Active  
**Use before:** Publishing or updating `ak-301/agentready` or any public AgentReady surface  
**Classification:** INTERNAL

## Before any public push

### A. Authorization

- [ ] Human explicitly approved **this** content set  
- [ ] Confirm target is public representation of **AgentReady** (same project — not a second product)  
- [ ] Confirm complete SoT is **not** being pushed wholesale  
- [ ] No force-push; no automatic visibility flips  

### B. Identity & claims

- [ ] Personal Engineering & Research Project (startup potential OK; no fake company/funding claims)  
- [ ] AAS = project specification, not industry standard  
- [ ] Booking = demonstration workflow, not the product  

### C. Content

- [ ] Matches [VISIBILITY_MANIFEST.md](./VISIBILITY_MANIFEST.md) PUBLIC rows only  
- [ ] No full Bible / competitive / pitch dump  
- [ ] No PRIVATE implementation by default  
- [ ] No fake source to look complete  
- [ ] Tech/stack and test counts verified  

### D. Secrets

- [ ] Secrets scan current  
- [ ] No credentials, keys, real `.env`  
- [ ] Private app data not on public endpoints  

### E. License

- [ ] Human reviewed [LICENSE_RECOMMENDATION.md](./LICENSE_RECOMMENDATION.md)  

### F. Gate

- [ ] PUBLICATION RECOMMENDATION: HOLD | UPDATE_PUBLIC_DOCS | PUBLISH_SUBSET | DO_NOT_PUBLISH_CODE  

**Default if unsure:** HOLD.
