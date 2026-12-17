# Case Study 01 · Superstore Retail Margin, Discount Cliff & RFM Segmentation

Analysis of **9,994 US Superstore order line items** (`data/superstore_sales.csv`, 2014–2017) diagnosing why 20.4% of orders lose money despite growing top-line revenue.

- **Key Findings:** Discounting above `20%` flips realized margins deeply negative, while sub-categories `Tables`, `Bookcases`, and `Supplies` drive cumulative operating losses.
- **Methods:** Sub-category P&L ranking, discount-tier elasticity diagnostics, `Recency–Frequency–Monetary` quantile segmentation (`Champions`, `Loyal`, `Potential`, `At-Risk`), and yearly acquisition cohort retention.
- **Notebook:** [`superstore_retail_eda.ipynb`](superstore_retail_eda.ipynb)
