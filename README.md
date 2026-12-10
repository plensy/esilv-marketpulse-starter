# ESILV MarketPulse

\<p align="center">   \<img     src="[https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620](https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620)"     alt="ESILV - De Vinci Higher Education"     width="100"   /> \</p>




\


**MarketPulse** is the progressive teaching project for the **ESILV A4 - Python, Git, Linux** module.

> Acquire market data from several provider stages, normalize it to one canonical contract, compare one instrument with its benchmark, then expose the same application result through the terminal and a Dash dashboard.

## Languages and Tools

\<p align="center">   \<img src="[https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg](https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg)" alt="Python" width="40" height="40"/>   \<img src="[https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg](https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg)" alt="Git" width="40" height="40"/>   \<img src="[https://raw.githubusercontent.com/devicons/devicon/master/icons/github/github-original.svg](https://raw.githubusercontent.com/devicons/devicon/master/icons/github/github-original.svg)" alt="GitHub" width="40" height="40"/>   \<img src="[https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg](https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg)" alt="Linux" width="40" height="40"/>   \<img src="[https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg](https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg)" alt="Bash" width="40" height="40"/> \</p>

## What students build

MarketPulse starts deliberately small and evolves across 12 practical labs.

The common business model is:

```text
1 Instrument
+
1 Benchmark
+
1 Provider
+
1 Historical Window
+
1 Interval
+
Performance Comparison
```

### CORE defaults

```text
Instrument : AAPL - Apple Inc.
Benchmark  : S&P 500
Lookback   : 1 month
Interval   : Daily
```

### Provider progression

```text
CSV / JSON
    |
    v
Yahoo Finance
    |
    v
Bloomberg stage
    |
    v
Canonical Market Data
    |
    v
Shared Analytics
    |
    v
Application Snapshot
    |
    +----------------+
    |                |
    v                v
Terminal            Dash
```

## Core analytical contract

The required financial concepts stay intentionally small:

```text
period return
+
base-100 normalization
+
relative performance
```

Daily returns, volume analysis and richer quantitative indicators are optional extensions.

The central business question is:

> Is the selected instrument outperforming or underperforming its benchmark over the same period and frequency?

## Application architecture

The frozen 18-hour CORE Python structure is:

```text
src/
├── main.py
├── analytics.py
├── dashboard.py
└── providers/
    ├── __init__.py
    ├── yahoo_provider.py
    └── bloomberg_provider.py
```

### Responsibilities

```text
providers/
=
provider-specific acquisition
+
normalization to canonical rows

analytics.py
=
alignment
+
period return
+
base 100
+
relative performance

main.py
=
application orchestration
+
build_market_snapshot(...)
+
terminal presentation

dashboard.py
=
Dash presentation
+
snapshot consumption
```

The application result shared by terminal and Dash is produced by:

```python
build_market_snapshot(...)
```

The design principle is:

```text
Acquire once
normalize once
calculate once
present many times
```

## Canonical runtime

The two official CORE runtime commands are:

### Terminal

```bash
python src/main.py
```

### Dashboard

```bash
python src/dashboard.py
```

The dashboard consumes the shared application snapshot. Provider acquisition and analytical calculations remain centralized rather than being duplicated in the dashboard.

## Installation

The starter TD01-TD02 path uses only the Python standard library.

Later labs add direct dependencies as required.

Install the dependencies for the current project stage:

```bash
python -m pip install -r requirements.txt
```

Current direct dependencies:

```text
yfinance
dash
plotly
```

Do not add packages that are not actually required by the implementation.

## Bloomberg teaching modes

The Bloomberg stage supports two authorized classroom modes:

```text
LIVE
or
APPROVED_SAMPLE
```

`LIVE` means the instructor-approved Bloomberg environment successfully returned data.

`APPROVED_SAMPLE` means the instructor fallback assets were used for mapping and normalization work.

Important:

```text
APPROVED_SAMPLE
!=
LIVE Bloomberg evidence
```

### Current CORE implementation

The current MarketPulse implementation uses:

- Instrument: AAPL - Apple Inc.
- Benchmark: S&P 500 (SP500)
- Lookback: 1 month
- Interval: Daily
- Provider: Bloomberg stage
- Access mode: APPROVED_SAMPLE

The current implementation uses instructor-approved sample data.

**LIVE Bloomberg connectivity is not claimed or demonstrated.**

The Bloomberg field mapping reference is available in:

[docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md)

## Student Git workflow

The collaboration model is:

```text
one team
=
one shared fork
```

Typical contribution flow:

```text
feature branch
      |
      v
    commit
      |
      v
     push
      |
      v
 Pull Request
      |
      v
    review
      |
      v
    merge
```

The project contribution instructions are available in:

[CONTRIBUTING.md](CONTRIBUTING.md)

## 18-hour learning path

The 12 TDs are organized into four pedagogical waves.

```text
WAVE 1 - Foundations - 3h
TD01 Bootstrap + Linux
TD02 Python + CSV / JSON

WAVE 2 - Git and Collaboration - 6h
TD03 Git Local Workflow
TD04 Branches + Merge
TD05 Remote Branch + Pull Request
TD06 Code Review

WAVE 3 - Comparison + Yahoo Finance - 3h
TD07 Data Normalization + Comparison
TD08 Yahoo Finance

WAVE 4 - Professional Integration - 6h
TD09 Bloomberg Introduction
TD10 Bloomberg Provider
TD11 Dash Dashboard
TD12 Integration + Release
```

## Assessment checkpoints

The checkpoint phases are different from the four pedagogical waves.

```text
Checkpoint A
TD01-TD04
Foundations
25% of the TD grade

Checkpoint B
TD05-TD08
Collaboration and Data
30% of the TD grade

Checkpoint C
TD09-TD12
Integration and Release
45% of the TD grade
```

Screenshots complement Git history, Pull Requests, reviews, execution and explanation. They do not replace them.

### Evidence

Individual checkpoint evidence follows the repository convention:

```text
evidence/
├── checkpoint-a/
│   └── <github-username>/
├── checkpoint-b/
│   └── <github-username>/
└── checkpoint-c/
    └── <github-username>/
```

Each checkpoint directory contains the student's README and the evidence required for that checkpoint.

The evidence instructions are available in:

[evidence/README.md](evidence/README.md)

For this project, Checkpoint C covers TD09-TD12.

Evidence must reflect the real state of the project. Do not fabricate screenshots, provider results or execution evidence.

## Starter data

The repository includes illustrative educational sample data for:

```text
AAPL
SP500
```

The values are teaching data.

They are not certified historical market observations.

This keeps the first labs deterministic and inspectable before remote providers are introduced.

## Repository evolution

The repository intentionally does not expose the complete final architecture on day one.

```text
TD01-TD06
src/main.py

TD07
+ src/analytics.py

TD08
+ src/providers/yahoo_provider.py

TD09
+ docs/BLOOMBERG_FIELD_MAPPING.md

TD10
+ src/providers/bloomberg_provider.py

TD11
+ src/dashboard.py

TD12
release validation only
```

## Security

Never commit:

```text
passwords
API keys
access tokens
SSH private keys
Bloomberg credentials
cloud credentials
billing information
session secrets
```

Do not copy another student's credentials.

Do not fabricate provider evidence when an external service is unavailable.

The common CORE still does not require:

```text
tests/
Dockerfile
GitHub Actions
Kubernetes
complex packaging
advanced CI/CD
advanced quantitative finance
```

Optional advanced work must not be confused with mandatory CORE requirements.

---

**Course:** MESIFI472326 - Python, Git, Linux
**School:** ESILV - A4
**Use case:** MarketPulse - Multi-Source Financial Market Data Dashboard
