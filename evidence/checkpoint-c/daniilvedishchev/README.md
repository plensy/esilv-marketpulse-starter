# Checkpoint C — Daniil Vedishchev

| Field | Value |
| --- | --- |
| GitHub username | [daniilvedishchev](https://github.com/daniilvedishchev) |
| Team | G07 — Mermaids |
| Branch used for the captured run | `main` |
| Main commit | `f526c15` |
| Attributable TD09–TD12 contribution | [PR #8 — Bloomberg provider boundary](https://github.com/daniilvedishchev/esilv-marketpulse-g07-Mermaids/pull/8), merged |
| Final team integration | [PR #12](https://github.com/daniilvedishchev/esilv-marketpulse-g07-Mermaids/pull/12), merged |
| Peer review | No submitted GitHub review is recorded on PR #8 or #12 |

## Work and provider mode

PR #8 added acquisition of the teaching JSON and canonical-row normalization for the
Bloomberg stage. The release was reproduced from a fresh HTTPS clone of team `main`
with Python 3.12 and a new virtual environment.

The main terminal command used Yahoo Finance in `REMOTE` mode and Bloomberg stage in
`APPROVED_SAMPLE` mode. Dash used the approved local sample and displayed the same
sample returns as the terminal. The fixed sample contains 21 matched observations;
Yahoo values depend on the date and response.

## Evidence

| Capture | Verification |
| --- | --- |
| [01_final_market_data.png](01_final_market_data.png) | Both provider modes and terminal returns |
| [02_dash_dashboard.png](02_dash_dashboard.png) | AAPL and SP500, three returns and both base-100 traces |
| [03_final_pull_request.png](03_final_pull_request.png) | Merged, attributable Bloomberg provider PR #8 |
| [04_reproducible_run.png](04_reproducible_run.png) | Fresh clone SHA, dependencies, terminal result and HTTP 200 from Dash |
