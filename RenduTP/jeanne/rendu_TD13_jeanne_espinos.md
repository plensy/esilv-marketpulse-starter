# TD13 - CI workflow (lint, tests, automatic tag) - Jeanne Espinos

## What I checked

- The team (Esther) added ci.yml, release.yml, tests/, scripts/next_version.sh and pyproject.toml.
- Local lint: `python -m ruff check .` -> All checks passed! / `ruff format --check .` -> 9 files already formatted.
- Local tests: `python -m pytest -q` -> 8 passed.
- Script: `next_version.sh` -> "Aucun commit feat/fix depuis v0.1.0 : pas de release".
  `next_version v1.4.2 minor` -> v1.5.0 / `bump_type` on "fix + feat" -> minor.
- Tag v0.1.0 exists, created by the Release workflow.

## Question 1 - Why `ruff format --check .` and not `ruff format .` in the CI?

`ruff format .` modifies the files. In the CI, the changes would be lost because nobody commits them.
`--check` only checks and fails if the code is not formatted. So the CI blocks the PR,
and the developer must run `ruff format .` locally and commit the result.

## Question 2 - A test file contains `def check_result():` and the CI is green. Why is it a problem?

pytest only runs functions whose name starts with `test_`. `check_result` is never executed,
so the green CI is misleading: the function is not tested at all.

## Question 3 - Why does the `version` job need `fetch-depth: 0`?

By default, the checkout only downloads the last commit, without the tags.
`next_version.sh` needs the full history and the tags (`git describe`, `git log tag..HEAD`)
to find the last version and read the commits since then. Without it, it always computes v0.1.0.
The CI jobs only need the current code, so the default checkout is enough.

## Question 4 - Why does release.yml call ci.yml with `uses:`?

There is only one definition of the CI (no copy of lint and test).
`needs: ci` guarantees that the tag is created only if lint and tests are green on main.
With `branches-ignore: [main]` in ci.yml, the CI does not run twice on main.
