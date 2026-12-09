from pathlib import Path
import csv
import json
import sys

# Make the repository root importable so that `src.*` imports work both with
# `python src/main.py` and with `from src.main import build_market_snapshot`.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analytics import (  # noqa: E402
    align_series,
    calculate_period_return,
    calculate_base_100,
    calculate_relative_performance,
)


DATA_DIR = ROOT / "data" / "sample"

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
PROVIDER = "yahoo"  # "yahoo", "bloomberg" or "csv"
BLOOMBERG_MODE = "APPROVED_SAMPLE"  # LIVE is not operational in this environment
LOOKBACK = "1mo"
INTERVAL = "1d"
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"

MIN_COMMON_OBSERVATIONS = 2


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def display_market_metadata(asset):
    print(f"Market: {asset['market']}")
    print(f"Currency: {asset['currency']}")


def fetch_series(provider, instrument, benchmark):
    """Acquire both series with the same provider, period and interval."""
    if provider == "yahoo":
        from src.providers.yahoo_provider import fetch_yahoo_prices

        instrument_prices = fetch_yahoo_prices(
            instrument["ticker"], lookback=LOOKBACK, interval=INTERVAL
        )
        benchmark_prices = fetch_yahoo_prices(
            benchmark["ticker"], lookback=LOOKBACK, interval=INTERVAL
        )
        return instrument_prices, benchmark_prices, "Yahoo Finance"

    if provider == "bloomberg":
        from src.providers.bloomberg_provider import fetch_bloomberg_prices

        instrument_prices = fetch_bloomberg_prices(
            instrument["ticker"], mode=BLOOMBERG_MODE
        )
        benchmark_prices = fetch_bloomberg_prices(
            benchmark["ticker"], mode=BLOOMBERG_MODE
        )
        return instrument_prices, benchmark_prices, f"Bloomberg {BLOOMBERG_MODE}"

    if provider == "csv":
        prices = load_prices()
        instrument_prices = filter_prices(prices, instrument["ticker"])
        benchmark_prices = filter_prices(prices, benchmark["ticker"])
        return instrument_prices, benchmark_prices, "CSV"

    raise ValueError(f"Unsupported provider: {provider}")


def create_snapshot(instrument, benchmark, instrument_prices, benchmark_prices, provider_label):
    """Align both series and compute every indicator once.

    Raises ValueError when fewer than two common dates are available,
    because a performance comparison needs at least two common observations.
    """
    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices, benchmark_prices
    )

    if len(aligned_instrument) < MIN_COMMON_OBSERVATIONS:
        raise ValueError(
            f"At least {MIN_COMMON_OBSERVATIONS} common dates are required to compare "
            f"{instrument['ticker']} and {benchmark['ticker']} "
            f"(found {len(aligned_instrument)})."
        )

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)

    return {
        "provider": provider_label,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_observations": len(instrument_prices),
        "benchmark_observations": len(benchmark_prices),
        "common_observations": len(aligned_instrument),
        "instrument_latest_close": float(aligned_instrument[-1]["close"]),
        "benchmark_latest_close": float(aligned_benchmark[-1]["close"]),
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(
            instrument_return, benchmark_return
        ),
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def build_market_snapshot(provider=PROVIDER):
    """Load metadata, acquire both series and return the shared snapshot dictionary."""
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices, benchmark_prices, provider_label = fetch_series(
        provider, instrument, benchmark
    )

    return create_snapshot(
        instrument, benchmark, instrument_prices, benchmark_prices, provider_label
    )


def print_market_snapshot(snapshot):
    """Display the snapshot in the terminal without any financial calculation."""
    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]
    instrument_base_100 = snapshot["instrument_base_100"]
    benchmark_base_100 = snapshot["benchmark_base_100"]

    print("=== MarketPulse ===")
    print()
    print("Tracked Instrument")
    print(f"{instrument['ticker']} - {instrument['name']}")
    display_market_metadata(instrument)
    print(f"Latest close price: {snapshot['instrument_latest_close']:.2f} {instrument['currency']}")
    print()
    print("Reference Benchmark")
    print(f"{benchmark['ticker']} - {benchmark['name']}")
    display_market_metadata(benchmark)
    print(f"Latest close level: {snapshot['benchmark_latest_close']:.2f}")
    print()
    print("Sample Configuration")
    print(f"Lookback period: {snapshot['lookback']}")
    print(f"Sampling interval: {snapshot['interval']}")
    print(f"Provider: {snapshot['provider']}")
    print()
    print("Observation Count")
    print(f"{instrument['ticker']}: {snapshot['instrument_observations']} observations")
    print(f"{benchmark['ticker']}: {snapshot['benchmark_observations']} observations")
    print()
    print("Comparison (aligned)")
    print(f"Aligned sessions        : {snapshot['common_observations']}")
    print(f"First common date       : {instrument_base_100[0]['date']}")
    print(f"Last common date        : {instrument_base_100[-1]['date']}")
    print(f"{instrument['ticker']} period return      : {snapshot['instrument_return']:+.2f}%")
    print(f"{benchmark['ticker']} period return     : {snapshot['benchmark_return']:+.2f}%")
    print(f"Relative performance    : {snapshot['relative_performance']:+.2f} percentage points")
    print()
    print("Base 100")
    print(
        f"{instrument['ticker']}   : {instrument_base_100[0]['value']:.2f} -> {instrument_base_100[-1]['value']:.2f}"
    )
    print(
        f"{benchmark['ticker']}  : {benchmark_base_100[0]['value']:.2f} -> {benchmark_base_100[-1]['value']:.2f}"
    )


def main():
    snapshot = build_market_snapshot()
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
