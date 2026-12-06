# Autonomy vs Access Levels

Older sketches used risk levels 0–3. Prefer the **four access levels** in [../13_AUTHORIZATION_AND_POLICY/004_Access_Levels.md](../13_AUTHORIZATION_AND_POLICY/004_Access_Levels.md).

| Access level | Autonomy |
|--------------|----------|
| 1 READ | No execution autonomy |
| 2 DISCOVER | No execution autonomy |
| 3 REQUEST/PREPARE | No commit autonomy |
| 4 EXECUTE | Opt-in; often gated by approval |

**Product rule (ADR-012):** AI autonomy is optional. Human approval is first-class.
