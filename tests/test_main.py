from main import get_first_date, get_last_date


def test_get_first_and_last_date():
    prices = [{"date": "2026-09-01"}, {"date": "2026-09-15"}, {"date": "2026-09-30"}]
    assert get_first_date(prices) == "2026-09-01"
    assert get_last_date(prices) == "2026-09-30"
