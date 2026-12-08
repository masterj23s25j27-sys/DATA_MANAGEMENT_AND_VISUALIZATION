# Free and open health-data sources for PharmaGuard

**Purpose.** A working catalog of free datasets that can extend this project beyond the four Google Trends extracts and the curated medicine, adverse-effect, and workforce tables.  
**Date checked against public documentation:** 14 November 2026.  
**How to use it.** Each entry says what is free, what it must not be used for, and the specific gap in this workspace it closes. Links are the public portals. Read the licence on the portal before redistribution; “free to download” is not always “open for commercial reuse”.

Nothing here is a substitute for a patient’s record. Search indices, spontaneous reports, and modelled prevalence answer different questions. The advanced findings that motivate the priority order are in [`ADVANCED_ANALYTICAL_REPORT.md`](./ADVANCED_ANALYTICAL_REPORT.md).

---

## How the sources are classed

| Class | Meaning in this project | Current workspace |
| :--- | :--- | :--- |
| Observed | A published extract you can re-download and diff | Four Google Trends CSVs |
| Official statistics | Government or WHO/OECD tables with a stated method | Not yet stored as raw files |
| Spontaneous reports | Counts of submitted suspicions, biased by publicity | Referenced, not extracted |
| Modelled estimates | GBD, NCD-RisC, and similar | Not joined |
| Reference knowledge | Terminologies, label-extracted side effects, guidelines | Curated 18-medicine and 20-effect profiles |
| Controlled access | Free to apply for, not a public dump | Do not describe these as open downloads |

Priority if only five new pulls are possible:

1. NHSBSA English Prescribing Dataset, so UK item counts stop being curated.
2. IHME GBD or NCD-RisC, so 100% search shares can be compared with prevalence.
3. OpenFDA FAERS quarterly files, so adverse-effect counts are observed.
4. WHO Global Health Observatory indicator extracts, so doctor density can be refreshed from the source named in the workforce file.
5. CPIC / PharmGKB allele frequencies, so the clopidogrel CYP2C19 rate is population-specific.

---

## 1. Already in the project

### Google Trends

- **URL:** https://trends.google.com/
- **Files here:** `time_series_GB-ENG_20211114-1716_20261114-1716.csv`, `time_series_Worldwide_20260814-1725_20261114-1725.csv`, `by_region_Worldwide_20260814-1725_20261114-1725.csv`, `searched_with_top-searches_queries_Worldwide_20260814-1725_20261114-1725.csv`
- **What it is:** Relative search interest. Values are scaled inside the query set and the chosen geography and time window. A value of 100 is the peak of that extract, not a count of people.
- **Licence:** Google Terms of Service. Not an open-data licence. Keep the exports; do not republish them as a clinical registry.
- **Latest use in this analysis:** The 19–21 September 2026 worldwide file moves all eight diseases together (depression 3.0×, coronary artery disease 3.03× versus the other 87 days) and reverts within 48 hours. That is an attention shock. England yearly means show COPD stepping up in 2025 and obesity stepping up in 2026, while the depression yearly mean fell from 2022 to 2025. Related-query changes are negative for English (−28) and positive for Spanish/Portuguese, Arabic, and Russian.
- **Do not use it for:** Prevalence, prescribing volume, or automated stock orders.

---

## 2. Prescribing, cost, and shortages

These sources replace the curated columns `annual_prescriptions_uk_millions`, `monthly_cost_gbp_per_patient`, `shortage_severity_score`, and `lead_time_days`.

### NHSBSA English Prescribing Dataset (EPD)

- **URL:** https://opendata.nhsbsa.net/dataset/english-prescribing-dataset-epd
- **Also:** Prescription Cost Analysis https://www.nhsbsa.nhs.uk/statistical-collections/prescription-cost-analysis-england and Serious Shortage Protocols listed via NHSBSA and the Specialist Pharmacy Service.
- **Licence:** Open Government Licence.
- **Grain:** Practice-level monthly items and net ingredient cost by BNF presentation. Publication lags the month of prescribing by roughly six weeks.
- **Closes this gap:** The catalog total of 257.5 million items, the 59.6 million atorvastatin line, and the claim that COPD and obesity search breaks match triple-therapy and GLP-1 rollout. Pull BNF codes already in `medicines_and_supply_chain.csv` (`A10BJ06`, `A10BX16`, `R03AC02`, `R03AL08`, `C10AA05`, and the rest) for 2021–2026 and plot them on the same months as the GB-ENG Trends file.
- **Latest insight to compute:** If EPD items for triple therapy rise in early 2025 and GLP-1 items rise in 2026, the two England step-changes are procurement-relevant. If they do not, the search breaks are media. That test is still open.

### OpenPrescribing (University of Oxford, Bennett Institute)

- **URL:** https://openprescribing.net/ and API https://openprescribing.net/api/
- **Licence:** Derived from NHSBSA under the Open Government Licence. Cite both.
- **Grain:** Analyse measures, chemical-level trends, and practice deciles without parsing the full EPD.
- **Closes this gap:** A fast check of salbutamol overuse (more than three inhalers a year is the rule suggested by the curated asthma row) and of GLP-1 chemical trends, before a full EPD build.
- **Latest insight:** OpenPrescribing measures already encode “high SABA, low ICS” style safety signals. Use those measures as the observed version of ADR-015 (salbutamol, 52.6 hospitalisations per 10,000 patient-years in the curated table).

### NHS dm+d and BNF / SNOMED mapping

- **URL:** https://www.nhsbsa.nhs.uk/pharmacies-gp-practices-and-appliance-contractors/dictionary-medicines-and-devices-dmd and NHS TRUD https://isd.digital.nhs.uk/trud
- **Licence:** dm+d is available for NHS use; SNOMED CT UK edition is free in the UK via TRUD and is not an unrestricted global dump.
- **Closes this gap:** Stable `medicine_id` joins from a brand name (`Ozempic`, `Mounjaro`, `Trelegy`) to a VMP/VMPP. Without dm+d, shortage and prescribing files will not join cleanly.

### NHS Scotland, Wales, and Northern Ireland prescribing open data

- **Scotland:** https://www.opendata.nhs.scot/ and Public Health Scotland prescribing https://www.publichealthscotland.scot/publications/dispenser-payments-and-prescription-cost-analysis/
- **Wales:** https://nwssp.nhs.wales/ and Welsh prescribing open data via https://www.healthmapswales.wales/ and StatsWales.
- **Northern Ireland:** https://www.opendatani.gov.uk/ (search prescribing) and HSC Business Services Organisation.
- **Licence:** UK open-government terms, confirmed per dataset.
- **Why it matters:** The Trends geography is `GB-ENG`. England EPD must not be described as UK prescribing. A four-nation join stops that error.

### US FDA drug shortages and OpenFDA shortages API

- **Portal:** https://www.accessdata.fda.gov/scripts/drugshortages/
- **API:** https://open.fda.gov/apis/drug/drugshortages/ and https://api.fda.gov/drug/drugshortages.json
- **Licence:** US government public domain.
- **Closes this gap:** An observed shortage flag and status date for semaglutide, tirzepatide, salbutamol (albuterol), and sterile injectables. The 145-day and 130-day lead times in the catalog need a source row.
- **Latest insight:** FDA shortage records are US-market. They explain global API and device stress. They do not by themselves prove an NHS stockout. Pair them with the SPS tool below.

### FDA Orange Book and Purple Book

- **Orange Book (small molecules):** https://www.fda.gov/drugs/drug-approvals-and-databases/approved-drug-products-therapeutic-equivalence-evaluations-orange-book
- **Purple Book (biologics):** https://purplebooksearch.fda.gov/
- **Licence:** Public domain.
- **Closes this gap:** Therapeutic equivalents for the `alternative_medicine` column (dulaglutide, empagliflozin, insulin degludec, rosuvastatin). Equivalence is a regulatory fact, not a clinical recommendation.

### DailyMed (FDA Structured Product Labels)

- **URL:** https://dailymed.nlm.nih.gov/dailymed/ and bulk SPL https://dailymed.nlm.nih.gov/dailymed/spl-resources-all-drug-labels.cfm
- **Licence:** Public domain.
- **Closes this gap:** Label text for boxed warnings (GLP-1 thyroid C-cell, metformin lactic acidosis, clopidogrel bleeding) as a primary document behind the curated mechanism column.

### European Medicines Agency shortages catalogue

- **URL:** https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/medicine-shortages-and-availability-issues/public-information-medicine-shortages
- **European Shortages Monitoring Platform (public information):** https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/medicine-shortages-and-availability-issues
- **Licence:** EMA public documents; reuse terms are on the EMA legal notice. Not identical to a CC0 dump.
- **Closes this gap:** EU-site device and inhaler shortages, which the catalog attributes to Denmark/EU, Sweden, Germany, and UK/EU fill-finish. More relevant to NHS supply than the US FDA list alone.

### NHS Specialist Pharmacy Service, medicines supply tool

- **URL:** https://www.sps.nhs.uk/home/tools/medicines-supply-tool/
- **Access:** Free, NHS-oriented; some detail sits behind a free account. Treat it as an operational feed, not as a redistributable open dataset.
- **Closes this gap:** The UK-specific shortage note that FDA and EMA will not carry.

### ASHP drug shortage list (United States)

- **URL:** https://www.ashp.org/drug-shortages
- **Access:** Free to consult. Bulk reuse is not granted by default.
- **Use:** A second US hospital-supply signal when FDA’s list is slow. Do not merge it into a public training set without checking ASHP’s terms.

### UN Comtrade and pharmaceutical trade

- **URL:** https://comtradeplus.un.org/
- **Licence:** Free basic access; attribution required. API keys are free at a limited quota.
- **Codes:** HS chapter 30 (pharmaceutical products), and the more specific headings for hormones, insulin, and antibiotics as needed. API chemical trade is often in chapter 29.
- **Closes this gap:** The finding that 79.9% of catalogued UK items (205.7 of 257.5 million) name India or China as API origin. That figure is a string match on a curated column. Comtrade import shares for the relevant headings are the observed test. Expect the true import share to differ, because “API origin” is not the same thing as “finished-pack import”.

---

## 3. Pharmacovigilance and side effects

These sources replace reliance on SIDER 4.1 and on the 20 curated incidence rows.

### OpenFDA drug adverse events (FAERS)

- **API:** https://open.fda.gov/apis/drug/event/
- **Quarterly files:** https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html
- **Licence:** Public domain.
- **What it is:** Spontaneous reports. Counts rise when a drug is in the news (Weber effect) and when use rises. A report is not an incidence.
- **Closes this gap:** `faers_mhra_reports_count` on each ADR row. Download the latest quarterly reaction and drug tables for the 18 generic names and store report quarter, so a semaglutide media spike is visible as a reporting surge rather than as a new biological rate.
- **Latest insight:** Do not train a model to predict the curated 1-year / 3-year / 10-year percentages from FAERS counts. Those percentages are cohort-style profiles. FAERS can prioritise which profiles to audit. It cannot validate the 18.6% metformin B12 figure.

### UK MHRA Yellow Card interactive Drug Analysis Profiles

- **URL:** https://yellowcard.mhra.gov.uk/idaps
- **Licence:** Public profiles for viewing. Bulk line listings are not an open download.
- **Closes this gap:** UK-specific spontaneous reports for the same 18 medicines, which FAERS will over-represent with US brand names (`Ozempic`, `Mounjaro`, `Lipitor`).
- **Latest insight:** Compare Yellow Card reaction ranks with the curated “primary long-run effect”. Where they disagree (for example a media-heavy gastrointestinal signal drowning a slow B12 signal), keep the slow signal in the medication-review rule and flag the media signal as reporting bias.

### EudraVigilance public access

- **URL:** https://www.adrreports.eu/
- **Access:** Aggregated public dashboards. Case-level access is restricted.
- **Use:** European corroboration of FAERS and Yellow Card. Not a substitute for either, and not a file you can drop into `data/`.

### WHO VigiBase

- **URL:** https://who-umc.org/vigibase/
- **Access:** Not an open dump. Signal analyses are published; the database requires an approved request.
- **Class:** Controlled. Do not list it as a free open dataset in a methods chapter.

### SIDER 4.1

- **URL:** http://sideeffects.embl.de/
- **Paper:** Kuhn et al., Nucleic Acids Research, 2016.
- **Licence:** CC BY-NC-SA.
- **Limit:** Last major release is 2015. It has no GLP-1 dual-agonist era, no current inhaler devices, and no ten-year cumulative incidence.
- **Latest insight:** Keep SIDER only as a historical label-side-effect dictionary. Do not use it as the side-effect source for semaglutide or tirzepatide.

### OnSIDES (label-extracted adverse reactions)

- **URL:** https://github.com/tatonetti-lab/onsides
- **Paper:** Tanaka et al., Med (2024), “OnSIDES database: extracting adverse drug events from drug labels using natural language processing”.
- **Licence:** Open repository; follow the licence file in the repo (research reuse with attribution).
- **Why it is the update:** It extracts ADRs from current FDA structured labels, including drugs approved after SIDER froze. Use it to refresh the `primary_side_effect_long_run` text. It still does not provide 5-to-10-year incidence.

### OFFSIDES and TWOSIDES

- **URL:** https://tatonettilab.org/resources/nsides/ and the Columbia / Tatonetti data pages linked from there.
- **What it is:** FAERS-derived single-drug (OFFSIDES) and drug-pair (TWOSIDES) signals.
- **Closes this gap:** The cross-disease cascades in the report (atorvastatin with new diabetes, venlafaxine with hypertension, clopidogrel with CYP2C19 inhibitors, ramipril with volume depletion). TWOSIDES is the open place to test whether those pairs appear as statistical signals. A signal is still not a causal rate.

### AEOLUS (standardised FAERS)

- **URL:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5187415/ and the associated figshare / Dryad deposits referenced in that paper. Newer mirrors are published by academic groups; confirm the deposit date before use.
- **Use:** A cleaned relational FAERS if you do not want to parse FDA ASCII yourself. Prefer the latest quarterly FDA files if the AEOLUS deposit is old.

### ADReCS

- **URL:** http://bioinf.xmu.edu.cn/ADReCS/
- **Use:** ADR ontology hierarchy (system organ class down to a preferred term) so the 20 profiles can be grouped by `affected_organ_system` without hand labels.
- **Check** the current release date and licence on the site. It is a curated academic resource, not a surveillance system.

---

## 4. Disease burden, prevalence, and workforce

These sources stop the 70-country search shares from being read as burden.

### IHME Global Burden of Disease

- **URL:** https://vizhub.healthdata.org/gbd-results/
- **GHDx catalog:** https://ghdx.healthdata.org/
- **Licence:** Free to query and download with registration. IHME’s non-commercial terms and citation requirements apply. Not CC0.
- **Closes this gap:** Prevalence, incidence, and DALYs for diabetes, depressive disorders, anxiety disorders, hypertensive heart disease, asthma, COPD, and ischaemic heart disease, for the same countries as `by_region_Worldwide`.
- **Latest insight to compute:** Join GBD prevalence rank to Trends share rank. Ukraine should show high anxiety search share and a shortage index of 91 even where physician density is about 3 per 1,000. Countries where search rank and prevalence rank diverge are the ecological-fallacy set. Do not train on search share until that table exists.
- **Release note:** Use the newest public GBD round the tool exposes (GBD 2021 is the widely cited recent round; confirm the round label in the download, because IHME publishes revisions).

### NCD Risk Factor Collaboration (NCD-RisC)

- **URL:** https://www.ncdrisc.org/
- **Licence:** Data downloads are free for research with citation. Read the specific note on each CSV.
- **Closes this gap:** Measured (not search) diabetes, blood pressure, and BMI trends by country. This is the right comparator for the metabolic cluster share, which in this project correlates only 0.27 with composite risk.
- **Latest insight:** If NCD-RisC diabetes prevalence is high in Egypt, Jordan, and Bangladesh and obesity prevalence is the Iran story, the three-way split in the advanced report is a real epidemiological split, not only a search-composition split.

### WHO Global Health Observatory

- **URL:** https://www.who.int/data/gho
- **OData API:** https://www.who.int/data/gho/info/gho-odata-api
- **Indicators to pull:** Medical doctors per 10,000 (https://www.who.int/data/gho/data/indicators/indicator-details/GHO/medical-doctors-(per-10-000-population)), nursing personnel, pharmacists, and psychiatrists where published.
- **Licence:** WHO terms. Many indicator downloads are free; some products are non-commercial. Check the indicator page.
- **Closes this gap:** `Physicians_Per_1000_Pop`, `Nurses_Per_1000_Pop`, `Pharmacists_Per_10000_Pop`, `Psychiatrists_Per_100k`. The project file divides WHO “per 10,000” figures by 10 to store doctors per 1,000. Keep the native WHO unit in the raw file so that conversion is explicit.
- **Latest insight:** The income gradient in the gold table (psychiatrists 1.44 vs 16.44 per 100,000) should be recomputed from one GHO vintage. Mixing OECD and WHO years inside one column will fake a precision the correlation of −0.88 does not have.

### OECD Health Statistics

- **URL:** https://www.oecd.org/en/data/datasets/oecd-health-statistics.html and the data explorer https://data-explorer.oecd.org/
- **Licence:** Free to view and download for many series. OECD terms require attribution and restrict some commercial reuse.
- **Closes this gap:** GP waiting times and pharmacist counts for high-income rows (UK 10.4 days, Canada 12.4, Japan 2.5, Germany 5.2). Those wait figures are the basis for the task-shifting recommendation and need a primary table.
- **Do not use OECD alone for Nigeria, Syria, or Bangladesh.** Those rows have to come from WHO, not from an OECD mean.

### NHS Digital workforce, appointments, and QOF

- **GP workforce:** https://digital.nhs.uk/data-and-information/publications/statistical/general-and-personal-medical-services
- **Appointments in general practice:** https://digital.nhs.uk/data-and-information/publications/statistical/appointments-in-general-practice
- **QOF prevalence:** https://digital.nhs.uk/data-and-information/publications/statistical/quality-and-outcomes-framework-achievement-prevalence-and-exceptions-data
- **Licence:** Open Government Licence.
- **Closes this gap:** The England-only half of the UK row. QOF gives registered prevalence for diabetes, hypertension, asthma, COPD, and depression in England, which is the correct local comparator for the GB-ENG Trends file. Appointments data is the observed test of the 10.4-day wait.
- **Latest insight:** QOF prevalence can rise while Trends fall (depression yearly mean fell through 2025). If QOF depression prevalence is flat or up over the same years, the Trends decline is interest, not burden, and must not be reported as “depression improved”.

### OHID Fingertips

- **URL:** https://fingertips.phe.org.uk/
- **API:** https://fingertips.phe.org.uk/api
- **Licence:** Open Government Licence.
- **Closes this gap:** Sub-national England maps (ICB and local authority) for obesity, diabetes, COPD admissions, and deprivation. The Trends file has no ICB dimension. Fingertips is how a national index becomes a 42-ICB allocation.

### World Bank World Development Indicators and WHO Global Health Expenditure

- **WDI:** https://databank.worldbank.org/source/world-development-indicators
- **Health expenditure:** https://apps.who.int/nha/database
- **Licence:** World Bank CC BY 4.0 for WDI. WHO NHA has its own terms.
- **Closes this gap:** `Out_Of_Pocket_Health_Spend_Pct`. The correlation with composite risk in this project is 0.774. Refresh the indicator (`SH.XPD.OOPC.CH.ZS`, out-of-pocket as % of current health expenditure) so Egypt 59.2, Bangladesh 73, and Nigeria 71.2 are tied to a year.

### Our World in Data, health

- **URL:** https://ourworldindata.org/health-meta and the grapher data downloads linked from each chart.
- **Licence:** CC BY, with the upstream source (WHO, IHME, World Bank) still requiring its own citation.
- **Use:** A convenient long-panel extract. For a marked assignment, cite the upstream source, not only Our World in Data.

### IDF Diabetes Atlas

- **URL:** https://diabetesatlas.org/
- **Access:** Country summaries are public. The full microdata is not an open dump. Cite the edition year.
- **Use:** A diabetes-specific cross-check on NCD-RisC for Jordan, Egypt, Iraq, and Bangladesh. Do not call the atlas “open data” in a licence table.

### Eurostat health

- **URL:** https://ec.europa.eu/eurostat/web/health/database
- **Licence:** Eurostat reuse policy, attribution required, free.
- **Use:** EU doctor density and unmet need for medical care, as a check on the high-income and upper-middle European rows.

---

## 5. Drug knowledge, terminologies, and interactions

### WHO ATC / DDD

- **URL:** https://www.atcddd.fhi.no/atc_ddd_index/
- **Access:** The index is free to search. WHO asks that the index not be copied wholesale into a commercial product. DDD values are the right denominator when you later compare countries’ utilisation.
- **Closes this gap:** The `bnf_atc_code` column is already ATC. DDD lets you convert EPD items into a utilisation rate instead of a raw item count (an inhaler item and a 28-tablet pack are not equal).

### RxNorm

- **URL:** https://www.nlm.nih.gov/research/umls/rxnorm/
- **Licence:** Free via a UMLS licence (registration, not a paid fee). Redistribution has conditions.
- **Use:** Map US brand names in FAERS (`Ozempic`, `Wegovy`, `Mounjaro`) onto ingredients before counting. Without RxNorm, semaglutide reports split across brands and the curated `faers_mhra_reports_count` cannot be reproduced.

### ChEMBL

- **URL:** https://www.ebi.ac.uk/chembl/
- **Licence:** CC BY-SA 3.0.
- **Use:** Mechanism and target links for the knowledge-graph phase in the existing future-scope chapter (medicine to protein target). It does not contain NHS volumes.

### PubChem

- **URL:** https://pubchem.ncbi.nlm.nih.gov/
- **Licence:** Public domain, with third-party subsets flagged.
- **Use:** Chemical identity for API trade codes and for checking that a shortage of an upstream intermediate is the same substance named in the catalog.

### DrugBank

- **URL:** https://go.drugbank.com/
- **Access:** Academic licence is free to apply for. The full database is not open. Do not list DrugBank as an open dataset.

### DrugCentral

- **URL:** https://drugcentral.org/
- **Licence:** CC BY-SA 4.0 for the downloadable tables (confirm on the current download page).
- **Use:** An open alternative to DrugBank for approval, structure, and contraindication tables.

### Open Targets

- **URL:** https://platform.opentargets.org/ and downloads https://platform-docs.opentargets.org/data-access/datasets
- **Licence:** Open, with dataset-specific terms (generally CC0 or CC BY for the platform outputs; check the versioned licence).
- **Use:** Disease-to-target evidence if the 2028 graph phase is built. Optional for the current consultancy.

### MedDRA

- **URL:** https://www.meddra.org/
- **Access:** Paid licence. FAERS reaction terms are MedDRA. You may use the term strings that FDA already publishes inside FAERS files for analysis of those files. You may not ship a MedDRA dictionary.
- **Class:** Not free. Mention it so a methods chapter does not imply the hierarchy was openly downloaded.

---

## 6. Pharmacogenomics

The curated clopidogrel row states that about 28% of patients carry CYP2C19 loss-of-function alleles, and the future-scope chapter names SLCO1B1 for atorvastatin myopathy. Both claims are ancestry-specific. These sources are the check.

### CPIC guidelines and gene-drug tables

- **URL:** https://cpicpgx.org/ and the files at https://github.com/cpicpgx/cpic-data
- **Licence:** Guidelines and tables are free; CC BY-SA 4.0 on the data files (confirm the repo).
- **Pairs that match this catalog:** clopidogrel–CYP2C19, sertraline–CYP2C19, atorvastatin–SLCO1B1, and proton-pump inhibitor–CYP2C19 (the omeprazole versus lansoprazole note on the clopidogrel row).
- **Latest insight:** Publish frequencies by biogeographic group, not one global percentage. The 28% figure should be replaced by the CPIC table before it appears in a protocol.

### PharmGKB

- **URL:** https://www.pharmgkb.org/
- **Licence:** Creative Commons, with clinical annotations under their citation policy.
- **Use:** Evidence level (1A/1B) beside each gene-drug pair so the report can distinguish a guideline-backed pair from a mechanistic hypothesis.

### ClinVar and gnomAD

- **ClinVar:** https://www.ncbi.nlm.nih.gov/clinvar/ (public domain)
- **gnomAD:** https://gnomad.broadinstitute.org/ (open, citation required)
- **Use:** Allele frequency for the specific star alleles CPIC names. This is the population check. It is not a reason to build a prescribing model on this coursework dataset.

---

## 7. Context series that explain shocks and respiratory demand

### GDELT

- **URL:** https://www.gdeltproject.org/
- **Licence:** The event and knowledge-graph files are free for research; follow GDELT’s terms.
- **Closes this gap:** A news-volume series for 19–21 September 2026. If global English news volume for these disease names spikes on the same 72 hours as the Trends file, the attention-shock interpretation is supported. If it does not, look for a Google index artefact instead.

### Wikimedia pageviews

- **URL:** https://dumps.wikimedia.org/other/pageviews/ and the API https://wikimedia.org/api/rest_v1/
- **Licence:** CC0 on the pageview dumps.
- **Use:** A second infodemiology channel (`Diabetes`, `Ozempic`, language-specific article titles). Less dominated by a single news homepage than Google Trends, still not prevalence.

### OpenAQ

- **URL:** https://openaq.org/ and https://docs.openaq.org/
- **Licence:** CC BY 4.0.
- **Closes this gap:** The COPD 2025 level shift and the salbutamol winter story. Join a UK city PM2.5 or NO2 series to the GB-ENG months. If the COPD index stepped up in 2025 while pollution did not, the break is not an air-quality season and the triple-therapy hypothesis stays the one to test in EPD.

### Copernicus Atmosphere Monitoring Service

- **URL:** https://atmosphere.copernicus.eu/
- **Licence:** Free for research under the Copernicus licence.
- **Use:** Reanalysis when OpenAQ station coverage is thin. Heavier to process. OpenAQ is enough for a first join.

### ACLED conflict data

- **URL:** https://acleddata.com/
- **Access:** Free for non-commercial research and for many academic uses after registration. Not an unrestricted commercial licence.
- **Closes this gap:** Ukraine (anxiety share 84, shortage index 91, doctors 3.0 per 1,000) and Syria (shortage index 94). A conflict-event count stops a model from “explaining” the anxiety share with doctor density.

### WorldPop

- **URL:** https://www.worldpop.org/
- **Licence:** CC BY 4.0.
- **Use:** Denominators if you later map Fingertips or facility data. Not required for the country-level table.

---

## 8. Clinical evidence and trials (context, not tables to join blindly)

### ClinicalTrials.gov and the AACT relational extract

- **URL:** https://clinicaltrials.gov/ and https://aact.ctti-clinicaltrials.org/
- **Licence:** Public. AACT is a free relational copy maintained by the Clinical Trials Transformation Initiative.
- **Use:** Trial duration for the 18 drugs. The report’s claim that pre-marketing trials rarely run past a year can be counted here (share of phase 3 studies with planned duration under 52 weeks) instead of asserted.
- **Latest insight:** AACT is the cleanest way to show that the 5-to-10-year columns cannot have come from the registrational trials. That justifies keeping those columns labelled as curated long-horizon profiles.

### NICE guidance

- **URL:** https://www.nice.org.uk/guidance
- **Relevant:** NG5 medicines optimisation, NG28 type 2 diabetes, asthma guideline (the MART / SABA overuse recommendation), COPD guideline, and the lipid-modification guideline for atorvastatin.
- **Licence:** NICE UK Open Content Licence for most guidance. Confirm per page.
- **Use:** The citation behind each medication-review rule. Guidance is not a dataset. Quote the recommendation number, do not scrape the PDF into a training corpus.

### Europe PMC

- **URL:** https://europepmc.org/
- **Licence:** Open access subset is marked; abstracts are widely reusable; full text only when the article licence allows.
- **Use:** Primary literature for B12 deficiency on metformin, SABA overuse mortality signal, and GLP-1 discontinuation. One paper per rule, not a bulk embedding.

---

## 9. Controlled access: free to apply for, not open

Do not describe these as open datasets in the methods chapter.

| Source | URL | Why it is the right next step | Why it is not in this catalog’s “download” list |
| :--- | :--- | :--- | :--- |
| OpenSAFELY | https://www.opensafely.org/ | Patient-level Kaplan–Meier checks of the B12, SABA, and statin-diabetes rules inside NHS primary care | Researcher approval, code runs in their environment, no row-level extract |
| CPRD | https://www.cprd.com/ | Same questions with a licensed primary-care extract | Paid / institutional licence |
| NHS SDE / TRE | via the relevant ICB or NHS England research data service | The legal home for any future identifiable linkage | Accredited environment only |
| UK Biobank | https://www.ukbiobank.ac.uk/ | Genotype plus long follow-up for SLCO1B1 and CYP2C19 | Application and fee |
| MIMIC-IV | https://physionet.org/content/mimiciv/ | Inpatient critical-care practice for methods practice | Credentialed, not population-representative of England primary care |
| Synthea | https://synthetichealth.github.io/synthea/ | Synthetic FHIR patients for pipeline tests | Synthetic. Apache 2.0. Safe for software tests. Useless as evidence |

Synthea is the only row in this section that is actually an open download, and it is synthetic. Use it to test the Medallion pipeline. Never cite it as a result.

---

## 10. What each new source changes in the current findings

| Finding already computed | Source that can confirm or retire it | Decision if the new source disagrees |
| :--- | :--- | :--- |
| COPD mean index 12.1 (2024) to 18.8 (2025); obesity 10.6 to 18.3 (2026) | NHSBSA EPD items for `R03AL08` and `A10BJ06` / `A10BX16` | If items are flat, drop the procurement story and keep a media story |
| 19–21 Sep 2026 lift of 1.8× to 3.0× on all eight diseases | GDELT news volume, same dates | If news is flat too, treat it as an index artefact and exclude the three days |
| Risk vs doctors r = −0.88; vs metabolic share r = 0.27 | WHO GHO vintage plus GBD prevalence | If prevalence, not search share, correlates with risk, say so and stop using search share as a burden feature |
| Ukraine anxiety 84%, CAD 0%, doctors 3.0, shortage index 91 | ACLED plus WHO and a humanitarian pharmacy source | Keep the “do not defund insulin” rule even if search share stays distorted |
| 79.9% of catalog items name India or China | UN Comtrade HS 29/30 UK imports | Replace 79.9% with the trade share, and say they measure different things |
| Salbutamol 21.8M items, severity 76, 52.6 hospitalisations / 10k py | EPD items plus OpenPrescribing SABA measure plus Yellow Card | The review rule (“more than 3 inhalers”) stands or falls on the OpenPrescribing measure, not on the curated hospitalisation cell |
| Metformin B12 2.1% to 18.6% | Cohort literature, then OpenSAFELY | Until then the rule is a prompt for a clinician, not a model label |
| CYP2C19 “about 28%” | CPIC allele frequencies by ancestry | Delete the single percentage |
| English queries −28, Spanish/Portuguese +20 | A longer Trends pull, plus Wikimedia pageviews by language | Small-n language groups stay directional only |
| UK wait 10.4 days vs high-income mean 6.5 | NHS appointments publication and OECD unmet-need / wait tables | If the official wait series disagrees, quote the official series |

---

## 11. Practical ingestion notes

- Store every new pull under something like `data/bronze/<source>/<vintage>/` and never overwrite it. The Medallion note in the consultancy report is the right pattern. The curated CSVs should move, conceptually, to a `reference/` folder so they are not mistaken for bronze facts.
- Add a `source_class` field with values `observed`, `official_statistic`, `spontaneous_report`, `modelled`, `curated_profile`.
- Keep Google’s 0–100 index out of any column that also stores a percentage incidence. The shared numeric look is how the September spike becomes a fake demand forecast.
- Prefer bulk files with a publication date over undocumented API snapshots. `pipeline/fetch_live_apis.py` is a client, not a citation.
- For the assignment’s provenance table, one row per source is enough: name, URL, licence, date accessed (14 November 2026 or later), grain, and the column it is allowed to update.

---

## 12. Short licence reminder

Open Government Licence covers the main NHSBSA, NHS Digital, and Fingertips products. US FDA, DailyMed, ClinVar, and PubChem are public domain. WHO, IHME, OECD, EMA, Google Trends, ACLED, and NICE each have their own terms. SIDER is CC BY-NC-SA and is a decade old. DrugBank, MedDRA, CPRD, VigiBase, and OpenSAFELY are not open downloads. When a figure in the curated CSVs cannot be tied to one of the rows above, label it as a project reference profile.
