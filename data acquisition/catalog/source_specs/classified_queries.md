# cleaned_top_searches_categorised.csv

Source `data/cleaned_top_searches_categorised.csv`  
SHA-256 `b3d91693466739afbdf0b50f846e3b52e66dda412bf1cdf39e68f21147ab9909`

One classified query. Intent and language come from project rules.

- Records accepted: 50
- Fields: 6
- Source records with width exceptions: 0
- Records repaired in this build: 0
- Blank or `?` cells: 0
- Exact duplicate accepted records beyond the first: 0
- Candidate key: `query_id`
- Duplicate key records beyond the first: 0
- Records with a blank or `?` key component: 0

Types are inferred from populated CSV values. Identifier fields remain text in the combined export.

| Field | Observed type | Missing | Distinct populated | Observed interval |
| --- | --- | --- | --- | --- |
| query_id | Identifier | 0 | 50 |  |
| query | Text | 0 | 50 |  |
| search_interest | Integer | 0 | 12 | 1 to 100 |
| increase_percent | Integer | 0 | 15 | -80 to 40 |
| clinical_intent_category | Text | 0 | 6 |  |
| detected_language | Text | 0 | 7 |  |
