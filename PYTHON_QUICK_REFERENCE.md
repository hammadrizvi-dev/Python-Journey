# Python Data Stack Quick Reference (80/20 Sheet)

Compact terminal-ready summary of the core patterns across all 7 Instant-Recall PDF guides in [`docs/`](docs/).

---

## 1. Python Core Internals & Streams
- **Lookup complexity:** `x in list` is `O(n)`; convert once via `valid = set(items)` for `O(1)` membership checks.
- **Safe dict merge & lookup:** `merged = defaults | overrides`; `d.get(k, 0)`.
- **Constant-RAM file streams:** Use `yield` generators or `(f(row) for row in f)` instead of loading huge CSV/JSONL files into lists.
- **Pipeline traps to avoid:** Never use mutable defaults (`def f(buf=None):`), never use `b = a` expecting a clone (`copy.deepcopy`), always check `if x is None:`, never mutate a list while looping over it, and never write bare `except:`.

## 2. NumPy Vectorization & Broadcasting
- **Modern RNG:** `rng = np.random.default_rng(42)` (`rng.integers`, `rng.normal`, `rng.choice`).
- **View vs. Copy:** Slicing `a[0:2, 1:3]` and `a.T` return **views** (`.base is a`); boolean masks `a[a > 5]` and fancy indexing `a[[0, 2]]` return **copies** (`.base is None`).
- **Axis collapse:** `axis=0` collapses rows (per-column metric); `axis=1` collapses columns (per-row metric). Pass `keepdims=True` before subtracting group means.
- **Matrix math:** Use `@` for matrix multiply (`*` is element-wise) and `np.linalg.solve(A, b)` over `inv(A) @ b`.

## 3. Pandas Cleaning & Tabular Transforms
- **30-sec inspection:** `df.shape`, `df.sample(5)`, `df.info()`, `df.isna().sum()`, `df.describe()`, `col.value_counts(dropna=False)`.
- **Label vs. position:** `.loc[0:3, ["col"]]` is inclusive on labels; `.iloc[0:3, 0:2]` is exclusive on integer positions.
- **Speed ladder:** Vectorized arithmetic / `.str` / `.dt` > `np.where` / `np.select` > `Series.map(dict)` > `.apply(axis=1)` (avoid `iterrows()`).
- **GroupBy rule:** `.agg(...)` shrinks to 1 row per group; `.transform(...)` keeps original row count for feature engineering.
- **Safe joins:** `pd.merge(orders, users, on="user_id", how="left", validate="m:1")` catches silent duplicate-key explosions.

## 4. Visualization (Matplotlib · Seaborn · Plotly)
- **Matplotlib OO default:** Start with `fig, ax = plt.subplots(figsize=(8, 4), constrained_layout=True)`, call `ax.set_*`, `fig.savefig(..., dpi=300, bbox_inches="tight")` **before** `plt.show()`, and `plt.close(fig)` inside loops.
- **Seaborn rule:** Axes-level plots (`histplot`, `boxplot`, `regplot`, `heatmap`) accept `ax=ax`; Figure-level plots (`displot`, `catplot`, `pairplot`, `jointplot`) create their own `FacetGrid` and reject `ax=`. Always pass `df.corr(numeric_only=True)` and `errorbar=None`.
- **Plotly hybrid:** Build fast with `px.*`, then chain `.update_layout(hovermode="x unified")`, `.update_traces()`, `.update_xaxes()`, `.update_yaxes()`, and `.add_trace(go.Scatter(...))`. Use `barmode="group"` when comparing bars side by side.

## 5. Streamlit Apps
- Place `st.set_page_config(layout="wide")` as the very first `st.*` call.
- Use `@st.cache_data(ttl=...)` for serializable DataFrames/queries and `@st.cache_resource` for ML models or DB connections.
- Batch sliders inside `with st.form(...):`, persist cross-click history in `st.session_state`, and verify UI behavior headlessly with `streamlit.testing.v1.AppTest`.
