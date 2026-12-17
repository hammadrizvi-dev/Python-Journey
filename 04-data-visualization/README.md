# 04 · Data Visualization (Matplotlib · Seaborn · Plotly)

Companion guides:
- [`docs/04_Matplotlib_Instant_Recall_Guide.pdf`](../docs/04_Matplotlib_Instant_Recall_Guide.pdf)
- [`docs/05_Seaborn_Instant_Recall_Guide.pdf`](../docs/05_Seaborn_Instant_Recall_Guide.pdf)
- [`docs/06_Plotly_Instant_Recall_Guide.pdf`](../docs/06_Plotly_Instant_Recall_Guide.pdf)

## Executed Notebooks & HTML Dashboards

| Notebook | Coverage | Datasets Used |
|---|---|---|
| [`01_matplotlib_oo_architecture_and_layouts.ipynb`](notebooks/01_matplotlib_oo_architecture_and_layouts.ipynb) | Object-Oriented `fig, ax` anatomy, 2×2 gallery, `subplot_mosaic()`, dual `ax.twinx()`, annotated `imshow()` heatmap, high-DPI export order | `sharma-kohli.csv`, `batter.csv`, `penguins.csv`, `superstore_sales.csv` |
| [`02_seaborn_statistical_eda_and_facets.ipynb`](notebooks/02_seaborn_statistical_eda_and_facets.ipynb) | Axes-level 2×2 dashboard (`ax=axes[r, c]`) vs Figure-level (`catplot`, `pairplot(corner=True)`, `jointplot(kind="hex")`), all 6 classic Seaborn traps fixed offline | `penguins.csv`, `tips.csv`, `student_performance.csv` |
| [`03_plotly_interactive_dashboards.ipynb`](notebooks/03_plotly_interactive_dashboards.ipynb) | `px` + `go` hybrid traces, 4 chainable `.update_*` methods, `hovermode="x unified"`, Gapminder `animation_frame="year"`, dual-Y `make_subplots()`, HTML dashboard exports in [`exports/`](exports/) | `superstore_sales.csv`, `gapminder.csv` |
