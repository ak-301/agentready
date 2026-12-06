# Secrets handling (Stage 20)

- Never commit `.env` or private keys
- Use environment variables for tokens in staging
- Rotate demo agent credentials via Auth store APIs
- Public GitHub must not receive private SoT secrets

ASSUMPTION: production secret manager (Vault/ASM) deferred until real hosting.
