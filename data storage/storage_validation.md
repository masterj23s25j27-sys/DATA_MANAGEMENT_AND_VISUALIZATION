# Storage validation

The published backup was restored into a new SQLite file and independently queried. The combined CSV SHA-256 is `3af97e9a49b43012741e2b53021327b5183cb0f23318ee0cf2a0ca6a48f5d18a`. The source CSV contains 156,684,263 bytes. The restored database contains 28,676,096 bytes.

| Verification | Observed result |
| --- | --- |
| Combined envelope and validated acquisition source comparison | 123,190 source payloads matched during build |
| Stored values after declared conversions | 123,190 typed SQLite rows matched the combined CSV after restore |
| Database integrity and foreign keys | SQLite integrity check returned ok and the foreign-key check returned no violations |
| Backup and restore | Compressed and restored SHA-256 matched. A fresh restore passed the database checks. |
| Persisted audit checks | 17 passed |
| Medicine to reaction | 20 reaction profiles linked. An attempted orphan reaction was rejected by the foreign key. |
| Country benchmark view | 70 country rows, 67 with WHO values and 68 with WDI values |
| Example queries | All statements ran on the restored database |

## Reconciled source tables

| Table | Restored records |
| --- | --- |
| adr_profiles | 20 |
| classified_queries | 50 |
| country_master | 70 |
| england_monthly | 61 |
| hospital_encounters | 101,766 |
| legacy_audit | 6 |
| medicine_supply | 18 |
| regional_search_mix | 70 |
| related_queries | 50 |
| wdi_diabetes | 17,226 |
| who_doctor_density | 3,693 |
| workforce_profiles | 70 |
| worldwide_daily | 90 |

## Historical hospital labels

| Source readmission label | Encounters |
| --- | --- |
| NO | 54,864 |
| >30 | 35,545 |
| <30 | 11,357 |

See [audit output](catalog/storage_audit.csv), the [source metadata](catalog/storage_tables.csv) and [backup checksums](database/pharmaguard.sha256).
