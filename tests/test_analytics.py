import pytest

from analytics import calculate_base_100, index_by_date


def make_prices(closes):
    return [
        {"date": f"2026-01-0{i + 1}", "ticker": "AAA", "close": close}
        for i, close in enumerate(closes)
    ]


def test_calculate_base_100_cas_nominal():
    result = calculate_base_100(make_prices([50, 55, 100]))
    assert [row["date"] for row in result] == ["2026-01-01", "2026-01-02", "2026-01-03"]
    assert result[0]["ticker"] == "AAA"


def test_calculate_base_100_valeur_connue():
    result = calculate_base_100(make_prices([50, 55, 100]))
    assert [row["value"] for row in result] == pytest.approx([100.0, 110.0, 200.0])


def test_calculate_base_100_un_seul_element():
    result = calculate_base_100(make_prices([42]))
    assert result[0]["value"] == pytest.approx(100.0)


def test_calculate_base_100_liste_vide_leve_une_erreur():
    with pytest.raises(IndexError):
        calculate_base_100([])


def test_index_by_date_cas_nominal():
    prices = make_prices([10, 11])
    result = index_by_date(prices)
    assert result["2026-01-02"]["close"] == 11


def test_calculate_average_close():
    from analytics import calculate_average_close

    assert calculate_average_close(make_prices([10, 20, 30])) == pytest.approx(20.0)


def test_calculate_average_close_liste_vide():
    from analytics import calculate_average_close

    assert calculate_average_close([]) == 0.0
