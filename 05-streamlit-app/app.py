"""Interactive Retail Margin & Discount Workbench built with Streamlit + Plotly."""

from __future__ import annotations

from pathlib import Path
import sys

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Keep line 1 of Streamlit execution as set_page_config()
st.set_page_config(
    page_title="Superstore Margin & Discount Workbench",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from analytics import (  # noqa: E402
    DEFAULT_DATA_PATH,
    compute_kpis,
    filter_orders,
    load_superstore_data,
    simulate_discount_cap,
    summarize_monthly_trend,
    summarize_subcategories,
)

# Editorial palette: Deep Pine, Burnt Terracotta, Charcoal, Warm Stone (no generic blue/yellow)
PALETTE = {
    "pine": "#115E59",
    "terracotta": "#C2410C",
    "plum": "#7E22CE",
    "charcoal": "#1C1917",
    "stone": "#78716C",
    "sage": "#047857",
    "bg": "#FAF8F5",
}


@st.cache_data(ttl=3600)
def get_dataset(path_str: str):
    """Cache parsed CSV DataFrame so slider/filter interactions skip disk I/O."""
    return load_superstore_data(path_str)


@st.cache_resource
def get_chart_theme() -> dict[str, object]:
    """Cache static chart styling dictionary across all sessions."""
    return {
        "template": "plotly_white",
        "paper_bgcolor": "#FFFFFF",
        "plot_bgcolor": "#FFFFFF",
        "font": {"color": PALETTE["charcoal"]},
        "margin": {"l": 20, "r": 20, "t": 48, "b": 20},
    }


df = get_dataset(str(DEFAULT_DATA_PATH))
theme = get_chart_theme()

if "saved_scenarios" not in st.session_state:
    st.session_state.saved_scenarios = []


def clear_scenarios() -> None:
    st.session_state.saved_scenarios = []


# --- Sidebar Controls ---
with st.sidebar:
    st.header("Filter Slice")
    all_years = sorted(df["Order Year"].unique().tolist())
    sel_years = st.multiselect("Order Year", all_years, default=all_years)

    all_regions = sorted(df["Region"].unique().tolist())
    sel_regions = st.multiselect("Region", all_regions, default=all_regions)

    all_categories = sorted(df["Category"].unique().tolist())
    sel_categories = st.multiselect("Category", all_categories, default=all_categories)

    all_segments = sorted(df["Segment"].unique().tolist())
    sel_segments = st.multiselect("Customer Segment", all_segments, default=all_segments)

    st.divider()
    st.caption(
        "Dataset: US Superstore (9,994 line items). Filters re-slice the cached "
        "DataFrame without reloading disk storage."
    )

filtered = filter_orders(
    df,
    regions=sel_regions,
    categories=sel_categories,
    segments=sel_segments,
    years=sel_years,
)

st.title("Retail Margin & Discount Diagnostic Workbench")
st.markdown(
    "Explore revenue vs. profitability across regions and sub-categories, diagnose "
    "discount-driven margin erosion, and test discount cap scenarios."
)

if filtered.empty:
    st.warning("No orders match the active filter combination. Select at least one option in each sidebar filter.")
    st.stop()

kpis = compute_kpis(filtered)

# --- Top KPI Row ---
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Net Sales", f"${kpis['total_sales']:,.0f}")
c2.metric("Total Profit", f"${kpis['total_profit']:,.0f}", f"{kpis['margin_pct']:.1f}% margin")
c3.metric("Unique Orders", f"{kpis['unique_orders']:,}", f"{kpis['unique_customers']:,} customers")
c4.metric("Avg Discount", f"{kpis['avg_discount_pct']:.1f}%")
c5.metric("Loss-Making Orders", f"{kpis['loss_order_pct']:.1f}%")

tab_overview, tab_discount, tab_simulator, tab_data = st.tabs(
    ["Executive Trends", "Sub-Category & Discount Risk", "Discount Cap Simulator", "Data Explorer & Export"]
)

with tab_overview:
    trend = summarize_monthly_trend(filtered)
    fig_trend = go.Figure()
    fig_trend.add_trace(
        go.Bar(
            x=trend["Order Month"],
            y=trend["Sales"],
            name="Monthly Sales ($)",
            marker_color=PALETTE["pine"],
            opacity=0.85,
        )
    )
    fig_trend.add_trace(
        go.Scatter(
            x=trend["Order Month"],
            y=trend["Profit"],
            name="Monthly Profit ($)",
            mode="lines+markers",
            line={"color": PALETTE["terracotta"], "width": 2.5},
        )
    )
    fig_trend.update_layout(
        title="Monthly Sales vs. Realized Profit",
        hovermode="x unified",
        **theme,
    )
    st.plotly_chart(fig_trend, width="stretch")

    col_left, col_right = st.columns(2)
    with col_left:
        reg_summary = (
            filtered.groupby("Region", as_index=False)[["Sales", "Profit"]]
            .sum()
            .sort_values("Profit", ascending=False)
        )
        fig_reg = px.bar(
            reg_summary,
            x="Region",
            y=["Sales", "Profit"],
            barmode="group",
            title="Regional Sales vs. Profit",
            color_discrete_sequence=[PALETTE["pine"], PALETTE["terracotta"]],
        )
        fig_reg.update_layout(**theme)
        st.plotly_chart(fig_reg, width="stretch")

    with col_right:
        seg_summary = filtered.groupby("Segment", as_index=False)[["Sales", "Profit"]].sum()
        fig_seg = px.pie(
            seg_summary,
            names="Segment",
            values="Sales",
            hole=0.48,
            title="Sales Share by Segment",
            color_discrete_sequence=[PALETTE["pine"], PALETTE["terracotta"], PALETTE["plum"]],
        )
        fig_seg.update_layout(**theme)
        st.plotly_chart(fig_seg, width="stretch")

with tab_discount:
    sub_df = summarize_subcategories(filtered)
    sub_df["Status"] = sub_df["Profit"].apply(lambda p: "Profitable" if p >= 0 else "Loss-Making")

    fig_sub = px.bar(
        sub_df,
        x="Profit",
        y="Sub-Category",
        color="Status",
        orientation="h",
        hover_data={"Sales": ":,.0f", "Margin Pct": ":.1f", "Avg Discount %": ":.1f"},
        title="Sub-Category Profit Ranking (Red = Net Loss)",
        color_discrete_map={"Profitable": PALETTE["pine"], "Loss-Making": PALETTE["terracotta"]},
    )
    fig_sub.add_vline(x=0, line_dash="dash", line_color=PALETTE["charcoal"])
    fig_sub.update_layout(height=520, **theme)
    st.plotly_chart(fig_sub, width="stretch")

    bucket_df = (
        filtered.groupby("Discount Bucket", observed=True, as_index=False)
        .agg(Orders=("Order ID", "nunique"), Avg_Profit=("Profit", "mean"), Total_Profit=("Profit", "sum"))
    )
    fig_disc = px.bar(
        bucket_df,
        x="Discount Bucket",
        y="Total_Profit",
        text_auto=".2s",
        title="Profit Collapse Above 20% Discount",
        color="Total_Profit",
        color_continuous_scale=[PALETTE["terracotta"], "#E7E5E4", PALETTE["pine"]],
    )
    fig_disc.add_hline(y=0, line_dash="dot", line_color=PALETTE["charcoal"])
    fig_disc.update_layout(**theme)
    st.plotly_chart(fig_disc, width="stretch")

with tab_simulator:
    st.subheader("What-If Policy Simulator (`st.form` + `st.session_state`)")
    st.markdown(
        "Group controls in `st.form` so slider adjustments do not trigger unnecessary calculations until submitted."
    )

    with st.form("discount_cap_form"):
        f1, f2 = st.columns(2)
        cap_pct = f1.slider("Maximum Allowed Discount (%)", min_value=0, max_value=60, value=20, step=5)
        elasticity_pct = f2.slider(
            "Demand Change on Capped Orders (%)",
            min_value=-30,
            max_value=10,
            value=-5,
            step=1,
            help="Expected unit-volume sensitivity when heavy discounts are removed.",
        )
        submitted = st.form_submit_button("Run Scenario Simulation", type="primary")

    if submitted:
        sim = simulate_discount_cap(filtered, max_discount_pct=cap_pct, volume_elasticity_pct=elasticity_pct)
        st.session_state.saved_scenarios.append(
            {
                "Discount Cap %": cap_pct,
                "Demand Impact %": elasticity_pct,
                "Affected Lines": sim["orders_affected"],
                "Baseline Profit ($)": sim["baseline_profit"],
                "Projected Profit ($)": sim["projected_profit"],
                "Net Profit Delta ($)": sim["profit_delta"],
            }
        )
        s1, s2, s3 = st.columns(3)
        s1.metric("Lines Affected", f"{sim['orders_affected']:,}")
        s2.metric("Projected Profit", f"${sim['projected_profit']:,.0f}", f"${sim['profit_delta']:+,.0f} vs baseline")
        s3.metric("Projected Sales", f"${sim['projected_sales']:,.0f}")

    if st.session_state.saved_scenarios:
        st.markdown("#### Saved Scenario Comparison Log")
        st.dataframe(st.session_state.saved_scenarios, width="stretch")
        st.button("Clear Scenario Log", on_click=clear_scenarios)

with tab_data:
    st.subheader("Interactive Slice Editor & CSV Export")
    preview_cols = [
        "Order ID",
        "Order Date",
        "Region",
        "Segment",
        "Category",
        "Sub-Category",
        "Sales",
        "Quantity",
        "Discount",
        "Profit",
    ]
    edited_slice = st.data_editor(
        filtered[preview_cols].head(200),
        width="stretch",
        num_rows="fixed",
        key="superstore_editor",
    )
    csv_bytes = edited_slice.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Visible Slice (CSV)",
        data=csv_bytes,
        file_name="superstore_filtered_slice.csv",
        mime="text/csv",
    )
