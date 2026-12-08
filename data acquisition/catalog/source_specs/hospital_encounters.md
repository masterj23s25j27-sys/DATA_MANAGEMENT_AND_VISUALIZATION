# diabetic_data.csv

Source `.data_sources_repo/kaggle/diabetes_130_us_hospitals/diabetic_data.csv`  
SHA-256 `0689e7ec031237dc63031b938805c48377748761a3b26acab621567afa24df97`

One historical US inpatient encounter, 1999–2008. Encounter and patient identifiers are labels. Age is banded, time_in_hospital is in days and readmitted is a categorical outcome.

- Records accepted: 101,766
- Fields: 50
- Source records with width exceptions: 0
- Records repaired in this build: 0
- Blank or `?` cells: 192,849
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `encounter_id`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| encounter_id | Identifier | 0 | 101766 |  |
| patient_nbr | Identifier | 0 | 71518 |  |
| race | Text | 2273 | 5 |  |
| gender | Text | 0 | 3 |  |
| age | Text | 0 | 10 |  |
| weight | Text | 98569 | 9 |  |
| admission_type_id | Integer | 0 | 8 | 1 to 8 |
| discharge_disposition_id | Integer | 0 | 26 | 1 to 28 |
| admission_source_id | Integer | 0 | 17 | 1 to 25 |
| time_in_hospital | Integer | 0 | 14 | 1 to 14 |
| payer_code | Text | 40256 | 17 |  |
| medical_specialty | Text | 49949 | 72 |  |
| num_lab_procedures | Integer | 0 | 118 | 1 to 132 |
| num_procedures | Integer | 0 | 7 | 0 to 6 |
| num_medications | Integer | 0 | 75 | 1 to 81 |
| number_outpatient | Integer | 0 | 39 | 0 to 42 |
| number_emergency | Integer | 0 | 33 | 0 to 76 |
| number_inpatient | Integer | 0 | 21 | 0 to 21 |
| diag_1 | Text | 21 | 716 |  |
| diag_2 | Text | 358 | 748 |  |
| diag_3 | Text | 1423 | 789 |  |
| number_diagnoses | Integer | 0 | 16 | 1 to 16 |
| max_glu_serum | Text | 0 | 4 |  |
| A1Cresult | Text | 0 | 4 |  |
| metformin | Text | 0 | 4 |  |
| repaglinide | Text | 0 | 4 |  |
| nateglinide | Text | 0 | 4 |  |
| chlorpropamide | Text | 0 | 4 |  |
| glimepiride | Text | 0 | 4 |  |
| acetohexamide | Text | 0 | 2 |  |
| glipizide | Text | 0 | 4 |  |
| glyburide | Text | 0 | 4 |  |
| tolbutamide | Text | 0 | 2 |  |
| pioglitazone | Text | 0 | 4 |  |
| rosiglitazone | Text | 0 | 4 |  |
| acarbose | Text | 0 | 4 |  |
| miglitol | Text | 0 | 4 |  |
| troglitazone | Text | 0 | 2 |  |
| tolazamide | Text | 0 | 3 |  |
| examide | Text | 0 | 1 |  |
| citoglipton | Text | 0 | 1 |  |
| insulin | Text | 0 | 4 |  |
| glyburide-metformin | Text | 0 | 4 |  |
| glipizide-metformin | Text | 0 | 2 |  |
| glimepiride-pioglitazone | Text | 0 | 2 |  |
| metformin-rosiglitazone | Text | 0 | 2 |  |
| metformin-pioglitazone | Text | 0 | 2 |  |
| change | Text | 0 | 2 |  |
| diabetesMed | Text | 0 | 2 |  |
| readmitted | Text | 0 | 3 |  |
