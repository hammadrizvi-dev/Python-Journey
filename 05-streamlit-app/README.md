# 05 · Streamlit Interactive Retail Workbench

Interactive data application demonstrating Streamlit's top-to-bottom execution model, layout architecture, caching decorators, batched forms, session state callbacks, and Plotly integration on the US Superstore dataset (`9,994` rows).

## Concepts Demonstrated (Mapped to `docs/07_Streamlit_Instant_Recall_Guide.pdf`)

- **Layout Wireframe**: `st.set_page_config(layout="wide")` as line 1, `st.sidebar` filters, `st.columns(5)` KPI cards, and 4 `st.tabs` views.
- **Caching Split**: `@st.cache_data(ttl=3600)` for parsing the CSV DataFrame vs. `@st.cache_resource` for shared layout theme configuration.
- **Batching & State**: `with st.form("discount_cap_form"):` prevents heavy recomputation while dragging sliders; `st.session_state.saved_scenarios` persists scenario comparisons across re-runs with an `on_click` clear callback.
- **Editorial Theme**: Configured via [`.streamlit/config.toml`](.streamlit/config.toml) (`#115E59` Pine, `#C2410C` Terracotta, `#FAF8F5` Parchment).
- **Automated Verification**: Tested headlessly with `streamlit.testing.v1.AppTest` in [`tests/test_streamlit_app.py`](../tests/test_streamlit_app.py).

## Run Locally

```bash
streamlit run 05-streamlit-app/app.py
```

Companion walkthrough notebook: [`notebooks/01_streamlit_architecture_and_testing.ipynb`](notebooks/01_streamlit_architecture_and_testing.ipynb)
