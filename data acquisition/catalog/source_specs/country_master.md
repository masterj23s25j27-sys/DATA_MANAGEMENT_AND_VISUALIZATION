# master_country_disease_doctor_supply_joined.csv

Source `data/master_country_disease_doctor_supply_joined.csv`  
SHA-256 `8176f0573901af0eb9fe9848bab8794ad2b3634dbb79a443e0d1e9aeca063447`

One derived region joined to workforce profiles by name. Topic shares and a project-weighted risk score are retained.

- Records accepted: 70
- Fields: 25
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
| Diabetes | Integer | 0 | 31 | 8 to 60 |
| Anxiety | Integer | 0 | 23 | 5 to 84 |
| Depression | Integer | 0 | 16 | 2 to 17 |
| Hypertension | Integer | 0 | 20 | 2 to 28 |
| Asthma | Integer | 0 | 13 | 1 to 15 |
| COPD | Integer | 0 | 11 | 0 to 10 |
| Obesity | Integer | 0 | 14 | 1 to 50 |
| CAD | Integer | 0 | 7 | 0 to 8 |
| Compositional_Row_Sum | Integer | 0 | 1 | 100 to 100 |
| Metabolic_Cluster_Share | Integer | 0 | 28 | 11 to 77 |
| Mental_Health_Cluster_Share | Integer | 0 | 27 | 14 to 87 |
| Respiratory_Cluster_Share | Integer | 0 | 15 | 2 to 18 |
| Physicians_Per_1000_Pop | Number | 0 | 41 | 0.2 to 6.3 |
| Nurses_Per_1000_Pop | Number | 0 | 57 | 0.5 to 18.4 |
| Pharmacists_Per_10000_Pop | Number | 0 | 53 | 0.8 to 19.8 |
| Endocrinologists_Per_100k | Number | 0 | 38 | 0 to 6.8 |
| Psychiatrists_Per_100k | Number | 0 | 60 | 0 to 52 |
| Avg_GP_Wait_Days | Number | 0 | 57 | 2 to 17.5 |
| Medicine_Shortage_Vulnerability_Index | Integer | 0 | 58 | 26 to 94 |
| Out_Of_Pocket_Health_Spend_Pct | Number | 0 | 70 | 7.8 to 73 |
| EHR_Pharmacovigilance_Maturity | Text | 0 | 4 |  |
| Composite_Supply_Clinician_Risk_Score | Number | 0 | 66 | 18.1 to 86.5 |
