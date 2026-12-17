# Case Study 03 · Titanic Passenger Survival & Feature Engineering EDA

End-to-end exploratory analysis on `data/titanic_train.csv` (`891` rows) and `data/titanic_test.csv` (`418` rows).

- **Feature Engineering:** Extracts passenger `Title`, maps `Cabin` `Deck`, builds `FamilySize` buckets (`Solo`, `Small 2–4`, `Large 5+`), imputes `Age` via `(Pclass, Sex)` group medians, and calculates true per-person `IndividualFare` across shared ticket IDs.
- **Key Findings:** Overall survival is `38.4%`, rising to `96.8%` for Class 1 female passengers vs `13.5%` for Class 3 male passengers, with small families (`2–4`) showing the highest survival rate (`57.9%`).
- **Notebook:** [`titanic_survival_eda.ipynb`](titanic_survival_eda.ipynb)
