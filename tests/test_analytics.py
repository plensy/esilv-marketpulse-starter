import pytest

from src.analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_period_return():
    prices = [{"close": 100}, {"close": 110}]
    assert calculate_period_return(prices) == pytest.approx(10)


def test_base_100():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 50},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 60},
    ]

    result = calculate_base_100(prices)

    assert result[0]["value"] == pytest.approx(100)
    assert result[1]["value"] == pytest.approx(120)


def test_relative_performance():
    assert calculate_relative_performance(10, 4) == pytest.approx(6)


def test_align_series():
    instrument = [
        {"date": "2026-09-01", "close": 100},
        {"date": "2026-09-02", "close": 110},
    ]

    benchmark = [
        {"date": "2026-09-02", "close": 200},
        {"date": "2026-09-03", "close": 210},
    ]

    aligned_i, aligned_b = align_series(instrument, benchmark)

    assert len(aligned_i) == 1
    assert len(aligned_b) == 1
    assert aligned_i[0]["date"] == aligned_b[0]["date"]


def test_empty_prices():
    with pytest.raises(IndexError):
        calculate_period_return([])


def test_zero_initial_close():
    prices = [{"close": 0}, {"close": 100}]

    with pytest.raises(ZeroDivisionError):
        calculate_period_return(prices)
