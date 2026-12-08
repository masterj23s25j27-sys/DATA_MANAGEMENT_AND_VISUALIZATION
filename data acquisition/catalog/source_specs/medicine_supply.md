# medicines_and_supply_chain.csv

Source `data/medicines_and_supply_chain.csv`  
SHA-256 `de3644156647615c6bdcf885f0d9352e6fa0127af245d69b93c9f5ee03ee6ec4`

One curated medicine profile. Cost is GBP per patient per month, lead time is in days and annual prescriptions are in UK millions.

- Records accepted: 18
- Fields: 15
- Source records with width exceptions: 1
- Records repaired in this build: 1
- Blank or `?` cells: 0
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `medicine_id`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| medicine_id | Identifier | 0 | 18 |  |
| medicine_name | Text | 0 | 18 |  |
| brand_examples | Text | 0 | 18 |  |
| disease_target | Text | 0 | 8 |  |
| bnf_atc_code | Text | 0 | 18 |  |
| drug_class | Text | 0 | 17 |  |
| annual_prescriptions_uk_millions | Number | 0 | 18 | 0.6 to 59.6 |
| monthly_cost_gbp_per_patient | Number | 0 | 18 | 1.15 to 92.00 |
| supply_status | Text | 0 | 4 |  |
| shortage_severity_score | Integer | 0 | 18 | 11 to 92 |
| lead_time_days | Integer | 0 | 18 | 16 to 145 |
| api_primary_source_region | Text | 0 | 11 |  |
| shortage_root_cause | Text | 0 | 18 |  |
| alternative_medicine | Text | 0 | 18 |  |
| clinical_monitoring_required | Text | 0 | 18 |  |
