# Python Standard-Library Data Engineering Toolkit

Seven self-contained Python 3.12 modules built using **only the Python standard library** (`collections`, `csv`, `datetime`, `functools`, `json`, `re`, `tracemalloc`, `zoneinfo`). Each module compares a naive baseline against an algorithmically faster or memory-safe implementation and is covered by `pytest` checks in [`tests/test_toolkit.py`](../../tests/test_toolkit.py).

## Modules

| Module | Problem Solved | Key Technique | File |
|---|---|---|---|
| **Event Counter** | Frequency counting on 30k+ events | `O(n * k)` list scan vs `dict.get()` vs C-level `Counter` | [`event_counter.py`](event_counter.py) |
| **Sliding Window** | Fixed rolling mean & variable budget window | `O(n)` running sum & two-pointer window vs `O(n * k)` slicing | [`sliding_window.py`](sliding_window.py) |
| **Nested JSON Flattener** | Deep API payloads & schema drift | Iterative stack past recursion limit, cycle guard, list `explode` | [`nested_flattener.py`](nested_flattener.py) |
| **Web Log Parser** | Nginx log parsing & tail latency | Precompiled regex vs string tokens, `p50`/`p95`/`p99` latency | [`web_log_parser.py`](web_log_parser.py) |
| **Chunked CSV Processor** | Constant-RAM aggregation on huge CSVs | Lazy generator chunks verified with `tracemalloc` | [`chunked_csv_processor.py`](chunked_csv_processor.py) |
| **Regex Data Sanitizer** | Dirty forms, phone variants & PII masking | Precompiled regexes, fail-safe cleaning, log masking | [`regex_sanitizer.py`](regex_sanitizer.py) |
| **UTC Timestamp Normalizer** | Mixed ISO, slash dates, IST & Unix epochs | `@lru_cache` timezone lookup & pre-1970 epoch arithmetic | [`utc_normalizer.py`](utc_normalizer.py) |

## Run Benchmarks & Tests

```bash
python -m pytest tests/test_toolkit.py -v
python 01-python-core/toolkit/event_counter.py
python 01-python-core/toolkit/sliding_window.py
python 01-python-core/toolkit/nested_flattener.py --benchmark --records 5000
python 01-python-core/toolkit/chunked_csv_processor.py --benchmark
```
