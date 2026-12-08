# PharmaGuard combined analysis

This package contains **123,190 records from 13 source tables**, an executed Jupyter notebook, an offline HTML dashboard, **26 charts**, and **32 supporting tables**. The combined CSV preserves the original record grain and source provenance for each table.

## Open and rerun

1. Clone the repository with Git LFS installed. If the CSV is still an LFS pointer, run `git lfs pull --include="combined_analysis/combined_dataset.csv"` from the repository root.
2. Open [index.html](index.html) in a browser to explore the offline dashboard and chart gallery. Read [findings.md](findings.md) for the written summary.
3. Open [PharmaGuard_Combined_Analysis.ipynb](PharmaGuard_Combined_Analysis.ipynb) in Jupyter. Select a Python 3 kernel with pandas installed and choose **Run All** to recreate the outputs. Keep [combined_dataset.csv](combined_dataset.csv) beside the notebook. The full CSV is about 157 MB.

The notebook validates each record ID and source key before reconstructing the 13 tables from the JSON payloads. It then profiles completeness and duplicates, checks joins, and generates the visual and tabular outputs.

## Selected findings

- All eight worldwide search topics exceeded the notebook’s two-standard-deviation threshold on 19 September 2026. Google Trends indices measure relative search attention.
- The historical hospital sample contains 101,766 encounters. Of these, 11,357 (11.2%) carry the under-30-day readmission label. The median recorded stay was four days.
- The project matched 68 of 70 country profiles to populated World Bank observations and 67 to WHO observations. The selected observation year varies by country.

The descriptive analysis also covers regional query composition, language and intent, workforce capacity, medicine supply, and curated safety profiles. Project-supplied supply, safety and composite risk values require independent verification.

## Source attribution

- Beata Strack and colleagues, *Diabetes 130-US Hospitals for Years 1999–2008*, UCI Machine Learning Repository, CC BY 4.0. The project used the Kaggle mirror and repackaged the encounter records in the combined CSV. [UCI dataset and citation](https://archive.ics.uci.edu/dataset/296/diabetes%2B130-us%2Bhospitals%2Bfor%2Byears%2B1999-2008) · [Kaggle mirror](https://www.kaggle.com/datasets/brandao/diabetes)
- World Bank World Development Indicators, diabetes prevalence among ages 20–79, with the International Diabetes Federation as the indicator source. [Indicator SH.STA.DIAB.ZS](https://data.worldbank.org/indicator/SH.STA.DIAB.ZS)
- World Health Organization Global Health Observatory, medical doctors per 10,000 population, indicator HWF_0001. [WHO indicator](https://www.who.int/data/gho/data/indicators/indicator-details/GHO/medical-doctors-%28per-10-000-population%29) · [WHO data terms](https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions)
- Google Trends supplied the four search-interest exports. PharmaGuard supplied the reference profiles and derived tables. [Google Trends](https://trends.google.com/)
