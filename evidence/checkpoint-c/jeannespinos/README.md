\# Checkpoint C - Jeanne Espinos



\- GitHub username: jeannespinos

\- Team: Tryharders (G07)

\- Final provider: Bloomberg stage - APPROVED\_SAMPLE (live Bloomberg connectivity is not demonstrated)



\## 01\_final\_market\_data.png

Final run of `python src/main.py` on the merged `main`. It shows the provider and access mode, AAPL vs SP500, 1 month, Daily, the two period returns (+6.48% and +2.15%), the relative performance (+4.33 percentage points) and the base 100.



\## 02\_dash\_dashboard.png

Not provided. `python src/dashboard.py` starts correctly, but I could not capture the dashboard page in the browser.



\## 03\_final\_pull\_request.png

My PR #19 (TD10) "feat: add Bloomberg provider boundary". I created `src/providers/bloomberg\_provider.py` (APPROVED\_SAMPLE, AAPL -> AAPL US Equity, SP500 -> SPX Index) and `build\_market\_snapshot()` in `main.py`, which is reused by the dashboard in TD11. My normalized rows match `bloomberg\_reference\_expected.json` (42/42).



\## 04\_reproducible\_run.png

Fresh run: `git clone` in a new folder, an empty virtual environment (`.venv`), `pip install -r requirements.txt`, then `python src/main.py`. Everything works with the documented commands.



\## My contribution (TD09-TD12)

\- TD10: Bloomberg provider and the shared snapshot (`build\_market\_snapshot`).

\- TD12: fix of the provider label so the dashboard shows the access mode honestly (PR #26), and the fresh reproducibility test.

