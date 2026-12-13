import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    get_observation_count,
)


def row(date, close, ticker="AAPL"):
    return {"date": date, "ticker": ticker, "close": close}


def test_calculate_period_return_nominal():
    prices = [row("2026-09-01", 100.0), row("2026-09-30", 110.0)]
    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_period_return_known_sample_value():
    prices = [row("2026-09-01", 250.0), row("2026-09-30", 266.2)]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_relative_performance_is_a_difference():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_base_100_starts_at_100():
    prices = [row("2026-09-01", 250.0), row("2026-09-02", 275.0)]
    result = calculate_base_100(prices)
    assert [r["value"] for r in result] == pytest.approx([100.0, 110.0])


def test_align_series_keeps_only_common_dates():
    instrument = [row("2026-09-01", 1.0), row("2026-09-02", 2.0)]
    benchmark = [row("2026-09-02", 3.0, "SP500"), row("2026-09-03", 4.0, "SP500")]
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert [r["date"] for r in aligned_instrument] == ["2026-09-02"]
    assert [r["date"] for r in aligned_benchmark] == ["2026-09-02"]


def test_align_series_without_common_dates_is_empty():
    instrument = [row("2026-09-01", 1.0)]
    benchmark = [row("2026-09-05", 3.0, "SP500")]
    assert align_series(instrument, benchmark) == ([], [])


def test_get_observation_count():
    rows = [row("2024-01-01", 100), row("2024-01-02", 105)]
    assert get_observation_count(rows) == 2


def test_calculate_period_return_empty_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])
