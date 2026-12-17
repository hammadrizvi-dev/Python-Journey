# Python, NumPy, Pandas & Visualization Practice Bank (40 Prompts)

A self-check interview & engineering problem bank mapped to modules `01–06` and the datasets under [`data/`](data/). Solve each prompt cleanly without copying solutions blindly, then verify your logic against the executed notebooks.

---

## Part A · Python Core & Stdlib Engineering (`01-python-core`)

1. Write a `yield` generator that streams an Nginx log file line-by-line and counts `5xx` errors per route in `O(1)` memory (`data/nginx_access_sample.log`).
2. Given `15,000` customer IDs and `4,000` lookup probes, implement membership checks using a `list` vs a `set` and explain the big-O complexity tradeoff.
3. Implement an **iterative stack** JSON flattener that handles nesting depth `> 1,200` without hitting Python's `RecursionError` (`data/api_orders_sample.json`).
4. Add a circular-reference guard (`active_ids` set) to both recursive and iterative flatteners so cyclic payloads raise `ValueError`.
5. Normalize mixed timestamps (`"2026-12-09T09:30:00+05:30"`, `"09/12/2026 09:30"`, Unix ms `1796788800000`, negative epoch `-86400`) into `YYYY-MM-DDTHH:MM:SSZ`.
6. Write a constant-RAM chunked CSV aggregator (`chunk_size=1000`) and verify peak heap memory using `tracemalloc`.
7. Build a regex sanitizer that normalizes Indian phone variants (`098765...`, `+91 98765-...`), masks emails (`h***d@example.com`), and skips invalid rows safely.
8. Refactor a function with a mutable default list `def add_item(x, buf=[]):` and explain why calling it twice leaks state.

## Part B · NumPy Vectorization & Linear Algebra (`02-numpy`)

9. Compare byte footprints of a `100,000`-element Python `list` vs `np.int64` and `np.int32` arrays.
10. Demonstrate with `.base is a` which indexing operations create a **View** vs a **Copy** on `data/penguins.csv`.
11. Given raw matrix `X` (`344 × 4`) containing `NaN`s, impute missing cells with per-column `np.nanmean` using `np.where` + broadcasting.
12. Standardize every feature column (`Z = (X - mean) / std`) in one expression using `keepdims=True`.
13. Fix a `(3, 4) + (3,)` broadcasting `ValueError` using `np.newaxis`.
14. Classify numeric arrays into 3 tiers cleanly using `np.select()` without Python loops.
15. Compute a `3 × 3` pairwise Euclidean distance matrix from `(N, 2)` coordinates using broadcasting alone.
16. Implement numerically stable `softmax(logits)` that handles logits around `1000.0` without `inf`/`NaN` overflow.
17. Fit Ordinary Least Squares linear weights on `data/student_performance.csv` using `np.linalg.solve(X.T @ X, X.T @ y)`.
18. Write a vectorized 9×9 Sudoku board validator checking every row, column, and 3×3 sub-box.

## Part C · Pandas Data Cleaning, GroupBy & Time Series (`03-pandas`)

19. Detect why `TotalCharges` in `data/telco_customer_churn.csv` loads as non-numeric and convert blank strings safely with `pd.to_numeric(..., errors="coerce")`.
20. Benchmark CSV vs Parquet file size and read/write latency on `data/superstore_sales.csv`.
21. Explain with an example why `df.loc[0:3]` returns 4 rows while `df.iloc[0:3]` returns 3 rows.
22. Flatten messy `treatments.csv` and `treatments_cut.csv` by stacking with `concat`, melting wide drug columns (`auralin`, `novodra`), and parsing `"41u - 48u"` into integer columns.
23. Extract `brand`, integer `price_inr`, `ram_gb`, `storage_gb`, `battery_mah`, and `has_5g` from `data/smartphones.csv` using vectorized `.str.extract()`.
24. Compute Category mean sales and broadcast it back onto all `9,994` Superstore rows using `.groupby(...).transform("mean")`.
25. Perform a `left` merge with `validate="m:1"` and explain what bug it catches.
26. Convert `data/flights.csv` from long format to wide `month × year` matrix via `pivot_table`, then melt it back to long format.
27. Resample Superstore daily sales to monthly totals (`.resample("ME").sum()`), add a 3-month rolling average, and compute month-over-month `%` growth with `.shift(1)`.
28. Write a single parenthesized `.assign().query()` pipeline without temporary DataFrames or `inplace=True`.

## Part D · Visualization & Streamlit (`04-data-visualization`, `05-streamlit-app`)

29. Build a `subplot_mosaic([["top", "top"], ["left", "right"]])` Matplotlib figure with `constrained_layout=True`, hidden top/right spines, and a dual-Y `ax.twinx()` chart.
30. Explain why calling `plt.show()` before `fig.savefig()` produces a blank PNG, and why `plt.close(fig)` prevents RAM leaks in loops.
31. Build a `2 × 2` Seaborn dashboard inside `plt.subplots()` using `ax=axes[r, c]`, and explain why `sns.displot(..., ax=ax)` raises `TypeError`.
32. Fix `df.corr()` failing on string columns in Pandas 2.x/3.x and replace deprecated `ci=None` in Seaborn.
33. Build a hybrid Plotly figure starting with `px.bar(..., barmode="group")`, overlaying a `go.Scatter` target trace, and formatting unified hover tooltips (`hovermode="x unified"`).
34. Export an animated Plotly Gapminder scatter chart (`animation_frame="year"`) to standalone HTML.
35. Structure a Streamlit dashboard using `st.set_page_config(layout="wide")`, `@st.cache_data`, `st.sidebar`, `st.columns`, `st.tabs`, and `st.download_button`.
36. Batch multiple Streamlit sliders inside `st.form()` and track historical runs in `st.session_state` tested via `AppTest`.

## Part E · Case Study & Interview Synthesis (`06-projects`)

37. In US Superstore (`9,994` lines), prove mathematically at which discount threshold realized profit margins turn negative.
38. Build a `Recency–Frequency–Monetary` (RFM) customer segmentation table and yearly cohort retention matrix on Superstore orders.
39. On IBM Telco Churn (`7,043` customers), train a cross-validated `LogisticRegression` pipeline (`StandardScaler` + `OneHotEncoder`) and extract the top retention vs. churn log-odds drivers.
40. On Titanic (`891` rows), explain why dividing `Fare` by per-ticket passenger count (`IndividualFare`) fixes fare distortion for traveling families.
