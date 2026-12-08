# Acquisition quality and reconciliation

The combined release contains **123,190 accepted records from 13 tables**. The verification script checks each record ID, source-file value, source ordinal and key. It compares the JSON payload with the corresponding validated CSV record and confirms that source and combined row counts agree.

The release preserves each accepted source record. Duplicate source keys and rows are reported. Blank strings and literal question marks count as missing for these profiles. A field may use other codes. The historical encounter lab fields, for example, also use literal None.

## Combined input checks

| Table | Rows | Fields | Blank or ? | Exact duplicates | Duplicate key rows | Rows with missing key fields | Width repairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| regional_search_mix | 70 | 9 | 0 | 0 | 0 | 0 | 0 |
| classified_queries | 50 | 6 | 0 | 0 | 0 | 0 | 0 |
| legacy_audit | 6 | 8 | 0 | 0 | 0 | 0 | 3 |
| workforce_profiles | 70 | 12 | 0 | 0 | 0 | 0 | 0 |
| adr_profiles | 20 | 16 | 0 | 0 | 0 | 0 | 0 |
| country_master | 70 | 25 | 0 | 0 | 0 | 0 | 0 |
| medicine_supply | 18 | 15 | 0 | 0 | 0 | 0 | 1 |
| related_queries | 50 | 3 | 0 | 0 | 0 | 0 | 0 |
| england_monthly | 61 | 9 | 0 | 0 | 0 | 0 | 0 |
| worldwide_daily | 90 | 9 | 0 | 0 | 0 | 0 | 0 |
| hospital_encounters | 101766 | 50 | 192849 | 0 | 0 | 0 | 0 |
| who_doctor_density | 3693 | 9 | 3715 | 0 | 0 | 3693 | 0 |
| wdi_diabetes | 17226 | 12 | 51161 | 0 | 0 | 0 | 0 |

## Repairs and relationship coverage

Four known unquoted-comma records were reconstructed using the project’s documented field boundaries. See [the original fragments and resolutions](csv_width_exceptions.csv). The validated files are the source of comparison for those two tables. Every other combined payload is verified against the archived original extract.

## Date and external coverage checks

| Extract | Observation labels | Coverage finding |
| --- | --- | --- |
| England Google Trends | 2021-11-01 to 2026-11-01 | 61 monthly records |
| Worldwide Google Trends | 2026-08-17 to 2026-11-14 | 90 daily records |
| WHO HWF_0001 | 1990 to 2024 | 3,693 populated numeric observations. The occupation dimension is blank throughout this snapshot and the country-year pair is unique. |
| World Bank WDI | 1960 to 2025 | Year labels span the entire extract, including missing estimates. There are 517 populated values and 2,904 aggregate rows among the 17,226 records. |

## Reconciled join counts

| Relationship | Distinct left keys | Matched | Unmatched |
| --- | --- | --- | --- |
| Regional names to workforce names | 70 | 70 | 0 |
| Regional names to country master | 70 | 70 | 0 |
| Country master codes to non-aggregate WDI with values | 70 | 68 | 2 |
| Country master codes to WHO density with numeric values | 70 | 67 | 3 |
| ADR medicine identifiers to accepted medicine profiles | 18 | 18 | 0 |
| Raw query text to classified query text | 50 | 50 | 0 |

## Interpretation

- England and worldwide search extracts have separate periods and normalization. Regions’ topic shares are compositional.
- Compare WHO and WDI only after aligning country coding, retaining observation year and applying explicit denominator conversion. Exclude World Bank aggregates from country comparisons.
- The curated medicine and safety records carry project values. Independent source provenance and time coverage determine whether they are usable in an operational review.
- Historical US encounter rows are at encounter grain and cannot be keyed to country aggregates.
- The join checks describe compatible keys in the snapshot. A match alone does not validate a source claim.
