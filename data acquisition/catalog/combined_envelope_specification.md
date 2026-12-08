# Combined dataset specification

The UTF-8 gzip-compressed CSV holds **123,190 records** from **13 tables**. Each row preserves one record at the contributing table’s grain. Compare or join records within compatible scopes. Raw API JSON, archived duplicates, report tables and earlier derived unions are available in the dataset inventory.

| Field | Type and meaning |
| --- | --- |
| record_id | Text. Table name and one-based source record ordinal, unique in this snapshot. |
| table_name | Text. Logical source and payload schema. |
| source_file | Text. Packaged file path relative to analytics. |
| source_row | Integer. One-based CSV record ordinal excluding the header. Gaps indicate quarantined records. |
| source_key_json | JSON object. Original candidate key field names and values. Source keys can repeat or be missing. |
| payload_json | JSON object. Accepted source fields as strings, including blanks and literal ? markers. See the quality report for repaired field boundaries. |

| Source table | Accepted records | Packaged source |
| --- | --- | --- |
| regional_search_mix | 70 | dataset/files/by_region_Worldwide_20260814-1725_20261114-1725.csv |
| classified_queries | 50 | dataset/files/data/cleaned_top_searches_categorised.csv |
| legacy_audit | 6 | dataset/files/data/data_quality_audit_log.csv |
| workforce_profiles | 70 | dataset/files/data/doctors_workforce_and_clinical_burden.csv |
| adr_profiles | 20 | dataset/files/data/long_term_side_effects_pharmacovigilance.csv |
| country_master | 70 | dataset/files/data/master_country_disease_doctor_supply_joined.csv |
| medicine_supply | 18 | dataset/files/data/medicines_and_supply_chain.csv |
| related_queries | 50 | dataset/files/searched_with_top-searches_queries_Worldwide_20260814-1725_20261114-1725.csv |
| england_monthly | 61 | dataset/files/time_series_GB-ENG_20211114-1716_20261114-1716.csv |
| worldwide_daily | 90 | dataset/files/time_series_Worldwide_20260814-1725_20261114-1725.csv |
| hospital_encounters | 101766 | dataset/files/.data_sources_repo/kaggle/diabetes_130_us_hospitals/diabetic_data.csv |
| who_doctor_density | 3693 | dataset/files/.data_sources_repo/open_sources/who_medical_doctors_per_10000.csv |
| wdi_diabetes | 17226 | dataset/files/.data_sources_repo/open_sources/world_bank_diabetes_prevalence.csv |

Use the country master or the archived country enrichment for country-level analysis. Historical US hospital encounters remain a distinct grain. Reference profiles and their derived master overlap. Use table_name when counting entities or observations.

