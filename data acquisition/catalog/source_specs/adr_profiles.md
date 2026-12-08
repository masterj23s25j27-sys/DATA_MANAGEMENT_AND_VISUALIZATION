# long_term_side_effects_pharmacovigilance.csv

Source `data/long_term_side_effects_pharmacovigilance.csv`  
SHA-256 `80cb0adc3d76b706b13ce46c69a4582d290fee9c0b32a6efaf8846ab452bc812`

One curated adverse-reaction profile. Horizon values are supplied percentages. Reports are counts and hospitalisation is per 10,000 patient-years.

- Records accepted: 20
- Fields: 16
- Source records with width exceptions: 0
- Records repaired in this build: 0
- Blank or `?` cells: 0
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `adr_id`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| adr_id | Identifier | 0 | 20 |  |
| medicine_id | Identifier | 0 | 18 |  |
| medicine_name | Text | 0 | 18 |  |
| disease_target | Text | 0 | 8 |  |
| primary_side_effect_long_run | Text | 0 | 20 |  |
| affected_organ_system | Text | 0 | 18 |  |
| onset_horizon | Text | 0 | 8 |  |
| incidence_1yr_pct | Number | 0 | 20 | 0.05 to 9.5 |
| incidence_3yr_pct | Number | 0 | 20 | 0.18 to 19.2 |
| incidence_5_to_10yr_pct | Number | 0 | 20 | 0.65 to 28.5 |
| severity_classification | Text | 0 | 10 |  |
| faers_mhra_reports_count | Integer | 0 | 20 | 9420 to 68400 |
| hospitalisation_per_10k_patient_yrs | Number | 0 | 20 | 6.1 to 64.0 |
| discontinuation_rate_pct | Number | 0 | 20 | 4.2 to 38.0 |
| biological_mechanism | Text | 0 | 20 |  |
| mitigation_and_clinical_action | Text | 0 | 20 |  |
