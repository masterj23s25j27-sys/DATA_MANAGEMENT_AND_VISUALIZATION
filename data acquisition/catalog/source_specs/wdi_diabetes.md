# world_bank_diabetes_prevalence.csv

Source `.data_sources_repo/open_sources/world_bank_diabetes_prevalence.csv`  
SHA-256 `8b511c54abd73a6b63911f7038c326104c96e460b4926cb5a10a9e9106c7d330`

One economy or aggregate by year. WDI SH.STA.DIAB.ZS is modeled diabetes prevalence (%) among ages 20–79.

- Records accepted: 17,226
- Fields: 12
- Source records with width exceptions: 0
- Records repaired in this build: 0
- Blank or `?` cells: 51,161
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `iso3, year`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| iso3 | Identifier | 0 | 261 |  |
| country | Text | 0 | 261 |  |
| year | Integer | 0 | 66 | 1960 to 2025 |
| indicator_code | Text | 0 | 1 |  |
| indicator | Text | 0 | 1 |  |
| value | Number | 16709 | 237 | 0 to 31.4 |
| unit | Unavailable | 17226 | 0 |  |
| obs_status | Unavailable | 17226 | 0 |  |
| region_code | Text | 0 | 8 |  |
| region | Text | 0 | 8 |  |
| income_level | Text | 0 | 5 |  |
| is_aggregate | Text | 0 | 2 |  |
