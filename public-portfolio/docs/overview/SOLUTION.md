# Solution

AgentReady separates the **human website** from an **agent control layer**.

## Capabilities model

Businesses expose selected **capabilities** and **actions** with schemas, risk posture, and access levels (discover / read / request / execute).

## Control pipeline

```text
Authenticate → Authorize grants → Policy decide
  → (Human approval when required) → Execute via adapter → Audit
```

## Adapter boundary

Side effects reach the business system only through a **Business Adapter**, after upstream control checks succeed.

## Demonstration

The first proof uses an appointment-booking workflow on a controlled demo business site — while keeping a normal human booking experience on the human website.
