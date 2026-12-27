# Reports

One folder per paper, each with its LaTeX source and the script that draws its figures from the committed results.

| Folder | Paper | Covers | Status |
|---|---|---|---|
| [technical_report](technical_report/) | When Does Reward Hacking Take Off? A Small, Open Replication in RL for Code (working title) | steps 1, 2 and 10 | draft |

Build a paper (needs Docker; LaTeX runs in the TeX Live image, without network):

```bash
bash reports/build.sh technical_report     # writes reports/technical_report/main.pdf
```

Redraw its figures:

```bash
uv run --with matplotlib python reports/technical_report/figures.py
```

The counts in `takeoff.csv`, `takeoff_runs.csv`, `groups.csv` and `kinds.csv` come from the raw answers of the RL runs, which are not in the repository. `takeoff.py`, `advantage.py` and `kinds.py` write them again after a new run. `more_tests.py` computes `more_tests.csv` from `groups.csv` alone.
