# doctors_workforce_and_clinical_burden.csv

Source `data/doctors_workforce_and_clinical_burden.csv`  
SHA-256 `59e8a2f1c0d956f88d4f8e3f00bed223aaaf0d98fd26108a78354995f440fc6c`

One curated country profile. Staff densities use the denominators in field names. GP wait is in days.

- Records accepted: 70
- Fields: 12
- Source records with width exceptions: 0
- Records repaired in this build: 0
- Blank or `?` cells: 0
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `Region`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| Region | Identifier | 0 | 70 |  |
| ISO_Code | Identifier | 0 | 70 |  |
| Income_Group | Text | 0 | 4 |  |
| Physicians_Per_1000_Pop | Number | 0 | 41 | 0.2 to 6.3 |
| Nurses_Per_1000_Pop | Number | 0 | 57 | 0.5 to 18.4 |
| Pharmacists_Per_10000_Pop | Number | 0 | 53 | 0.8 to 19.8 |
| Endocrinologists_Per_100k | Number | 0 | 38 | 0.0 to 6.8 |
| Psychiatrists_Per_100k | Number | 0 | 60 | 0.0 to 52.0 |
| Avg_GP_Wait_Days | Number | 0 | 57 | 2.0 to 17.5 |
| Medicine_Shortage_Vulnerability_Index | Integer | 0 | 58 | 26 to 94 |
| Out_Of_Pocket_Health_Spend_Pct | Number | 0 | 70 | 7.8 to 73.0 |
| EHR_Pharmacovigilance_Maturity | Text | 0 | 4 |  |
