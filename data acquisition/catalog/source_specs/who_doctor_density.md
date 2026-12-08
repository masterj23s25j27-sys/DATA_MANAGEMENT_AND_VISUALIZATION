# who_medical_doctors_per_10000.csv

Source `.data_sources_repo/open_sources/who_medical_doctors_per_10000.csv`  
SHA-256 `5473d059c039c125728b19b00190b85e276c41f020f44dc8112d9238eca663d2`

One WHO GHO HWF_0001 observation. Medical doctors per 10,000 population. Country, year and occupation disaggregate the series.

- Records accepted: 3,693
- Fields: 9
- Source records with width exceptions: 0
- Records repaired in this build: 0
- Blank or `?` cells: 3,715
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `country_code, year, occupation_dimension`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 3,693

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| country_code | Identifier | 0 | 205 |  |
| country_group | Text | 11 | 6 |  |
| year | Integer | 0 | 35 | 1990 to 2024 |
| indicator_code | Text | 0 | 1 |  |
| occupation_dimension | Unavailable | 3693 | 0 |  |
| value | Number | 0 | 2465 | 0.13 to 95.42 |
| value_numeric | Number | 0 | 2465 | 0.13 to 95.42 |
| source_comment | Text | 11 | 1 |  |
| source_record_date | Date or timestamp | 0 | 2 | 2026-01-23T13:29:16.4+01:00 to 2026-03-11T08:54:21.983+01:00 |
