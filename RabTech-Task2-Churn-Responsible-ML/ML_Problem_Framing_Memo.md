# ML Problem-Framing Memo — Customer Churn

**Prepared by:** Sriram Baratam | **Task:** RabTech Academy Task 02

## Decision
Help a customer-success team decide which existing customers may benefit from a voluntary retention check-in. This is decision support only; it must not automatically restrict services, change prices, or make adverse decisions.

## Target and unit
Predict `churned` (1 = churned, 0 = retained). Unit of observation: one customer record. The supplied file does not define the outcome period. A real study must define a snapshot date and a future churn window (for example, the next 30 days).

## Features
`tenure_months`, `support_tickets`, `monthly_spend_inr`, `last_login_days`, and `plan_type`. Exclude `customer_id` because it is an identifier.

## Data summary
The supplied CSV contains 12 records and 7 columns: 5 churned and 7 retained. No missing values or duplicate rows were found. This is far too small for reliable generalisation or operational conclusions.

## Non-ML baseline
Use an agreed transparent customer-success rule or human triage process. A majority-class DummyClassifier may be used as a technical benchmark, not as a proposed business policy.

## Evaluation
For a larger dataset, use time-based train/validation/test splits. Report churn-class precision, recall, F1, confusion matrix and calibration. Select thresholds with stakeholders based on the costs of missed churn and unnecessary contact. Do not rely on accuracy alone.

## Human oversight and fallback
A score may only prompt a human-reviewed, supportive contact. If the model is unavailable, poorly calibrated, or outside its validated data range, fall back to the documented human/business-rule process.

## Recommendation
Do not deploy a predictive model from this 12-row file. Obtain a larger, representative, timestamped dataset with documented provenance and a precise churn horizon, then perform leakage checks, time-based validation and fairness review.