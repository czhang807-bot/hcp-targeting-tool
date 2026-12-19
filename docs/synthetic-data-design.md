# Synthetic Data Design

## 1. Overview

The project simulates an open healthcare claims environment
to support commercial opportunity assessment and HCP targeting
for a fictional cardiology therapy.

## 2. Data Scope

- 500 healthcare providers
- 25,000 synthetic patients
- Data and analysis period: January 1, 2024 through December 31, 2025 (24 months)
- One prevalent cohort with annual and combined reporting
- Fixed random seed: 42

## 3. Source Tables

### hcp

Grain: One row per individual healthcare provider.

- hcp_id
- specialty
- state
- zip_code
- provider_type

### patient

Grain: One row per patient.

- patient_id
- birth_year
- sex
- state
- zip3

### medical_claim

Grain: One row per medical claim.

- claim_id
- patient_id
- service_date
- rendering_hcp_id
- referring_hcp_id
- claim_type
- place_of_service

### diagnosis_event

Grain: One row per diagnosis recorded on a medical claim.

- diagnosis_event_id
- claim_id
- diagnosis_code
- diagnosis_code_type

### procedure_event

Grain: One row per procedure line on a medical claim.

- procedure_event_id
- claim_id
- procedure_code
- procedure_code_type
- units

### pharmacy_transaction

Grain: One row per pharmacy transaction.

- transaction_id
- fill_attempt_id
- patient_id
- prescriber_id
- service_date
- drug_code
- therapy_class
- days_supply
- quantity
- transaction_status
- transaction_timestamp

## 4. Derived Tables

### attribution

Grain: One row per attributed patient per analysis period.

- patient_id
- attributed_hcp_id
- analysis_year (2024 or 2025, null for the combined period)
- attribution_reason
- unique_interaction_dates
- most_recent_interaction

## 5. Initial Business Rules

### Patient eligibility

Apply these rules once across the full two-year period.

- Require age 18 or older as of December 31, 2025 (2025 minus birth year).
- Require HFrEF codes from `config/diseases/hfref/diagnosis.json` on
  at least two distinct service dates at least 30 days apart.
  Count all diagnosis positions, including claims with diagnostic
  procedures. Multiple codes on the same date count as one date.
- Require at least 12 calendar months between the first and last
  medical claims for any condition within the study period.

### Reporting periods

- Count each eligible patient once in the combined cohort.
- For annual volume, require at least one qualifying HFrEF diagnosis
  in the reporting year. A patient can qualify for both years.
  A 2025 diagnosis can retrospectively confirm a 2024 diagnosis.
- For Rx metrics only, require at least one pharmacy transaction in
  the reporting period. Any status counts toward activity, including
  rejections and reversals. Apply the paid-fill rules below to measure treatment.

### Treatment identification

- Resolve each fill attempt to its final transaction.
- Retain paid prescriptions for treatment identification.
- Exclude rejected and reversed prescriptions from treatment.
- Deduplicate completed fills by patient, drug and service date.

### HCP attribution

For each reporting period, assign each eligible patient to one primary decision maker
using the following hierarchy:

1. Relevant specialty priority
2. Highest number of unique disease-related interaction dates
3. Most recent disease-related interaction
4. Lowest synthetic HCP ID as a deterministic tie-breaker

### Data limitations

- Open claims simulate incomplete healthcare activity capture.
- Absence of observed treatment does not establish
  that a patient is untreated.
- Attribution is a proxy for physician involvement.
- All eligibility rules are illustrative and configurable.

## 6. Data Governance

All records are synthetically generated.
No real patient information, proprietary claims records,
or client-specific information is included.
