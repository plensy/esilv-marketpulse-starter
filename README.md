# MarketPulse - Team Tryharders (G07)

[![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](#)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](#)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)

**MarketPulse** compares one instrument with its benchmark over a fixed window and exposes the same result in the terminal and in a Dash dashboard.

Module: ESILV A4 - Python, Git, Linux (MESIFI472326) - TD group G07.

## Market configuration

| Item | Value |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Lookback | 1 month |
| Interval | Daily |
| Provider | Bloomberg stage |
| Access mode | `APPROVED_SAMPLE` |

## Provider and environment constraint

The final run uses the **Bloomberg stage in `APPROVED_SAMPLE` mode**.
Prices are read from the instructor-approved sample file
`data/sample/bloomberg_reference_sample.json`. This is **not** a live Bloomberg connection:
no Bloomberg Terminal, licence or `blpapi` package is required.

A Yahoo Finance provider (`src/providers/yahoo_provider.py`, via `yfinance`) is also present
from TD08. It needs internet access, but it is not used by the final run.

## Installation

Requirements: Python 3 and Git.

```bash
git clone https://github.com/jeannespinos/esilv-marketpulse-g07-Tryharders.git
cd esilv-marketpulse-g07-Tryharders
python -m pip install -r requirements.txt
```

Run every command **from the repository root**: the data paths are relative to it.

## Run

Terminal:

```bash
python src/main.py
```

Dashboard:

```bash
python src/dashboard.py
```

Then open http://127.0.0.1:8050 in a browser. Stop the server with `Ctrl+C`.

## Architecture

```text
src/providers/bloomberg_provider.py  -> loads and normalizes the series (canonical rows)
src/analytics.py                     -> alignment, period return, relative performance, base 100
src/main.py                          -> build_market_snapshot(...) + terminal output
src/dashboard.py                     -> Dash view, consumes build_market_snapshot(...)
```

The dashboard does not fetch prices or compute analytics itself. It only displays the shared snapshot.

## Team

See [TEAM.md](TEAM.md).

| GitHub |
|---|
| @ecetere |
| @jeannespinos |
| @mlemiere |
| @LeoBch55 |

## Evidence

Individual checkpoint evidence is stored under:

```text
evidence/checkpoint-c/<github-username>/
```
## CI

Every PR runs Ruff (lint) and pytest (test). Merging into main creates a version tag automatically (feat = minor, fix = patch).