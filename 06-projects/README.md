# 06 · End-to-End EDA & Machine Learning Case Studies

Four complete, self-contained notebooks working on downloaded real-world datasets under [`data/`](../data).

| Project | Dataset & Scale | Core Focus | Notebook |
|---|---|---|---|
| **01 · Superstore Retail Analytics** | US Superstore (`9,994` lines, `5,009` orders) | Sub-category P&L, >20% discount margin cliff, RFM segmentation, yearly cohort retention | [`superstore_retail_eda.ipynb`](01-superstore-retail-analytics/superstore_retail_eda.ipynb) |
| **02 · Telco Customer Churn** | IBM Telco Churn (`7,043` customers) | `TotalCharges` cleaning, contract/tenure survival patterns, 5-fold CV `LogisticRegression` risk drivers | [`telco_churn_eda.ipynb`](02-telco-churn-analytics/telco_churn_eda.ipynb) |
| **03 · Titanic Survival EDA** | Titanic Manifest (`891` train + `418` test) | `Title`, `FamilyType`, `Deck`, per-ticket `IndividualFare`, group median `Age` imputation, `Pclass × Sex` matrix | [`titanic_survival_eda.ipynb`](03-titanic-survival-eda/titanic_survival_eda.ipynb) |
| **04 · Student Performance EDA** | Student Academic Records (`100` rows) | Study tiers, Pearson correlations (`study_hours`, `previous_marks`, `attendance`), IQR outlier audit | [`student_performance_eda.ipynb`](04-student-performance-eda/student_performance_eda.ipynb) |
