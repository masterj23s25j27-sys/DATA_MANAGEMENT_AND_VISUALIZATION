PRAGMA query_only = ON;

-- Reconcile the 13 tables and review the source classification.
SELECT table_name, row_count, provider, status, grain_and_units, retrieval_date
FROM source_catalog
ORDER BY table_name;

-- Trace a combined record to its original ordinal and extracts.
SELECT record_id, table_name, source_row, envelope_source_file,
       packaged_raw_extract, validated_extract
FROM record_locator
WHERE table_name = 'medicine_supply' AND source_row = 6;

-- Follow the medicine identifier without aggregating profile percentages.
SELECT * FROM medicine_safety
ORDER BY shortage_severity_score DESC, medicine_id, adr_id;

-- Keep both source years and original denominators in the output.
SELECT region, iso_code, who_year, who_doctors_per_10000, who_doctors_per_1000,
       wdi_year, wdi_diabetes_prevalence_pct
FROM country_benchmarks
ORDER BY region;

-- Historical encounter counts grouped by the original outcome labels.
SELECT readmitted, count(*) AS encounters
FROM hospital_encounters
GROUP BY readmitted
ORDER BY encounters DESC;

-- Check every persisted validation result.
SELECT check_name, expected, observed, passed
FROM storage_audit
ORDER BY check_name;
