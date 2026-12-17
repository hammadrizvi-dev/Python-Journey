<div align="center">

# Python Journey

**Python Core internals, standard-library data utilities, NumPy, Pandas, Matplotlib, Seaborn, Plotly, Streamlit, and 7 visual PDF guides — verified end-to-end.**

![Python](https://img.shields.io/badge/Python_3.12-1C1917?style=flat-square&logo=python&logoColor=white)
![Data Stack](https://img.shields.io/badge/NumPy_%C2%B7_Pandas_%C2%B7_Streamlit-115E59?style=flat-square)
![Visuals](https://img.shields.io/badge/Matplotlib_%C2%B7_Seaborn_%C2%B7_Plotly-C2410C?style=flat-square)
![License: MIT](https://img.shields.io/badge/License-MIT-9F1239?style=flat-square)
[![Python Journey CI](https://github.com/hammadrizvi-dev/Python-Journey/actions/workflows/python-ci.yml/badge.svg)](https://github.com/hammadrizvi-dev/Python-Journey/actions/workflows/python-ci.yml)

</div>

---

![Python Core, Libraries & Interactive Apps Track](assets/repo_roadmap.svg)

## Modules (`01–05` — 12 Executed Notebooks + 7 Toolkit Utilities)

| Track | Scope & Key Techniques | Companion PDF | Folder |
|---|---|---|---|
| **01 · Python Core** | Containers & `O(1)` sets, `yield` streaming (`tracemalloc`), `@dataclass`, 6 pipeline traps + 7 zero-dependency stdlib utilities (`Counter`, sliding window, iterative JSON flattener, Nginx log parser, chunked CSV, regex PII sanitizer, UTC normalizer) | [`01_Python_Core_Instant_Recall_Guide.pdf`](docs/01_Python_Core_Instant_Recall_Guide.pdf) | [`01-python-core`](01-python-core/README.md) |
| **02 · NumPy** | Contiguous RAM layout & `strides`, `default_rng`, `.base` View vs Copy audits, 3-step broadcasting, `axis` & `keepdims`, `np.where`/`np.select`/`np.clip`, OLS via `np.linalg.solve`, 10 drills | [`02_NumPy_Instant_Recall_Guide.pdf`](docs/02_NumPy_Instant_Recall_Guide.pdf) | [`02-numpy`](02-numpy/README.md) |
| **03 · Pandas** | 30-sec dataset audit, CSV vs Parquet size benchmark, `loc`/`iloc`/`.query()`, Clinical Trials & Smartphone regex cleaning (`.str.extract`, `.assign()`), `agg` vs `transform`, `merge(validate="m:1")`, `.resample("ME")` & `.rolling()` | [`03_Pandas_Instant_Recall_Guide.pdf`](docs/03_Pandas_Instant_Recall_Guide.pdf) | [`03-pandas`](03-pandas/README.md) |
| **04 · Data Visualization** | Matplotlib OO `fig, ax` & `subplot_mosaic()`, `ax.twinx()`, `imshow()` heatmaps; Seaborn Axes-level vs Figure-level (`catplot`, `pairplot`, `jointplot`); Plotly `px` + `go` hybrid charts & HTML exports | [`04_Matplotlib`](docs/04_Matplotlib_Instant_Recall_Guide.pdf) · [`05_Seaborn`](docs/05_Seaborn_Instant_Recall_Guide.pdf) · [`06_Plotly`](docs/06_Plotly_Instant_Recall_Guide.pdf) | [`04-data-visualization`](04-data-visualization/README.md) |
| **05 · Streamlit App** | Interactive US Superstore Retail Margin Workbench (`9,994` rows) with `@st.cache_data`, `st.sidebar`, `st.columns` KPIs, batched `st.form` discount-cap simulator, `st.session_state` log, `st.data_editor`, CSV export & `AppTest` | [`07_Streamlit_Instant_Recall_Guide.pdf`](docs/07_Streamlit_Instant_Recall_Guide.pdf) | [`05-streamlit-app`](05-streamlit-app/README.md) |

> **Looking for End-to-End Business EDA & Machine Learning Case Studies?**  
> Dedicated full-dataset projects (Superstore RFM & Margin Leakage, IBM Telco Churn Logistic Regression, Titanic Survival, and Student Performance) live in the companion repository **[`Data-Science-Journey`](https://github.com/hammadrizvi-dev/Data-Science-Journey)**.

## Architecture & Visual Benchmarks

![Python Stack Verification Workflow](assets/pipeline_architecture.svg)

<p align="center">
  <img src="assets/performance_benchmarks.png" alt="Measured Python stdlib and NumPy benchmarks" width="840"><br><br>
  <img src="assets/streamlit_workbench_preview.png" alt="Streamlit Retail Margin Workbench diagnostics and what-if simulation" width="840">
</p>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'primaryColor': '#FAF8F5', 'primaryBorderColor': '#115E59', 'primaryTextColor': '#1C1917', 'lineColor': '#78716C', 'secondaryColor': '#F2EFE9', 'tertiaryColor': '#FFFFFF' }}}%%
flowchart LR
    A["data/ (21 CSV/JSON/Log Fixtures)"] --> B["01-python-core (Stdlib + Toolkit)"]
    B --> C["02-numpy (Vectorized Math & OLS)"]
    C --> D["03-pandas (Clean, Transform & TS)"]
    D --> E["04-data-visualization (Mpl · Sns · Plotly)"]
    D --> F["05-streamlit-app (Interactive Workbench)"]
    E --> G["scripts/verify_all.py & pytest Gate"]
    F --> G
```

## Visual PDF Handbooks (`docs/`)

| # | Guide | Coverage | File |
|---|---|---|---|
| **01** | **Python Core for Data** | Container lookup speed, `yield` vs list RAM, `pathlib`/JSON, `@dataclass`, 6 pipeline traps | [`01_Python_Core_Instant_Recall_Guide.pdf`](docs/01_Python_Core_Instant_Recall_Guide.pdf) |
| **02** | **NumPy Visual Guide** | C-buffer `strides`, `default_rng`, View vs Copy rule, `axis` collapse, 3-step broadcasting, `linalg` | [`02_NumPy_Instant_Recall_Guide.pdf`](docs/02_NumPy_Instant_Recall_Guide.pdf) |
| **03** | **Pandas Visual Guide** | 30-sec audit, `loc` vs `iloc`, missing-data decision tree, `agg` vs `transform`, `merge`/`melt`, windows | [`03_Pandas_Instant_Recall_Guide.pdf`](docs/03_Pandas_Instant_Recall_Guide.pdf) |
| **04** | **Matplotlib Visual Guide** | 3-layer `Figure`/`Axes` hierarchy, chart flowchart, `subplot_mosaic`, `twinx`, `imshow`, export traps | [`04_Matplotlib_Instant_Recall_Guide.pdf`](docs/04_Matplotlib_Instant_Recall_Guide.pdf) |
| **05** | **Seaborn Visual Guide** | Figure-level vs Axes-level rule, 2×2 statistical gallery, `FacetGrid`, 6 Seaborn fixes | [`05_Seaborn_Instant_Recall_Guide.pdf`](docs/05_Seaborn_Instant_Recall_Guide.pdf) |
| **06** | **Plotly Visual Guide** | `px` vs `go` tree, 4 chainable `.update_*` methods, hover/facets/animation, dual-Y `make_subplots` | [`06_Plotly_Instant_Recall_Guide.pdf`](docs/06_Plotly_Instant_Recall_Guide.pdf) |
| **07** | **Streamlit Visual Guide** | Top-to-bottom re-run loop, layout wireframes, `cache_data` vs `cache_resource`, `session_state`, forms | [`07_Streamlit_Instant_Recall_Guide.pdf`](docs/07_Streamlit_Instant_Recall_Guide.pdf) |

## Quick Start & Verification

Clone and verify all **7 PDF guides**, **21 data fixtures**, **12 executed notebooks**, **7 stdlib toolkit modules**, and **headless Streamlit `AppTest` checks** in one command:

```bash
git clone https://github.com/hammadrizvi-dev/Python-Journey.git
cd Python-Journey
python -m venv .venv
# Linux/macOS: source .venv/bin/activate | Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/verify_all.py
```

Launch the interactive Streamlit workbench locally:

```bash
streamlit run 05-streamlit-app/app.py
```

Reference & practice companions: [`PYTHON_QUICK_REFERENCE.md`](PYTHON_QUICK_REFERENCE.md) · [`PRACTICE_BANK.md`](PRACTICE_BANK.md)

---

Maintained by [Hammad Rizvi](https://github.com/hammadrizvi-dev) · [Portfolio](https://hammadrizvi.tech/) · [Data-Science-Journey](https://github.com/hammadrizvi-dev/Data-Science-Journey) · [MIT License](LICENSE)
