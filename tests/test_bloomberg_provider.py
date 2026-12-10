import pytest

from providers.bloomberg_provider import find_series


def test_find_series_unknown_identifier_raises_value_error():
    data = {"series": [{"provider_identifier": "AAPL US Equity"}]}
    with pytest.raises(ValueError):
        find_series(data, "MSFT US Equity")
