"""TD11 - validation of the shared market snapshot (fictitious data, no network)."""

from math import isclose

from src.main import build_market_snapshot, create_snapshot

INSTRUMENT = {"ticker": "AAPL", "name": "Apple Inc.", "currency": "USD", "market": "NASDAQ"}
BENCHMARK = {"ticker": "SP500", "name": "S&P 500", "currency": "USD", "market": "US"}

EXPECTED_KEYS = {
    "provider",
    "lookback",
    "interval",
    "instrument",
    "benchmark",
    "instrument_observations",
    "benchmark_observations",
    "common_observations",
    "instrument_latest_close",
    "benchmark_latest_close",
    "instrument_return",
    "benchmark_return",
    "relative_performance",
    "instrument_base_100",
    "benchmark_base_100",
}


def row(date, ticker, close):
    return {"date": date, "ticker": ticker, "close": close}


def expect_refused(instrument_prices, benchmark_prices, label):
    try:
        create_snapshot(INSTRUMENT, BENCHMARK, instrument_prices, benchmark_prices, "TEST")
    except ValueError as exc:
        print(f"{label} -> ValueError: OK ({exc})")
        return
    raise AssertionError(f"{label}: expected ValueError")


def main():
    # 1. Zero common dates -> refused
    expect_refused(
        [row("2026-11-18", "AAPL", 100.0)],
        [row("2026-11-19", "SP500", 200.0)],
        "1. 0 common dates",
    )

    # 2. One common date -> refused
    expect_refused(
        [row("2026-11-18", "AAPL", 100.0), row("2026-11-19", "AAPL", 110.0)],
        [row("2026-11-18", "SP500", 200.0), row("2026-11-20", "SP500", 210.0)],
        "2. 1 common date",
    )

    # 3. Two common dates -> valid snapshot with every key
    snapshot = create_snapshot(
        INSTRUMENT,
        BENCHMARK,
        [row("2026-11-18", "AAPL", 100.0), row("2026-11-19", "AAPL", 110.0)],
        [row("2026-11-18", "SP500", 200.0), row("2026-11-19", "SP500", 210.0)],
        "TEST",
    )
    assert set(snapshot) == EXPECTED_KEYS, set(snapshot) ^ EXPECTED_KEYS
    assert snapshot["common_observations"] == 2
    assert isclose(snapshot["instrument_return"], 10.0)
    assert isclose(snapshot["benchmark_return"], 5.0)
    assert isclose(snapshot["relative_performance"], 5.0)
    assert snapshot["instrument_base_100"][0]["value"] == 100.0
    assert snapshot["benchmark_base_100"][0]["value"] == 100.0
    print("3. 2 common dates -> valid snapshot with all keys: OK")

    # 4. Real build with the approved Bloomberg sample (reproducible, offline)
    snapshot = build_market_snapshot(provider="bloomberg")
    assert set(snapshot) == EXPECTED_KEYS
    inst_dates = [r["date"] for r in snapshot["instrument_base_100"]]
    bm_dates = [r["date"] for r in snapshot["benchmark_base_100"]]
    assert inst_dates == bm_dates
    assert isclose(
        snapshot["instrument_return"] - snapshot["benchmark_return"],
        snapshot["relative_performance"],
        abs_tol=1e-9,
    )
    print(
        f"4. build_market_snapshot(provider='bloomberg'): OK "
        f"({snapshot['provider']}, {snapshot['common_observations']} common dates)"
    )

    print("All TD11 snapshot checks passed.")


if __name__ == "__main__":
    main()
