# Risk Register — Customer Churn Baseline

| ID | Risk | Likelihood | Impact | Control |
|---|---|---|---|---|
| R1 | Only 12 rows; unreliable learning/evaluation | High | High | Do not deploy; obtain representative data |
| R2 | No timestamps or outcome horizon; possible leakage | High | High | Define snapshot and future churn window; audit feature timing |
| R3 | Unknown provenance and consent/lawful basis | Medium | High | Obtain provider documentation and approval |
| R4 | False negatives miss customers needing support | Medium | Medium | Human triage; evaluate recall on robust holdout |
| R5 | False positives create unnecessary outreach | Medium | Low/Medium | Respectful contact policy; threshold review; opt-out |
| R6 | Customer ID may be linkable to people | Medium | High | Restrict access; minimise and pseudonymise data |
| R7 | Score used for adverse automated decisions | Medium | High | Prohibit automated adverse action; require human oversight |
| R8 | Behaviour drift reduces future performance | Unknown | Medium/High | Monitor drift and metrics; review before retraining |
| R9 | Tiny test split makes metrics unstable | High | High | Label results exploratory; collect more data |

## Go / no-go
**NO-GO for production.** Educational baseline only until dataset size, provenance, chronology, target definition and evaluation are addressed.