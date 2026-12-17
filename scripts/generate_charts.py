"""Generate high-DPI editorial PNG visual assets directly from live datasets and benchmarks."""

from __future__ import annotations

from pathlib import Path
import sys
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
ASSETS_DIR = ROOT / "assets"
TOOLKIT_DIR = ROOT / "01-python-core" / "toolkit"

if str(TOOLKIT_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLKIT_DIR))

import event_counter as ec  # noqa: E402
import sliding_window as sw  # noqa: E402

# Editorial Palette (Charcoal, Deep Pine, Burnt Terracotta, Stone, Warm Parchment)
PINE = "#115E59"
TERRACOTTA = "#C2410C"
PLUM = "#7E22CE"
CHARCOAL = "#1C1917"
STONE = "#78716C"
CREAM = "#FAF8F5"

plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": CREAM,
    "axes.edgecolor": "#D6D3D1",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.size": 10,
})


def build_toolkit_and_numpy_benchmark() -> dict[str, float]:
    ec_stats = ec.run_benchmark(n_events=30_000, n_unique=400, seed=7)
    sw_stats = sw.run_benchmark(n_points=50_000, window=500, seed=7)

    rng = np.random.default_rng(42)
    n = 250_000
    py_vals = list(rng.uniform(10.0, 500.0, size=n))
    np_vals = np.array(py_vals, dtype=np.float64)
    t0 = time.perf_counter()
    _ = [x * 1.18 + 12.5 for x in py_vals]
    py_ms = (time.perf_counter() - t0) * 1000.0
    t0 = time.perf_counter()
    _ = np_vals * 1.18 + 12.5
    np_ms = (time.perf_counter() - t0) * 1000.0
    np_speedup = py_ms / np_ms

    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.0), constrained_layout=True)

    # Panel 1: Event Counter
    b1 = axes[0].bar(
        ["List Scan\nO(n*k)", "dict.get()\nO(n)", "Counter()\nC-level"],
        [ec_stats["list_ms"], ec_stats["dict_ms"], ec_stats["counter_ms"]],
        color=[TERRACOTTA, STONE, PINE],
        width=0.52,
    )
    axes[0].bar_label(b1, fmt="%.2f ms", padding=3, fontsize=8.5, fontweight="bold")
    axes[0].set_ylim(0, ec_stats["list_ms"] * 1.2)
    axes[0].set_ylabel("Wall-Clock Time (ms)")
    axes[0].set_title(f"30k Event Counts ({ec_stats['speedup_vs_list']:.0f}x Speedup)")
    axes[0].grid(axis="y", ls="--", alpha=0.35)

    # Panel 2: Sliding Window
    b2 = axes[1].bar(
        ["Slice Re-Sum\nO(n*k)", "Running Sum\nO(n)"],
        [sw_stats["naive_ms"], sw_stats["sliding_ms"]],
        color=[TERRACOTTA, PINE],
        width=0.45,
    )
    axes[1].bar_label(b2, fmt="%.2f ms", padding=3, fontsize=8.5, fontweight="bold")
    axes[1].set_ylim(0, sw_stats["naive_ms"] * 1.22)
    axes[1].set_title(f"50k Rolling Mean ({sw_stats['speedup']:.1f}x Speedup)")
    axes[1].grid(axis="y", ls="--", alpha=0.35)

    # Panel 3: NumPy Vectorization
    b3 = axes[2].bar(
        ["Python List\nComprehension", "NumPy C-Loop\nndarray"],
        [py_ms, np_ms],
        color=[TERRACOTTA, PINE],
        width=0.45,
    )
    axes[2].bar_label(b3, fmt="%.2f ms", padding=3, fontsize=8.5, fontweight="bold")
    axes[2].set_ylim(0, py_ms * 1.22)
    axes[2].set_title(f"250k Floats Vectorized ({np_speedup:.1f}x Speedup)")
    axes[2].grid(axis="y", ls="--", alpha=0.35)

    fig.suptitle("Measured Python Stdlib & NumPy Performance Benchmarks", fontsize=12.5, fontweight="bold", color=CHARCOAL)
    out = ASSETS_DIR / "performance_benchmarks.png"
    fig.savefig(out, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return {
        "ec_list_ms": ec_stats["list_ms"],
        "ec_counter_ms": ec_stats["counter_ms"],
        "ec_speedup": ec_stats["speedup_vs_list"],
        "sw_naive_ms": sw_stats["naive_ms"],
        "sw_sliding_ms": sw_stats["sliding_ms"],
        "sw_speedup": sw_stats["speedup"],
        "np_py_ms": round(py_ms, 2),
        "np_vec_ms": round(np_ms, 2),
        "np_speedup": round(np_speedup, 1),
    }


def build_superstore_and_telco_highlights() -> None:
    orders = pd.read_csv(DATA_DIR / "superstore_sales.csv")
    orders["Discount Bucket"] = pd.cut(
        orders["Discount"],
        bins=[-0.01, 0.0, 0.20, 0.40, 1.0],
        labels=["0% (Full)", "1–20%", "21–40%", ">40%"],
    )
    disc_impact = (
        orders.groupby("Discount Bucket", observed=True, as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
        .assign(Margin_Pct=lambda d: (d["Profit"] / d["Sales"]) * 100)
    )

    telco = pd.read_csv(DATA_DIR / "telco_customer_churn.csv")
    telco["Churn_Flag"] = (telco["Churn"] == "Yes").astype(int)
    contract_churn = (
        telco.groupby("Contract", as_index=False)["Churn_Flag"]
        .mean()
        .assign(Churn_Pct=lambda d: d["Churn_Flag"] * 100)
        .sort_values("Churn_Pct", ascending=False)
    )

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.1), constrained_layout=True)

    b1 = axes[0].bar(
        disc_impact["Discount Bucket"].astype(str),
        disc_impact["Margin_Pct"],
        color=[PINE if m >= 0 else TERRACOTTA for m in disc_impact["Margin_Pct"]],
        width=0.5,
    )
    axes[0].axhline(0, color=CHARCOAL, lw=1.0)
    axes[0].bar_label(b1, fmt="%+.1f%%", padding=3, fontsize=9, fontweight="bold")
    axes[0].set_ylim(disc_impact["Margin_Pct"].min() - 10, disc_impact["Margin_Pct"].max() + 8)
    axes[0].set_ylabel("Realized Profit Margin (%)")
    axes[0].set_title("Superstore (9,994 rows): >20% Discounts Erode Margin")
    axes[0].grid(axis="y", ls="--", alpha=0.35)

    b2 = axes[1].bar(
        contract_churn["Contract"],
        contract_churn["Churn_Pct"],
        color=[TERRACOTTA, STONE, PINE],
        width=0.5,
    )
    axes[1].bar_label(b2, fmt="%.1f%%", padding=3, fontsize=9, fontweight="bold")
    axes[1].set_ylim(0, 52)
    axes[1].set_ylabel("Customer Churn Rate (%)")
    axes[1].set_title("Telco Churn (7,043 rows): Month-to-Month Risk")
    axes[1].grid(axis="y", ls="--", alpha=0.35)

    fig.suptitle("Applied EDA Highlights: Margin Leakage & Churn Risk", fontsize=12.5, fontweight="bold", color=CHARCOAL)
    out = ASSETS_DIR / "eda_case_study_highlights.png"
    fig.savefig(out, dpi=220, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    bench = build_toolkit_and_numpy_benchmark()
    build_superstore_and_telco_highlights()
    print("Generated editorial PNG charts in assets/:", bench)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
