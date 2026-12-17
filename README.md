<div align="center">

# Python Journey

**Data engineering, numerical computing, Pandas pipelines, visualization, Streamlit apps, and applied EDA — consolidated in one CI-verified Python portfolio.**

![Python](https://img.shields.io/badge/Python_3.12-1C1917?style=flat-square&logo=python&logoColor=white)
![Data Stack](https://img.shields.io/badge/NumPy_%C2%B7_Pandas_%C2%B7_Streamlit-115E59?style=flat-square)
![Visuals](https://img.shields.io/badge/Matplotlib_%C2%B7_Seaborn_%C2%B7_Plotly-C2410C?style=flat-square)
![License: MIT](https://img.shields.io/badge/License-MIT-9F1239?style=flat-square)
[![Python Journey CI](https://github.com/hammadrizvi-dev/Python-Journey/actions/workflows/python-ci.yml/badge.svg)](https://github.com/hammadrizvi-dev/Python-Journey/actions/workflows/python-ci.yml)

</div>

---

![Python Engineering & Analytics Curriculum](assets/repo_roadmap.svg)

## Learning Modules (`01–05` — 12 Executed Notebooks + 7 Toolkit Utilities)

| Track | Scope & Key Techniques | Companion PDF | Folder |
|---|---|---|---|
| **01 · Python Core** | Containers & `O(1)` sets, `yield` streaming (`tracemalloc`), `@dataclass`, 6 pipeline traps + 7 zero-dependency stdlib utilities (`Counter`, sliding window, iterative JSON flattener, Nginx log parser, chunked CSV, regex PII sanitizer, UTC normalizer) | [`01_Python_Core_Instant_Recall_Guide.pdf`](docs/01_Python_Core_Instant_Recall_Guide.pdf) | [`01-python-core`](01-python-core/README.md) |
| **02 · NumPy** | Contiguous RAM layout & `strides`, `default_rng`, `.base` View vs Copy audits, 3-step broadcasting, `axis` & `keepdims`, `np.where`/`np.select`/`np.clip`, OLS via `np.linalg.solve`, 10 drills | [`02_NumPy_Instant_Recall_Guide.pdf`](docs/02_NumPy_Instant_Recall_Guide.pdf) | [`02-numpy`](02-numpy/README.md) |
| **03 · Pandas** | 30-sec dataset audit, CSV vs Parquet size benchmark, `loc`/`iloc`/`.query()`, Clinical Trials & Smartphone regex cleaning (`.str.extract`, `.assign()`), `agg` vs `transform`, `merge(validate="m:1")`, `.resample("ME")` & `.rolling()` | [`03_Pandas_Instant_Recall_Guide.pdf`](docs/03_Pandas_Instant_Recall_Guide.pdf) | [`03-pandas`](03-pandas/README.md) |
| **04 · Data Visualization** | Matplotlib OO `fig, ax` & `subplot_mosaic()`, `ax.twinx()`, `imshow()` heatmaps; Seaborn Axes-level vs Figure-level (`catplot`, `pairplot`, `jointplot`); Plotly `px` + `go` hybrid charts & HTML exports | [`04_Matplotlib`](docs/04_Matplotlib_Instant_Recall_Guide.pdf) · [`05_Seaborn`](docs/05_Seaborn_Instant_Recall_Guide.pdf) · [`06_Plotly`](docs/06_Plotly_Instant_Recall_Guide.pdf) | [`04-data-visualization`](04-data-visualization/README.md) |
| **05 · Streamlit App** | Interactive US Superstore Retail Margin Workbench with `@st.cache_data`, `st.sidebar`, `st.columns` KPIs, batched `st.form` discount-cap simulator, `st.session_state` log, `st.data_editor`, CSV export & `AppTest` | [`07_Streamlit_Instant_Recall_Guide.pdf`](docs/07_Streamlit_Instant_Recall_Guide.pdf) | [`05-streamlit-app`](05-streamlit-app/README.md) |

## End-to-End Case Studies (`06-projects/`)

| Case Study | Dataset & Scale | Verified Key Findings | Folder |
|---|---|---|---|
| **01 · Superstore Retail Analytics** | US Superstore (`9,994` lines / `5,009` orders) | `$2.30M` sales, `$286.4K` profit (`12.47%` margin); discounts `>20%` flip margins negative (`-15.3%` at `21–40%`, `-77.4%` above `40%`); RFM segmentation & yearly cohorts | [`01-superstore-retail-analytics`](06-projects/01-superstore-retail-analytics/README.md) |
| **02 · Telco Customer Churn** | IBM Telco (`7,043` accounts) | `26.54%` churn; `Month-to-month` (`42.7%`) vs `Two year` (`2.8%`); 5-Fold CV `LogisticRegression` reaches `0.8455 ± 0.0108` ROC-AUC | [`02-telco-churn-analytics`](06-projects/02-telco-churn-analytics/README.md) |
| **03 · Titanic Survival EDA** | Titanic (`891` train + `418` test) | `38.38%` survival (`96.8%` Class 1 female vs `13.5%` Class 3 male); `Title`, `Deck`, per-ticket `IndividualFare`, group median `Age` imputation | [`03-titanic-survival-eda`](06-projects/03-titanic-survival-eda/README.md) |
| **04 · Student Performance EDA** | Student Records (`100` rows) | `study_hours` (`r = 0.480`), `previous_marks` (`r = 0.462`), and `attendance` (`r = 0.388`) correlation analysis with `0` IQR outliers | [`04-student-performance-eda`](06-projects/04-student-performance-eda/README.md) |

## Architecture & Visual Benchmarks

![End-to-End Analytics Workflow](assets/pipeline_architecture.svg)

<p align="center">
  <img src="assets/performance_benchmarks.png" alt="Measured Python stdlib and NumPy benchmarks" width="840"><br><br>
  <img src="assets/eda_case_study_highlights.png" alt="Superstore discount margin cliff and Telco churn risk" width="840">
</p>

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'primaryColor': '#FAF8F5', 'primaryBorderColor': '#115E59', 'primaryTextColor': '#1C1917', 'lineColor': '#78716C', 'secondaryColor': '#F2EFE9', 'tertiaryColor': '#FFFFFF' }}}%%
flowchart LR
    A["data/ (23 CSV/JSON/Log Fixtures)"] --> B["01-python-core (Stdlib + Toolkit)"]
    B --> C["02-numpy (Vectorized Math & OLS)"]
    C --> D["03-pandas (Clean, Transform & TS)"]
    D --> E["04-data-visualization (Mpl · Sns · Plotly)"]
    D --> F["05-streamlit-app (Interactive Workbench)"]
    E --> G["06-projects (4 Capstone Case Studies)"]
    F --> H["scripts/verify_all.py & pytest CI"]
    G --> H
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

Clone and verify all **7 PDF guides**, **23 data fixtures**, **16 executed notebooks**, **7 stdlib toolkit modules**, and **headless Streamlit `AppTest` checks** in one command:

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

Maintained by [Hammad Rizvi](https://github.com/hammadrizvi-dev) · [Portfolio](https://hammadrizvi.tech/) · [MIT License](LICENSE)
