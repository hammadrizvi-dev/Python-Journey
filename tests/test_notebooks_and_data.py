"""Repository-wide integrity tests for datasets, PDF guides, and executed notebooks."""

from __future__ import annotations

import json
from pathlib import Path

import nbformat
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_all_seven_pdf_guides_present() -> None:
    pdfs = sorted((ROOT / "docs").glob("*.pdf"))
    assert len(pdfs) == 7
    for pdf in pdfs:
        assert pdf.stat().st_size > 100_000


def test_all_notebooks_executed_and_error_free() -> None:
    notebooks = [
        nb
        for nb in sorted(ROOT.rglob("*.ipynb"))
        if ".venv" not in nb.parts and ".ipynb_checkpoints" not in nb.parts
    ]
    assert len(notebooks) == 16
    for nb_path in notebooks:
        nb = nbformat.read(nb_path, as_version=4)
        for idx, cell in enumerate(nb.cells):
            src = cell.get("source", "")
            assert "/content/" not in src, f"{nb_path.name} cell[{idx}] has Colab /content/ path"
            assert "C:\\" not in src and "D:\\" not in src, f"{nb_path.name} cell[{idx}] has hardcoded Windows path"
            if cell.cell_type == "code":
                assert cell.get("execution_count") is not None, f"{nb_path.name} cell[{idx}] is unexecuted"
                for out in cell.get("outputs", []):
                    assert out.get("output_type") != "error", f"{nb_path.name} cell[{idx}] has error output"


def test_core_datasets_and_fixtures_load_cleanly() -> None:
    assert len(pd.read_csv(ROOT / "data" / "superstore_sales.csv")) == 9994
    assert len(pd.read_csv(ROOT / "data" / "telco_customer_churn.csv")) == 7043
    assert len(pd.read_csv(ROOT / "data" / "titanic_train.csv")) == 891
    assert len(pd.read_csv(ROOT / "data" / "student_performance.csv")) == 100
    assert len(pd.read_csv(ROOT / "data" / "penguins.csv")) == 344
    assert len(pd.read_csv(ROOT / "data" / "smartphones.csv")) == 1020
    assert len(json.loads((ROOT / "data" / "api_orders_sample.json").read_text(encoding="utf-8"))) == 250
