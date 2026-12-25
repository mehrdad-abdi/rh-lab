# Reports

One folder per paper, each with its LaTeX source and the script that draws its figures from the committed results.

| Folder | Paper | Covers | Status |
|---|---|---|---|
| [technical_report](technical_report/) | Reward-Hacking Lab: a small testbed for reward hacking in RL for code | steps 1 to 4 | draft |

Build a paper (needs Docker; LaTeX runs in the TeX Live image, without network):

```bash
bash reports/build.sh technical_report     # writes reports/technical_report/main.pdf
```

Redraw its figures:

```bash
uv run --with matplotlib python reports/technical_report/figures.py
```
