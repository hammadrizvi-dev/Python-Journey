# Case Study 02 · IBM Telco Customer Churn Diagnostics & Baseline Model

Diagnostic EDA and interpretable risk modeling on **7,043 customer accounts** (`data/telco_customer_churn.csv`, `26.54%` baseline churn).

- **Data Hygiene:** Coerces string `TotalCharges` blanks (11 brand-new `tenure == 0` subscribers) safely without dropping valid accounts.
- **Key Findings:** `Month-to-month` contracts churn at `42.7%` vs `2.8%` for `Two year` contracts; customers paying via `Electronic check` and early-tenure subscribers (`<12` months) show highest risk.
- **Baseline Model:** Scikit-Learn `ColumnTransformer` + `StandardScaler` + `OneHotEncoder` + `LogisticRegression` verified with 5-fold cross-validated `ROC-AUC` and driver log-odds chart.
- **Notebook:** [`telco_churn_eda.ipynb`](telco_churn_eda.ipynb)
