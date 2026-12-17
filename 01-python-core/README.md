# 01 · Python Core for Data & Stdlib Engineering

Companion guide: [`docs/01_Python_Core_Instant_Recall_Guide.pdf`](../docs/01_Python_Core_Instant_Recall_Guide.pdf)

## Executed Notebooks

| Notebook | Coverage | Key Dataset / Fixture |
|---|---|---|
| [`01_containers_comprehensions_and_complexity.ipynb`](notebooks/01_containers_comprehensions_and_complexity.ipynb) | `list`/`tuple`/`set`/`dict`, `Counter`, `defaultdict`, `O(n)` vs `O(1)` lookup benchmark, comprehensions, `enumerate`, `zip(strict=True)`, starred unpacking, 6 drills | `superstore_sales.csv`, `api_orders_sample.json` |
| [`02_file_io_json_generators_oop_and_traps.ipynb`](notebooks/02_file_io_json_generators_oop_and_traps.ipynb) | `pathlib.Path`, `yield` generator `tracemalloc` proof, `@dataclass`, specific error handling, integration with toolkit modules, all 6 classic traps proven | `nginx_access_sample.log`, `api_orders_sample.json` |

## Standard-Library Toolkit ([`toolkit/`](toolkit/README.md))

Seven zero-dependency modules (`event_counter`, `sliding_window`, `nested_flattener`, `web_log_parser`, `chunked_csv_processor`, `regex_sanitizer`, `utc_normalizer`) verified by [`tests/test_toolkit.py`](../tests/test_toolkit.py).
