"""Data loading, KPI metrics, cohort summaries, and what-if simulation for the Streamlit workbench."""

from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = ROOT / "data" / "superstore_sales.csv"


def load_superstore_data(csv_path: Path | str = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load Superstore sales CSV and derive clean date and margin columns."""
    df = pd.read_csv(csv_path, encoding="utf-8")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Margin Pct"] = (df["Profit"] / df["Sales"].replace(0, pd.NA)) * 100.0
    df["Discount Bucket"] = pd.cut(
        df["Discount"],
        bins=[-0.01, 0.0, 0.20, 0.40, 1.0],
        labels=["0% (Full Price)", "1%–20%", "21%–40%", ">40% (Heavy)"],
    )
    return df


def filter_orders(
    df: pd.DataFrame,
    regions: list[str] | None = None,
    categories: list[str] | None = None,
    segments: list[str] | None = None,
    years: list[int] | None = None,
) -> pd.DataFrame:
    """Filter orders cleanly without mutating the cached DataFrame."""
    mask = pd.Series(True, index=df.index)
    if regions:
        mask &= df["Region"].isin(regions)
    if categories:
        mask &= df["Category"].isin(categories)
    if segments:
        mask &= df["Segment"].isin(segments)
    if years:
        mask &= df["Order Year"].isin(years)
    return df.loc[mask].copy()


def compute_kpis(df: pd.DataFrame) -> dict[str, float | int]:
    """Compute top-line executive metrics for the filtered slice."""
    if df.empty:
        return {
            "total_sales": 0.0,
            "total_profit": 0.0,
            "margin_pct": 0.0,
            "unique_orders": 0,
            "unique_customers": 0,
            "avg_discount_pct": 0.0,
            "loss_order_pct": 0.0,
        }
    total_sales = float(df["Sales"].sum())
    total_profit = float(df["Profit"].sum())
    margin_pct = (total_profit / total_sales * 100.0) if total_sales > 0 else 0.0
    order_profit = df.groupby("Order ID")["Profit"].sum()
    loss_order_pct = float((order_profit < 0).mean() * 100.0) if len(order_profit) else 0.0

    return {
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "margin_pct": round(margin_pct, 2),
        "unique_orders": int(df["Order ID"].nunique()),
        "unique_customers": int(df["Customer ID"].nunique()),
        "avg_discount_pct": round(float(df["Discount"].mean() * 100.0), 2),
        "loss_order_pct": round(loss_order_pct, 2),
    }


def summarize_monthly_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate monthly sales, profit, and order count sorted chronologically."""
    if df.empty:
        return pd.DataFrame(columns=["Order Month", "Sales", "Profit", "Orders", "Margin Pct"])
    trend = (
        df.groupby("Order Month", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .sort_values("Order Month")
    )
    trend["Margin Pct"] = (trend["Profit"] / trend["Sales"].replace(0, pd.NA)) * 100.0
    return trend


def summarize_subcategories(df: pd.DataFrame) -> pd.DataFrame:
    """Rank sub-categories by profit and sales for margin diagnostics."""
    if df.empty:
        return pd.DataFrame(columns=["Category", "Sub-Category", "Sales", "Profit", "Avg Discount", "Margin Pct"])
    sub = (
        df.groupby(["Category", "Sub-Category"], as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Avg_Discount=("Discount", "mean"),
            Quantity=("Quantity", "sum"),
        )
        .sort_values("Profit", ascending=True)
    )
    sub["Margin Pct"] = (sub["Profit"] / sub["Sales"].replace(0, pd.NA)) * 100.0
    sub["Avg Discount %"] = (sub["Avg_Discount"] * 100.0).round(1)
    return sub


def simulate_discount_cap(
    df: pd.DataFrame,
    max_discount_pct: float,
    volume_elasticity_pct: float = 0.0,
) -> dict[str, float]:
    """Estimate profit impact if discounts are capped at max_discount_pct.

    Uses implied pre-discount gross sales = Sales / (1 - Discount) and keeps unit
    cost fixed: Cost = Sales - Profit. Adjusting discount changes realized Sales
    while Cost adjusts only by volume elasticity.
    """
    if df.empty:
        return {
            "baseline_sales": 0.0,
            "baseline_profit": 0.0,
            "projected_sales": 0.0,
            "projected_profit": 0.0,
            "profit_delta": 0.0,
            "orders_affected": 0,
        }

    cap = max(0.0, min(max_discount_pct / 100.0, 0.80))
    work = df.loc[df["Discount"] < 0.99].copy()
    affected_mask = work["Discount"] > cap
    gross_sales = work["Sales"] / (1.0 - work["Discount"])
    unit_cost = work["Sales"] - work["Profit"]

    new_discount = work["Discount"].clip(upper=cap)
    vol_factor = 1.0 + (volume_elasticity_pct / 100.0) * affected_mask.astype(float)
    projected_sales = (gross_sales * (1.0 - new_discount) * vol_factor).sum()
    projected_cost = (unit_cost * vol_factor).sum()
    projected_profit = float(projected_sales - projected_cost)

    base_sales = float(work["Sales"].sum())
    base_profit = float(work["Profit"].sum())
    return {
        "baseline_sales": round(base_sales, 2),
        "baseline_profit": round(base_profit, 2),
        "projected_sales": round(float(projected_sales), 2),
        "projected_profit": round(projected_profit, 2),
        "profit_delta": round(projected_profit - base_profit, 2),
        "orders_affected": int(affected_mask.sum()),
    }
