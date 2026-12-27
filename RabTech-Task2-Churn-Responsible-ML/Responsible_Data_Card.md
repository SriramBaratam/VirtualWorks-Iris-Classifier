# Responsible Data Card — Customer Churn Training Data

## Identity and intended use
- File: `customer-churn-training.csv`
- Size: 12 rows × 7 columns
- Target: `churned` (1 = churned, 0 = retained)
- Intended use: educational demonstration of problem framing and a baseline classification workflow.
- Not approved for production churn scoring or automated adverse decisions.

## Provenance
The CSV was supplied in RabTech Academy Task 2 materials. The file does not document original data owner, collection method/date, sampling frame, consent status, or whether records are synthetic or anonymised. Confirm these details with the provider before any real-world use.

## Fields
| Field | Type | Purpose / note |
|---|---|---|
| customer_id | string | Identifier; exclude from model |
| tenure_months | integer | Tenure; reference date undefined |
| support_tickets | integer | Support activity; observation window undefined |
| monthly_spend_inr | integer | Spend; currency inferred from field name |
| last_login_days | integer | Login recency; reference date undefined |
| plan_type | category | Basic, Standard, Pro |
| churned | binary | Outcome; label horizon undefined |

## Quality and limitations
- 12 records; not representative and insufficient for reliable evaluation.
- 5 churned and 7 retained; sample class balance may not reflect population.
- No missing values or duplicate rows in this file.
- No timestamps: chronology and feature/label leakage cannot be assessed.
- No documented target definition, sampling, provenance or label-generation process.
- Too few records for meaningful subgroup fairness analysis.

## Privacy, consent and sensitive data
No explicit names, emails, phone numbers or sensitive demographic fields appear. However, `customer_id` may be linkable to people in the source system. Consent/lawful basis, retention policy, access controls and de-identification method are undocumented.

## Risks and controls
1. False negatives: assess recall on a larger time-based test set; keep human triage.
2. False positives: respectful, low-impact outreach; threshold review and opt-out.
3. Leakage: define snapshot time and future outcome window; audit feature timestamps.
4. Privacy/linkability: restrict access, minimise fields, use approved pseudonymisation.
5. Sampling bias: obtain representative data and document sampling.
6. Automation harm: prohibit automated adverse action and require human review.

## Approval
**Educational use only — not approved for production deployment.**