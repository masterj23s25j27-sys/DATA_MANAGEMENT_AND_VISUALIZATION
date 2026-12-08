-- Database objects defined by the Disease Python ETL.
PRAGMA foreign_keys = ON;

CREATE TABLE fact_country_disease_workforce (
            Region TEXT PRIMARY KEY,
            ISO_Code TEXT,
            Income_Group TEXT,
            Diabetes INTEGER,
            Anxiety INTEGER,
            Depression INTEGER,
            Hypertension INTEGER,
            Asthma INTEGER,
            COPD INTEGER,
            Obesity INTEGER,
            CAD INTEGER,
            Compositional_Row_Sum INTEGER,
            Metabolic_Cluster_Share INTEGER,
            Mental_Health_Cluster_Share INTEGER,
            Respiratory_Cluster_Share INTEGER,
            Physicians_Per_1000_Pop REAL,
            Nurses_Per_1000_Pop REAL,
            Pharmacists_Per_10000_Pop REAL,
            Endocrinologists_Per_100k REAL,
            Psychiatrists_Per_100k REAL,
            Avg_GP_Wait_Days REAL,
            Medicine_Shortage_Vulnerability_Index INTEGER,
            Out_Of_Pocket_Health_Spend_Pct REAL,
            EHR_Pharmacovigilance_Maturity TEXT,
            Composite_Supply_Clinician_Risk_Score REAL
        );

CREATE TABLE dim_medicines_supply (
            medicine_id TEXT PRIMARY KEY,
            medicine_name TEXT,
            brand_examples TEXT,
            disease_target TEXT,
            bnf_atc_code TEXT,
            drug_class TEXT,
            annual_prescriptions_uk_millions REAL,
            monthly_cost_gbp_per_patient REAL,
            supply_status TEXT,
            shortage_severity_score INTEGER,
            lead_time_days INTEGER,
            api_primary_source_region TEXT,
            shortage_root_cause TEXT,
            alternative_medicine TEXT,
            clinical_monitoring_required TEXT
        );

CREATE TABLE fact_long_term_side_effects (
            adr_id TEXT PRIMARY KEY,
            medicine_id TEXT,
            medicine_name TEXT,
            disease_target TEXT,
            primary_side_effect_long_run TEXT,
            affected_organ_system TEXT,
            onset_horizon TEXT,
            incidence_1yr_pct REAL,
            incidence_3yr_pct REAL,
            incidence_5_to_10yr_pct REAL,
            severity_classification TEXT,
            faers_mhra_reports_count INTEGER,
            hospitalisation_per_10k_patient_yrs REAL,
            discontinuation_rate_pct REAL,
            biological_mechanism TEXT,
            mitigation_and_clinical_action TEXT,
            FOREIGN KEY (medicine_id) REFERENCES dim_medicines_supply(medicine_id)
        );

CREATE TABLE fact_search_queries (
            query_id TEXT PRIMARY KEY,
            query TEXT,
            search_interest INTEGER,
            increase_percent INTEGER,
            clinical_intent_category TEXT,
            detected_language TEXT
        );

CREATE VIEW vw_disease_medicine_longterm_risk AS
        SELECT
            m.disease_target,
            m.medicine_name,
            m.brand_examples,
            m.drug_class,
            m.supply_status,
            m.shortage_severity_score,
            m.lead_time_days,
            m.api_primary_source_region,
            s.primary_side_effect_long_run,
            s.affected_organ_system,
            s.incidence_1yr_pct,
            s.incidence_3yr_pct,
            s.incidence_5_to_10yr_pct,
            s.hospitalisation_per_10k_patient_yrs,
            s.discontinuation_rate_pct,
            s.mitigation_and_clinical_action
        FROM dim_medicines_supply m
        JOIN fact_long_term_side_effects s ON m.medicine_id = s.medicine_id;
