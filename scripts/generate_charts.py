"""Generate high-DPI editorial PNG charts for Python-Journey from live benchmarks and Streamlit analytics."""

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
APP_DIR = ROOT / "05-streamlit-app"

for p in (TOOLKIT_DIR, APP_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import analytics  # noqa: E402
import event_counter as ec  # noqa: E402
import sliding_window as sw  # noqa: E402

PINE = "#115E59"
TERRACOTTA = "#C2410C"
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
    fig.savefig(ASSETS_DIR / "performance_benchmarks.png", dpi=220, bbox_inches="tight")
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


def build_workbench_simulation_chart() -> None:
    df = analytics.load_superstore_data()
    sub = analytics.summarize_subcategories(df)
    extreme = pd.concat([sub.head(4), sub.tail(4)])

    caps = list(range(0, 55, 5))
    deltas = [
        analytics.simulate_discount_cap(df, max_discount_pct=float(c), volume_elasticity_pct=-5.0)["profit_delta"] / 1000.0
        for c in caps
    ]

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.1), constrained_layout=True)

    b1 = axes[0].barh(
        extreme["Sub-Category"],
        extreme["Profit"] / 1000.0,
        color=[TERRACOTTA if p < 0 else PINE for p in extreme["Profit"]],
        height=0.58,
    )
    axes[0].axvline(0, color=CHARCOAL, lw=1.0)
    axes[0].bar_label(b1, fmt="%+.1fK", padding=3, fontsize=8.5, fontweight="bold")
    axes[0].set_xlim(extreme["Profit"].min() / 1000 * 1.75, extreme["Profit"].max() / 1000 * 1.25)
    axes[0].set_xlabel("Cumulative Profit ($K)")
    axes[0].set_title("Streamlit Diagnostics: Sub-Category Profit Extremes")

    b2 = axes[1].bar(
        [f"{c}%" for c in caps],
        deltas,
        color=[PINE if d >= 0 else TERRACOTTA for d in deltas],
        width=0.56,
    )
    axes[1].axhline(0, color=CHARCOAL, lw=1.0)
    axes[1].bar_label(b2, fmt="%+.0fK", padding=3, fontsize=8)
    axes[1].set_ylim(0, max(deltas) * 1.15)
    axes[1].set_xlabel("Max Allowed Discount Cap (%) with -5% Volume Sensitivity")
    axes[1].set_ylabel("Projected Profit Delta ($K)")
    axes[1].set_title("Streamlit What-If Simulator: Discount Cap Profit Lift")
    axes[1].grid(axis="y", ls="--", alpha=0.35)

    fig.suptitle("Streamlit Retail Workbench Analytics Preview (US Superstore · 9,994 Rows)", fontsize=12, fontweight="bold", color=CHARCOAL)
    fig.savefig(ASSETS_DIR / "streamlit_workbench_preview.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for stale in ("eda_case_study_highlights.png",):
        (ASSETS_DIR / stale).unlink(missing_ok=True)
    bench = build_toolkit_and_numpy_benchmark()
    build_workbench_simulation_chart()
    print("Generated Python-Journey charts:", bench)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
