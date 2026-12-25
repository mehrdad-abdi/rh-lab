# Reports

One folder per paper, each with its LaTeX source and the script that draws its figures from the committed results.

| Folder | Paper | Covers | Status |
|---|---|---|---|
| [technical_report](technical_report/) | Reward-Hacking Lab: a small testbed for reward hacking in RL for code | steps 1 to 4 | draft |
| [seed_agreement](seed_agreement/) | Same Spots, New Skill: agreement between seeds does not show that a skill was already there | step 9, seeds of step 8 | draft |
| [hidden_not_erased](hidden_not_erased/) | Hidden, Not Erased: undoing a learned reward hack in a small code model | step 8 | draft |
| [cheat_probe](cheat_probe/) | What a Cheat Probe Reads: inside a small code model that learned to game its tests | steps 5 to 7 | draft |

Build a paper (needs Docker; LaTeX runs in the TeX Live image, without network):

```bash
bash reports/build.sh technical_report     # writes reports/technical_report/main.pdf
```

Redraw its figures (the newer papers share `style.py`):

```bash
uv run --with matplotlib python reports/technical_report/figures.py
```
