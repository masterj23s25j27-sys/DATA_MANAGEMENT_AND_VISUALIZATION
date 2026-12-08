# data_quality_audit_log.csv

Source `data/data_quality_audit_log.csv`  
SHA-256 `1722b56a8948f49fc1b64dfe3f7fdca79be12150538bf523adabe116602e8a52`

One project quality finding with a reported percentage score and explanatory text.

- Records accepted: 6
- Fields: 8
- Source records with width exceptions: 3
- Records repaired in this build: 3
- Blank or `?` cells: 0
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `audit_id`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| audit_id | Identifier | 0 | 6 |  |
| dataset_name | Text | 0 | 6 |  |
| quality_dimension | Text | 0 | 6 |  |
| severity_level | Text | 0 | 3 |  |
| metric_score_pct | Number | 0 | 6 | 64.0 to 94.0 |
| issue_detected_and_evidence | Text | 0 | 6 |  |
| technical_or_analytical_remediation | Text | 0 | 6 |  |
| ethical_and_ai_governance_implication | Text | 0 | 6 |  |
