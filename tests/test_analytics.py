import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_calculate_relative_performance_nominal():
    resultat = calculate_relative_performance(10, 4)
    assert resultat == 6


def test_calculate_period_return_known_value():
    prices = [{"close": 100.0}, {"close": 106.48}]
    resultat = calculate_period_return(prices)
    assert resultat == pytest.approx(6.48)


def test_align_series_empty():
    resultat = align_series([], [])
    assert resultat == ([], [])


def test_calculate_base_100_single_row():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]
    resultat = calculate_base_100(prices)
    assert resultat == [{"date": "2026-09-01", "ticker": "AAPL", "value": 100.0}]


def test_calculate_average_close_nominal():
    prices = [{"close": 100.0}, {"close": 110.0}]
    resultat = calculate_average_close(prices)
    assert resultat == pytest.approx(105.0)


def test_calculate_average_close_empty():
    resultat = calculate_average_close([])
    assert resultat == 0.0
