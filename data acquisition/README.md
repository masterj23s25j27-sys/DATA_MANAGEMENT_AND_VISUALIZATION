# PharmaGuard data acquisition

This package traces **123,190 combined records across 13 source tables**. It uses the supplied speech’s acquisition section to identify source candidates, and checks those candidates against the actual extracts available in the workspace and the combined CSV.

## Start here

| Deliverable | Contents |
| --- | --- |
| [Offline acquisition guide and flowcharts](index.html) | Sources by domain, acquisition-to-combined workflow, compatible joins and quality checks |
| [Combined dataset](datasets/combined/combined_dataset.csv) | Original uncompressed CSV with a source table, source file, ordinal, key and JSON payload per row |
| [Lineage and counts](catalog/combined_lineage.csv) | Original and packaged paths, accepted rows, fields, missing values and repairs |
| [Field dictionary](catalog/field_dictionary.csv) | Observed field names, inferred types, completeness and numeric ranges |
| [Provider catalog](catalog/provider_catalog.csv) | Source and provider mentions with their documented acquisition status |
| [Acquisition plan](catalog/acquisition_plan.md) | Priority sources, extraction requirements, evidence levels, and links to provider documentation |
| [File manifest](catalog/file_manifest.csv) | Packaged extract paths, workspace provenance, sizes and SHA-256 checksums |
| [Quality checks](quality/acquisition_checks.md) | Reconciliation, CSV repairs, keys, date coverage and acquisition limitations |
| [Verification script](verify.py) | Recomputes checksums and verifies each decoded record against its source extract |

The combined CSV is about **157 MB** and uses Git LFS. If the file in your checkout is an LFS pointer, run `git lfs pull --include="data acquisition/datasets/combined/combined_dataset.csv"` from the repository root. Run `python verify.py` from this folder with Python 3.11 or later.

## Where each dataset lives

| Domain | Files and grain | Status |
| --- | --- | --- |
| [Search interest](datasets/search_interest/) | England months, worldwide days, regional topic shares, related queries and classified queries | Four supplied Google Trends exports plus a project classification |
| [Medicine supply](datasets/medicine_supply/) | One row per curated medicine supply profile | Project reference values. NHSBSA, OpenPrescribing, OpenFDA shortages, EMA and SPS are separate candidate integrations. |
| [Workforce](datasets/workforce/) | Curated country profiles and WHO GHO HWF_0001 raw and flat snapshots | Project reference profiles plus official external observations. WHO reports per 10,000 people. |
| [Disease burden](datasets/disease_burden/) | WDI diabetes prevalence with raw response and World Bank economy metadata | World Bank snapshot includes aggregates and some unpopulated estimates |
| [Medicines safety](datasets/pharmacovigilance/) | One curated medicine–adverse-reaction profile per row | Project reference. FAERS, Yellow Card and EudraVigilance appear in the provider catalog as separate sources. |
| [Historical admissions](datasets/hospital_encounters/) | UCI/Kaggle diabetes encounter CSV, archive, metadata and source description | Historical US inpatient sample from 1999–2008 with repeat patients |
| [Integrated data](datasets/integrated/) | Derived country master and an earlier country enrichment extract | Derived tables overlap with source observations. The master contributes to the combined CSV. |
| [Supplemental](datasets/supplemental/) and [assessment outputs](datasets/assessment_outputs/) | Heart sample and processing outputs, literature references and historical profiling tables | Context for prior project work outside the combined dataset |

Original extracts retain their original bytes. [Validated extracts](datasets/validated/) restore four malformed field boundaries in the medicine and audit CSVs. The originals and [exception log](quality/csv_width_exceptions.csv) remain available.

## Acquisition workflow

1. Register the provider, endpoint or file, acquisition date, licence, observation period, geography, population and units.
2. Preserve the original snapshot and hash it. Record retrieval metadata alongside it.
3. Validate headers, widths, keys, coverage, sentinel values and duplicates. Document the original record ordinal and any field-boundary repair.
4. Compare compatible geographies, years and definitions. Preserve each selected WHO and WDI observation year and standardize workforce denominators when making comparisons.
5. Append the accepted records in a source-labelled envelope. Use the source path mapping and source ordinal to trace any combined record back to its validated extract.
6. Reconcile counts and review freshness, limitations and source coverage. Query an authoritative provider separately when a current decision requires a fresh extract.

## Evidence and attribution

- The attached **DM_PRESENTAION_SPEECH.pdf** describes the four acquisition domains on slide 4 (PDF pages 4–6). Slide 12 names priority candidate acquisitions. The accompanying presentation’s page 4 contains placeholder text. See [acquisition evidence notes](catalog/acquisition_evidence.md) and the [project source catalog](catalog/project_source_catalog.md).
- The [external snapshot manifest](catalog/external_data_manifest.json) records attribution and retrieval details for WHO GHO, World Bank WDI and the UCI/Kaggle snapshot. The combined CSV repackages those data in the project’s row envelope. [WHO terms](https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions) · [World Bank indicator](https://data.worldbank.org/indicator/SH.STA.DIAB.ZS) · [UCI source and citation](https://archive.ics.uci.edu/dataset/296/diabetes%2B130-us%2Bhospitals%2Bfor%2Byears%2B1999-2008) · [Kaggle mirror](https://www.kaggle.com/datasets/brandao/diabetes)
- Google Trends values measure relative search attention. Project-supplied medicine, workforce and safety values retain their curated status. [Google Trends](https://trends.google.com/)
