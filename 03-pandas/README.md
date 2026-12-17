# 03 · Pandas Tabular Analytics, Cleaning & Pipelines

Companion guide: [`docs/03_Pandas_Instant_Recall_Guide.pdf`](../docs/03_Pandas_Instant_Recall_Guide.pdf)

## Executed Notebooks

| Notebook | Coverage | Datasets Used |
|---|---|---|
| [`01_inspection_loc_iloc_and_filtering.ipynb`](notebooks/01_inspection_loc_iloc_and_filtering.ipynb) | 30-second audit (`shape`, `sample`, `info`, `isna`), CSV vs Parquet benchmark, `.loc` vs `.iloc` vs `.query("@var")`, `SettingWithCopy` prevention | `telco_customer_churn.csv`, `superstore_sales.csv` |
| [`02_data_cleaning_clinical_and_smartphones.ipynb`](notebooks/02_data_cleaning_clinical_and_smartphones.ipynb) | Clinical trials tidying (`melt`, `concat`, `merge`), scraped smartphone regex feature extraction (`.str.extract`, `Int64`, immutable `.assign()` pipelines) | `patients.csv`, `treatments.csv`, `treatments_cut.csv`, `adverse_reactions.csv`, `smartphones.csv` |
| [`03_groupby_merge_reshaping_and_timeseries.ipynb`](notebooks/03_groupby_merge_reshaping_and_timeseries.ipynb) | Named `agg()` vs `transform("mean")`, `merge(validate="m:1")`, `pivot_table`/`melt`/`crosstab`, `.resample("ME")`, `.rolling(3)`, `.shift(1)`, 10 interview challenges | `superstore_sales.csv`, `flights.csv`, `telco_customer_churn.csv` |
