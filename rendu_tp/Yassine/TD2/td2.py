import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "sample"

with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
    instruments = json.load(file)

with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
    prices = list(csv.DictReader(file))


def filter_prices(ticker):
    return [row for row in prices if row["ticker"] == ticker]


def get_first_close(rows):
    return float(rows[0]["close"])


def get_last_close(rows):
    return float(rows[-1]["close"])


def display_summary(ticker):
    rows = filter_prices(ticker)
    print(ticker)
    print("Observations :", len(rows))
    print("First close  :", get_first_close(rows))
    print("Last close   :", get_last_close(rows))
    print()


print("=== MarketPulse - TD02 ===")
print()

display_summary("AAPL")
display_summary("SP500")
