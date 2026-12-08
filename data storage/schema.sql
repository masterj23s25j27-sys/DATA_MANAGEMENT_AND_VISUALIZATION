PRAGMA foreign_keys = ON;

CREATE TABLE dataset_snapshot (
    snapshot_id INTEGER PRIMARY KEY CHECK (snapshot_id = 1),
    combined_sha256 TEXT NOT NULL CHECK (length(combined_sha256) = 64),
    combined_bytes INTEGER NOT NULL CHECK (combined_bytes > 0),
    records INTEGER NOT NULL CHECK (records >= 0)
) STRICT;
CREATE TABLE source_catalog (
    table_name TEXT PRIMARY KEY,
    snapshot_id INTEGER NOT NULL REFERENCES dataset_snapshot(snapshot_id),
    provider TEXT NOT NULL,
    status TEXT NOT NULL,
    grain_and_units TEXT NOT NULL,
    coverage TEXT NOT NULL,
    retrieval_date TEXT,
    original_workspace_path TEXT NOT NULL,
    envelope_source_file TEXT NOT NULL UNIQUE,
    packaged_raw_extract TEXT NOT NULL,
    validated_extract TEXT NOT NULL,
    raw_sha256 TEXT NOT NULL CHECK (length(raw_sha256) = 64),
    validated_sha256 TEXT NOT NULL CHECK (length(validated_sha256) = 64),
    row_count INTEGER NOT NULL CHECK (row_count >= 0)
) STRICT;
CREATE TABLE field_catalog (
    table_name TEXT NOT NULL REFERENCES source_catalog(table_name),
    field_ordinal INTEGER NOT NULL,
    source_field TEXT NOT NULL,
    storage_column TEXT NOT NULL,
    sqlite_type TEXT NOT NULL CHECK (sqlite_type IN ('TEXT','INTEGER','REAL')),
    source_missing_count INTEGER NOT NULL CHECK (source_missing_count >= 0),
    PRIMARY KEY (table_name, field_ordinal),
    UNIQUE (table_name, storage_column)
) STRICT;
CREATE TABLE storage_audit (
    check_name TEXT PRIMARY KEY,
    expected TEXT NOT NULL,
    observed TEXT NOT NULL,
    passed INTEGER NOT NULL CHECK (passed IN (0,1))
) STRICT;

CREATE TABLE "regional_search_mix" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "region" TEXT NOT NULL,
    "diabetes" INTEGER,
    "anxiety" INTEGER,
    "depression" INTEGER,
    "hypertension" INTEGER,
    "asthma" INTEGER,
    "chronic_obstructive_pulmonary_disease" INTEGER,
    "obesity" INTEGER,
    "coronary_artery_disease" INTEGER,
    UNIQUE ("region")
) STRICT;

CREATE TABLE "classified_queries" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "query_id" TEXT NOT NULL,
    "query" TEXT,
    "search_interest" INTEGER,
    "increase_percent" INTEGER,
    "clinical_intent_category" TEXT,
    "detected_language" TEXT,
    UNIQUE ("query_id")
) STRICT;

CREATE TABLE "legacy_audit" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "audit_id" TEXT NOT NULL,
    "dataset_name" TEXT,
    "quality_dimension" TEXT,
    "severity_level" TEXT,
    "metric_score_pct" REAL,
    "issue_detected_and_evidence" TEXT,
    "technical_or_analytical_remediation" TEXT,
    "ethical_and_ai_governance_implication" TEXT,
    UNIQUE ("audit_id")
) STRICT;

CREATE TABLE "workforce_profiles" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "region" TEXT NOT NULL,
    "iso_code" TEXT,
    "income_group" TEXT,
    "physicians_per_1000_pop" REAL,
    "nurses_per_1000_pop" REAL,
    "pharmacists_per_10000_pop" REAL,
    "endocrinologists_per_100k" REAL,
    "psychiatrists_per_100k" REAL,
    "avg_gp_wait_days" REAL,
    "medicine_shortage_vulnerability_index" INTEGER,
    "out_of_pocket_health_spend_pct" REAL,
    "ehr_pharmacovigilance_maturity" TEXT,
    UNIQUE ("region")
) STRICT;

CREATE TABLE "adr_profiles" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "adr_id" TEXT NOT NULL,
    "medicine_id" TEXT,
    "medicine_name" TEXT,
    "disease_target" TEXT,
    "primary_side_effect_long_run" TEXT,
    "affected_organ_system" TEXT,
    "onset_horizon" TEXT,
    "incidence_1yr_pct" REAL,
    "incidence_3yr_pct" REAL,
    "incidence_5_to_10yr_pct" REAL,
    "severity_classification" TEXT,
    "faers_mhra_reports_count" INTEGER,
    "hospitalisation_per_10k_patient_yrs" REAL,
    "discontinuation_rate_pct" REAL,
    "biological_mechanism" TEXT,
    "mitigation_and_clinical_action" TEXT,
    UNIQUE ("adr_id"),
    FOREIGN KEY (medicine_id) REFERENCES medicine_supply(medicine_id) DEFERRABLE INITIALLY DEFERRED
) STRICT;

CREATE TABLE "country_master" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "region" TEXT NOT NULL,
    "iso_code" TEXT,
    "income_group" TEXT,
    "diabetes" INTEGER,
    "anxiety" INTEGER,
    "depression" INTEGER,
    "hypertension" INTEGER,
    "asthma" INTEGER,
    "copd" INTEGER,
    "obesity" INTEGER,
    "cad" INTEGER,
    "compositional_row_sum" INTEGER,
    "metabolic_cluster_share" INTEGER,
    "mental_health_cluster_share" INTEGER,
    "respiratory_cluster_share" INTEGER,
    "physicians_per_1000_pop" REAL,
    "nurses_per_1000_pop" REAL,
    "pharmacists_per_10000_pop" REAL,
    "endocrinologists_per_100k" REAL,
    "psychiatrists_per_100k" REAL,
    "avg_gp_wait_days" REAL,
    "medicine_shortage_vulnerability_index" INTEGER,
    "out_of_pocket_health_spend_pct" REAL,
    "ehr_pharmacovigilance_maturity" TEXT,
    "composite_supply_clinician_risk_score" REAL,
    UNIQUE ("region")
) STRICT;

CREATE TABLE "medicine_supply" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "medicine_id" TEXT NOT NULL,
    "medicine_name" TEXT,
    "brand_examples" TEXT,
    "disease_target" TEXT,
    "bnf_atc_code" TEXT,
    "drug_class" TEXT,
    "annual_prescriptions_uk_millions" REAL,
    "monthly_cost_gbp_per_patient" REAL,
    "supply_status" TEXT,
    "shortage_severity_score" INTEGER,
    "lead_time_days" INTEGER,
    "api_primary_source_region" TEXT,
    "shortage_root_cause" TEXT,
    "alternative_medicine" TEXT,
    "clinical_monitoring_required" TEXT,
    UNIQUE ("medicine_id")
) STRICT;

CREATE TABLE "related_queries" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "query" TEXT NOT NULL,
    "search_interest" INTEGER,
    "increase_percent" TEXT,
    UNIQUE ("query")
) STRICT;

CREATE TABLE "england_monthly" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "time" TEXT NOT NULL,
    "diabetes" INTEGER,
    "anxiety" INTEGER,
    "depression" INTEGER,
    "hypertension" INTEGER,
    "asthma" INTEGER,
    "chronic_obstructive_pulmonary_disease" INTEGER,
    "obesity" INTEGER,
    "coronary_artery_disease" INTEGER,
    UNIQUE ("time")
) STRICT;

CREATE TABLE "worldwide_daily" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "time" TEXT NOT NULL,
    "diabetes" INTEGER,
    "anxiety" INTEGER,
    "depression" INTEGER,
    "hypertension" INTEGER,
    "asthma" INTEGER,
    "chronic_obstructive_pulmonary_disease" INTEGER,
    "obesity" INTEGER,
    "coronary_artery_disease" INTEGER,
    UNIQUE ("time")
) STRICT;

CREATE TABLE "hospital_encounters" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "encounter_id" TEXT NOT NULL,
    "patient_nbr" TEXT,
    "race" TEXT,
    "gender" TEXT,
    "age" TEXT,
    "weight" TEXT,
    "admission_type_id" TEXT,
    "discharge_disposition_id" TEXT,
    "admission_source_id" TEXT,
    "time_in_hospital" INTEGER,
    "payer_code" TEXT,
    "medical_specialty" TEXT,
    "num_lab_procedures" INTEGER,
    "num_procedures" INTEGER,
    "num_medications" INTEGER,
    "number_outpatient" INTEGER,
    "number_emergency" INTEGER,
    "number_inpatient" INTEGER,
    "diag_1" TEXT,
    "diag_2" TEXT,
    "diag_3" TEXT,
    "number_diagnoses" INTEGER,
    "max_glu_serum" TEXT,
    "a1cresult" TEXT,
    "metformin" TEXT,
    "repaglinide" TEXT,
    "nateglinide" TEXT,
    "chlorpropamide" TEXT,
    "glimepiride" TEXT,
    "acetohexamide" TEXT,
    "glipizide" TEXT,
    "glyburide" TEXT,
    "tolbutamide" TEXT,
    "pioglitazone" TEXT,
    "rosiglitazone" TEXT,
    "acarbose" TEXT,
    "miglitol" TEXT,
    "troglitazone" TEXT,
    "tolazamide" TEXT,
    "examide" TEXT,
    "citoglipton" TEXT,
    "insulin" TEXT,
    "glyburide_metformin" TEXT,
    "glipizide_metformin" TEXT,
    "glimepiride_pioglitazone" TEXT,
    "metformin_rosiglitazone" TEXT,
    "metformin_pioglitazone" TEXT,
    "change" TEXT,
    "diabetesmed" TEXT,
    "readmitted" TEXT,
    UNIQUE ("encounter_id")
) STRICT;

CREATE TABLE "who_doctor_density" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "country_code" TEXT NOT NULL,
    "country_group" TEXT,
    "year" INTEGER NOT NULL,
    "indicator_code" TEXT,
    "occupation_dimension" TEXT,
    "value" REAL,
    "value_numeric" REAL,
    "source_comment" TEXT,
    "source_record_date" TEXT,
    UNIQUE ("country_code", "year")
) STRICT;

CREATE TABLE "wdi_diabetes" (
    source_row INTEGER PRIMARY KEY CHECK (source_row > 0),
    "iso3" TEXT NOT NULL,
    "country" TEXT,
    "year" INTEGER NOT NULL,
    "indicator_code" TEXT,
    "indicator" TEXT,
    "value" REAL,
    "unit" TEXT,
    "obs_status" TEXT,
    "region_code" TEXT,
    "region" TEXT,
    "income_level" TEXT,
    "is_aggregate" TEXT,
    UNIQUE ("iso3", "year")
) STRICT;

CREATE VIEW record_locator AS
WITH ordinals AS (
SELECT 'regional_search_mix' AS table_name, source_row FROM "regional_search_mix"
UNION ALL
SELECT 'classified_queries' AS table_name, source_row FROM "classified_queries"
UNION ALL
SELECT 'legacy_audit' AS table_name, source_row FROM "legacy_audit"
UNION ALL
SELECT 'workforce_profiles' AS table_name, source_row FROM "workforce_profiles"
UNION ALL
SELECT 'adr_profiles' AS table_name, source_row FROM "adr_profiles"
UNION ALL
SELECT 'country_master' AS table_name, source_row FROM "country_master"
UNION ALL
SELECT 'medicine_supply' AS table_name, source_row FROM "medicine_supply"
UNION ALL
SELECT 'related_queries' AS table_name, source_row FROM "related_queries"
UNION ALL
SELECT 'england_monthly' AS table_name, source_row FROM "england_monthly"
UNION ALL
SELECT 'worldwide_daily' AS table_name, source_row FROM "worldwide_daily"
UNION ALL
SELECT 'hospital_encounters' AS table_name, source_row FROM "hospital_encounters"
UNION ALL
SELECT 'who_doctor_density' AS table_name, source_row FROM "who_doctor_density"
UNION ALL
SELECT 'wdi_diabetes' AS table_name, source_row FROM "wdi_diabetes"
)
SELECT o.table_name || ':' || o.source_row AS record_id, o.table_name, o.source_row,
       s.envelope_source_file, s.packaged_raw_extract, s.validated_extract, s.snapshot_id
FROM ordinals o JOIN source_catalog s USING(table_name);

CREATE INDEX hospital_patient_idx ON hospital_encounters(patient_nbr);
CREATE INDEX hospital_readmission_idx ON hospital_encounters(readmitted);
CREATE INDEX adr_medicine_idx ON adr_profiles(medicine_id);
CREATE INDEX country_iso_idx ON country_master(iso_code);

CREATE VIEW medicine_safety AS
SELECT m.medicine_id, m.medicine_name, m.supply_status, m.shortage_severity_score,
       a.adr_id, a.affected_organ_system, a.severity_classification
FROM medicine_supply m JOIN adr_profiles a ON a.medicine_id=m.medicine_id;

CREATE VIEW country_benchmarks AS
WITH who AS (
    SELECT country_code, year, value_numeric,
           row_number() OVER (PARTITION BY country_code ORDER BY year DESC) AS rank
    FROM who_doctor_density WHERE value_numeric IS NOT NULL
), wdi AS (
    SELECT iso3, year, value,
           row_number() OVER (PARTITION BY iso3 ORDER BY year DESC) AS rank
    FROM wdi_diabetes WHERE lower(is_aggregate) IN ('false','0','no') AND value IS NOT NULL
)
SELECT c.region, c.iso_code, c.diabetes AS trends_diabetes_share_pct,
       c.physicians_per_1000_pop AS curated_doctors_per_1000,
       who.year AS who_year, who.value_numeric AS who_doctors_per_10000,
       who.value_numeric / 10.0 AS who_doctors_per_1000,
       wdi.year AS wdi_year, wdi.value AS wdi_diabetes_prevalence_pct
FROM country_master c
LEFT JOIN who ON who.country_code=c.iso_code AND who.rank=1
LEFT JOIN wdi ON wdi.iso3=c.iso_code AND wdi.rank=1;
