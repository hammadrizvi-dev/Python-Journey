"""Consolidated pytest suite for Python Core data-engineering toolkit modules."""

from __future__ import annotations

import csv
import sys
from pathlib import Path
from zoneinfo import ZoneInfoNotFoundError

import pytest

ROOT = Path(__file__).resolve().parents[1]
TOOLKIT_DIR = ROOT / "01-python-core" / "toolkit"
if str(TOOLKIT_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLKIT_DIR))

import chunked_csv_processor as ccp
import event_counter as ec
import nested_flattener as nf
import regex_sanitizer as rs
import sliding_window as sw
import utc_normalizer as un
import web_log_parser as wlp


# --- 01. Event Counter ---
def test_event_counter_implementations_and_top_k() -> None:
    events = ["click", "view", "click", "purchase", "view", "click"]
    expected = {"click": 3, "view": 2, "purchase": 1}
    assert ec.count_events_list_scan(events) == expected
    assert ec.count_events_hashmap(events) == expected
    assert ec.count_events_counter(events) == expected
    assert ec.count_events_counter([]) == {}

    ranked = ec.top_k_events(["beta", "alpha", "gamma", "beta", "alpha", "delta"], k=3)
    assert ranked == [("alpha", 2), ("beta", 2), ("delta", 1)]
    assert ec.top_k_events(["a"], k=0) == []
    with pytest.raises(ValueError, match="non-negative"):
        ec.top_k_events(["a"], k=-1)

    stats = ec.run_benchmark(n_events=1_000, n_unique=50, seed=1)
    assert stats["list_ms"] > stats["counter_ms"] > 0


# --- 02. Sliding Window ---
def test_sliding_window_fixed_and_variable() -> None:
    values = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0]
    naive = sw.rolling_mean_naive(values, window=3)
    sliding = sw.rolling_mean_sliding(values, window=3)
    assert naive == pytest.approx([20.0, 30.0, 40.0, 50.0])
    assert sliding == pytest.approx(naive)
    assert sw.rolling_mean_sliding([1.0, 2.0], window=5) == []

    with pytest.raises(ValueError, match="positive"):
        sw.rolling_mean_sliding(values, window=0)

    latencies = [4.0, 2.0, 1.0, 1.0, 5.0, 1.0, 1.0, 1.0]
    assert sw.longest_subarray_within_budget(latencies, max_sum=5.0) == (1, 3, 4.0)
    with pytest.raises(ValueError, match="non-negative"):
        sw.longest_subarray_within_budget([1.0, -2.0], max_sum=5.0)

    bench = sw.run_benchmark(n_points=5_000, window=100, seed=3)
    assert bench["naive_ms"] > bench["sliding_ms"]
    assert bench["max_diff"] < 1e-8


# --- 03. Nested JSON Flattener ---
SAMPLE_ORDER = {
    "order_id": "ORD-901",
    "customer": {"id": 42, "address": {"city": "Delhi", "pin": 110001}},
    "tags": ["express", "prepaid"],
    "items": [
        {"sku": "LAP-01", "qty": 1, "price": 54000},
        {"sku": "MOU-02", "qty": 2, "price": 999},
    ],
    "empty_meta": {},
    "empty_notes": [],
}


def test_nested_flattener_modes_guards_and_normalization(tmp_path: Path) -> None:
    rec = nf.flatten_recursive(SAMPLE_ORDER)
    itr = nf.flatten_iterative(SAMPLE_ORDER)
    naive = nf.flatten_naive_copy(SAMPLE_ORDER)
    assert rec == itr == naive
    assert rec["customer.address.city"] == "Delhi"
    assert rec["items.1.sku"] == "MOU-02"

    flat_json = nf.flatten_iterative(SAMPLE_ORDER, list_mode="json")
    assert flat_json["tags"] == '["express", "prepaid"]'

    rows = nf.explode_and_flatten(SAMPLE_ORDER, explode_path="items")
    assert len(rows) == 2
    assert rows[0]["items.sku"] == "LAP-01"

    empty_rows = nf.explode_and_flatten({"order_id": "ORD-EMPTY", "items": []}, explode_path="items")
    assert empty_rows == [{"order_id": "ORD-EMPTY"}]

    depth = sys.getrecursionlimit() + 200
    deep: dict[str, object] = {"leaf": 99}
    for i in range(depth):
        deep = {f"lvl{i}": deep}
    with pytest.raises(RecursionError):
        nf.flatten_recursive(deep, max_depth=depth + 10)
    assert list(nf.flatten_iterative(deep).values()) == [99]

    cyclic: dict[str, object] = {"name": "loop"}
    cyclic["self"] = cyclic
    with pytest.raises(ValueError, match="Circular reference"):
        nf.flatten_iterative(cyclic)

    records = [
        {"id": 1, "user": {"name": "Aarav"}},
        {"id": 2, "user": {"name": "Neha", "tier": "pro"}, "extra": True},
    ]
    cols, aligned = nf.normalize_api_payloads(records)
    assert cols == ["id", "user.name", "user.tier", "extra"]
    assert aligned[0]["user.tier"] is None
    assert nf.write_normalized_csv(records, tmp_path / "out.csv") == 2


# --- 04. Web Log Parser ---
SAMPLE_LOGS = [
    '192.168.1.10 - - [06/Dec/2026:09:00:01 +0530] "GET /api/orders HTTP/1.1" 200 1420 18.5',
    '192.168.1.11 - - [06/Dec/2026:09:00:02 +0530] "POST /api/login HTTP/1.1" 401 - 42.0',
    '192.168.1.12 - - [06/Dec/2026:09:00:03 +0530] "GET /api/orders HTTP/1.1" 500 512 110.0',
    '192.168.1.13 - - [06/Dec/2026:09:00:04 +0530] "GET /health HTTP/1.1" 200 64',
    "THIS IS CORRUPTED LOG TEXT",
    "",
]


def test_web_log_parser_and_percentiles() -> None:
    for line in SAMPLE_LOGS[:4]:
        c = wlp.parse_line_compiled(line)
        u = wlp.parse_line_uncompiled(line)
        s = wlp.parse_line_split(line)
        assert c is not None and c == u == s

    report = wlp.summarize_logs(SAMPLE_LOGS)
    assert report["valid_lines"] == 4
    assert report["invalid_lines"] == 1
    assert report["error_rate_pct"] == 50.0
    assert report["top_paths"][0] == ("/api/orders", 2)
    assert wlp.percentile([10.0], 95.0) == 10.0
    with pytest.raises(ValueError):
        wlp.percentile([], 50.0)


# --- 05. Chunked CSV Processor ---
def test_chunked_csv_streaming_matches_naive(tmp_path: Path) -> None:
    csv_file = tmp_path / "mixed.csv"
    with csv_file.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerows(
            [
                ["id", "cat", "amount"],
                ["1", "books", "100"],
                ["2", "books", "bad_price"],
                ["3", "home", "250.5"],
                ["4", "", "50"],
            ]
        )
    naive = ccp.aggregate_csv_naive(csv_file, "cat", "amount")
    streamed = ccp.aggregate_csv_streaming(csv_file, "cat", "amount", chunk_size=2)
    assert streamed["groups"] == naive
    assert streamed["invalid_rows"] == 1
    assert streamed["chunks_seen"] == 2
    assert streamed["groups"]["unknown"]["total"] == 50.0


# --- 06. Regex Data Sanitizer ---
def test_regex_sanitizer_clean_and_mask() -> None:
    assert rs.sanitize_email("  Hammad.Rizvi@Example.COM  ") == "hammad.rizvi@example.com"
    assert rs.sanitize_email("not-an-email") is None
    assert rs.mask_email("hammad@example.com") == "h***d@example.com"
    assert rs.sanitize_phone("+91 98765-43210") == "+919876543210"
    assert rs.sanitize_phone("09876543210") == "+919876543210"
    assert rs.sanitize_phone("12345") is None
    assert rs.sanitize_sku(" lap_01 / pro!! ") == "LAP-01-PRO"

    summary = rs.clean_contact_batch(
        [
            {"name": "  ayaan khan ", "email": "AYAAN@MAIL.COM", "phone": "98765 43210", "sku": "sku 01"},
            {"name": "bad row", "email": "oops@", "phone": "999", "sku": "item__2"},
        ]
    )
    assert summary["valid_emails"] == 1
    assert summary["invalid_phones"] == 1


# --- 07. UTC Timestamp Normalizer ---
def test_utc_timestamp_normalizer() -> None:
    assert un.to_utc_iso("2026-12-09T09:30:00+05:30") == "2026-12-09T04:00:00Z"
    assert un.to_utc_iso("09/12/2026 09:30:00", default_tz="Asia/Kolkata") == "2026-12-09T04:00:00Z"
    assert un.to_utc_iso(1796788800) == "2026-12-09T04:00:00Z"
    assert un.to_utc_iso(1796788800000) == "2026-12-09T04:00:00Z"
    assert un.to_utc_iso(-86400) == "1969-12-31T00:00:00Z"

    with pytest.raises(ValueError):
        un.to_utc_iso("not-a-date")
    with pytest.raises(ZoneInfoNotFoundError):
        un.to_utc_iso("2026-12-09 09:30:00", default_tz="Mars/Olympus")

    batch = un.normalize_timestamp_batch(["2026-12-09T04:00:00Z", "bad", 1796788800])
    assert batch["normalized"] == 2
    assert batch["errors"] == 1
