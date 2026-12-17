# 02 · NumPy Numerical Computing & Vectorized Math

Companion guide: [`docs/02_NumPy_Instant_Recall_Guide.pdf`](../docs/02_NumPy_Instant_Recall_Guide.pdf)

## Executed Notebooks

| Notebook | Coverage | Key Dataset / Proof |
|---|---|---|
| [`01_ndarray_memory_indexing_and_views.ipynb`](notebooks/01_ndarray_memory_indexing_and_views.ipynb) | Contiguous C buffer vs Python `list` memory, `default_rng(42)`, `arange` vs `linspace`, 2D comma slicing, `.base` View vs Copy proofs, float/NaN traps | `penguins.csv` |
| [`02_broadcasting_axis_and_vectorized_ops.ipynb`](notebooks/02_broadcasting_axis_and_vectorized_ops.ipynb) | 3-step broadcasting rule, `axis=0` vs `axis=1`, `keepdims=True`, `np.where`, `np.select`, `np.clip`, `argsort`, `reshape(-1)`, `vstack`/`hstack`/`stack` | `penguins.csv` |
| [`03_linear_algebra_benchmarks_and_practice.ipynb`](notebooks/03_linear_algebra_benchmarks_and_practice.ipynb) | `@` vs `*`, cosine similarity, OLS regression from scratch via `np.linalg.solve`, 250k-float vectorization benchmark, 10 interview drills | `student_performance.csv` |
