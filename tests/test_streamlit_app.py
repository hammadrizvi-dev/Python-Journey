"""Headless tests for Streamlit analytics engine and AppTest UI execution."""

from __future__ import annotations

import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
APP_DIR = ROOT / "05-streamlit-app"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import analytics  # noqa: E402


def test_analytics_kpis_and_discount_simulation() -> None:
    df = analytics.load_superstore_data()
    assert len(df) == 9994
    kpis = analytics.compute_kpis(df)
    assert kpis["total_sales"] > 2_000_000
    assert kpis["total_profit"] > 250_000
    assert kpis["unique_orders"] > 4_000

    east = analytics.filter_orders(df, regions=["East"])
    assert set(east["Region"].unique()) == {"East"}

    sim = analytics.simulate_discount_cap(df, max_discount_pct=20.0, volume_elasticity_pct=-5.0)
    assert sim["orders_affected"] > 0
    assert sim["projected_profit"] > sim["baseline_profit"]


def test_streamlit_app_renders_and_submits_form_via_apptest() -> None:
    at = AppTest.from_file(str(APP_DIR / "app.py"), default_timeout=45)
    at.run()
    assert not at.exception, f"Streamlit app raised exception: {at.exception}"
    assert len(at.metric) >= 5
    assert "Retail Margin" in at.title[0].value

    at.button[0].click().run()
    assert not at.exception
    assert len(at.session_state["saved_scenarios"]) == 1
