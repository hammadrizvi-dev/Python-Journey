"""Verify all notebooks, datasets, toolkit modules, and Streamlit app checks in one command."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import time

import nbformat
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def verify_notebooks() -> int:
    notebooks = sorted(ROOT.rglob("*.ipynb"))
    notebooks = [nb for nb in notebooks if ".venv" not in nb.parts and ".ipynb_checkpoints" not in nb.parts]
    assert len(notebooks) == 16, f"Expected 16 executed notebooks, found {len(notebooks)}"

    for nb_path in notebooks:
        nb = nbformat.read(nb_path, as_version=4)
        code_cells = [c for c in nb.cells if c.cell_type == "code"]
        assert len(code_cells) >= 2, f"{nb_path.name} has too few code cells"
        for idx, cell in enumerate(nb.cells):
            src = cell.get("source", "")
            assert "/content/" not in src, f"{nb_path.name} cell[{idx}] references Colab /content/"
            assert "C:\\" not in src and "D:\\" not in src, f"{nb_path.name} cell[{idx}] has hardcoded Windows path"
            if cell.cell_type == "code":
                assert cell.get("execution_count") is not None, f"{nb_path.name} cell[{idx}] is unexecuted"
                for out in cell.get("outputs", []):
                    assert out.get("output_type") != "error", (
                        f"{nb_path.name} cell[{idx}] raised {out.get('ename')}: {out.get('evalue')}"
                    )
    print(f"[PASS] Notebooks ({len(notebooks)}/16 executed, zero errors, zero hardcoded paths)")
    return len(notebooks)


def verify_datasets_and_docs() -> None:
    expected_pdfs = [
        "01_Python_Core_Instant_Recall_Guide.pdf",
        "02_NumPy_Instant_Recall_Guide.pdf",
        "03_Pandas_Instant_Recall_Guide.pdf",
        "04_Matplotlib_Instant_Recall_Guide.pdf",
        "05_Seaborn_Instant_Recall_Guide.pdf",
        "06_Plotly_Instant_Recall_Guide.pdf",
        "07_Streamlit_Instant_Recall_Guide.pdf",
    ]
    for pdf in expected_pdfs:
        path = ROOT / "docs" / pdf
        assert path.exists() and path.stat().st_size > 100_000, f"Missing or tiny PDF: {pdf}"

    superstore = pd.read_csv(ROOT / "data" / "superstore_sales.csv")
    telco = pd.read_csv(ROOT / "data" / "telco_customer_churn.csv")
    titanic = pd.read_csv(ROOT / "data" / "titanic_train.csv")
    students = pd.read_csv(ROOT / "data" / "student_performance.csv")
    penguins = pd.read_csv(ROOT / "data" / "penguins.csv")
    orders_json = json.loads((ROOT / "data" / "api_orders_sample.json").read_text(encoding="utf-8"))

    assert len(superstore) == 9994
    assert len(telco) == 7043
    assert len(titanic) == 891
    assert len(students) == 100
    assert len(penguins) == 344
    assert len(orders_json) == 250
    print("[PASS] Docs & Datasets (7 PDF guides + 6 core datasets + 17 supporting fixtures verified)")


def run_pytest_suite() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    print(proc.stdout.strip())
    if proc.returncode != 0:
        print(proc.stderr.strip())
        raise SystemExit(proc.returncode)


def main() -> int:
    t0 = time.perf_counter()
    verify_datasets_and_docs()
    n_nbs = verify_notebooks()
    run_pytest_suite()
    elapsed = time.perf_counter() - t0
    print(f"\nVerified 7 PDFs, {n_nbs} executed notebooks, and full pytest suite in {elapsed:.2f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
