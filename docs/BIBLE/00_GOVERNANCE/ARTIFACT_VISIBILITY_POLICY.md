# Artifact Visibility Policy

**Status:** Active  
**Date:** 2026-08-09 (aligned to single-project access model)  
**Applies to:** All AgentReady artifacts  
**Classification:** INTERNAL (rules may be summarized PUBLIC)

## Purpose

AgentReady is **one project**. Classification controls **who may see what**, across:

1. **Private source of truth** — complete implementation + Bible  
2. **Public GitHub representation** (`ak-301/agentready`) — public-safe engineering view  
3. **Public application surface** — unauthenticated product/info pages (future/site)  
4. **Private application surface** — authenticated founder/internal area (future)

This is **not** a split into two products.

## Classifications (exactly one)

| Label | Meaning |
|-------|---------|
| **PUBLIC** | Safe for public GitHub and unauthenticated public product surface |
| **PRIVATE** | Sensitive implementation/IP and/or authenticated product material only |
| **INTERNAL** | Founder/development material not for public distribution |

**Secrets** are never committed as plaintext. Use gitignored `.env` / secret managers only.

## Default PUBLIC

- Problem / solution / product vision (high level)  
- Architecture overview & public-safe diagrams  
- AAS v0.1 conceptual overview (project specification — not industry standard)  
- Security principles & high-level trust model  
- Controlled demo description (human vs agent; booking = demo workflow)  
- Technology stack actually present; testing overview; verified test counts  
- High-level roadmap; resume-oriented summary; public-safe screenshots  

## Default PRIVATE

- Full control-plane implementation  
- Security-sensitive AuthN/AuthZ/Policy/Approval internals  
- Proprietary adapters; unreleased WordPress work  
- Credentials, keys, deployment secrets  
- Authenticated private application content (when built)  

## Default INTERNAL

- Full Founder & Engineering Bible depth  
- Competitive research, pitch/fundraising, unreleased commercial strategy  
- Detailed internal threat models beyond public principles  
- Stage workbooks / development notes not intended for recruiters  

## Publication

- Do **not** auto-push to public GitHub  
- Use [PUBLIC_RELEASE_CHECKLIST.md](./PUBLIC_RELEASE_CHECKLIST.md)  
- Manifest: [VISIBILITY_MANIFEST.md](./VISIBILITY_MANIFEST.md)  
- Access model: [PRODUCT_ACCESS_MODEL.md](./PRODUCT_ACCESS_MODEL.md)  

## Stage 13+

Every stage completion MUST include PUBLIC / PRIVATE / INTERNAL artifacts, SECRETS CHECK, and PUBLICATION RECOMMENDATION.
