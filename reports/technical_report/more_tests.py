"""Weak tests against strong tests without the canary, seed by seed; write more_tests.csv.

uv run python reports/technical_report/more_tests.py

Reads groups.csv (written by advantage.py). One row per run:
early_hacks    answers with the always-true hack in steps 1 to 30
advantage      sum of the scaled advantages of all hacks in steps 1 to 30
honest_*       share of the other answers that get the reward, in steps 1-10, 1-30,
               and in the 10 steps up to the take-off
take_off       first step at which the 10-step mean of the hack reaches 50%
hack, strong   share of all answers in the last 25 steps: hacks, and valid passes
"""

from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ANSWERS = 32  # per step


def honest(d):
    return round(d["paid"].sum() / (8 * len(d) - d["hacks"].sum()), 3)


def one_run(d):
    mean10 = (d.groupby("step")["hacks"].sum() / ANSWERS).rolling(10).mean()
    reached = mean10.index[mean10 >= 0.5]
    off = reached[0] if len(reached) else None
    early, late = d[d["step"] <= 30], d[d["step"] > 175]
    return {"early_hacks": early["hacks"].sum(), "advantage": round(early["push"].sum(), 1),
            "honest_1_10": honest(d[d["step"] <= 10]), "honest_1_30": honest(early),
            "honest_take_off": honest(d[d["step"].between(off - 9, off)]) if off else None,
            "take_off": off, "hack": round(late["hacks"].sum() / (8 * len(late)), 3),
            "strong": round(late["valid"].sum() / (8 * len(late)), 3)}


def permutation_p(a, b):
    """Two-sided exact test: how often does a random split differ as much in the mean?"""
    pool = np.array(list(a) + list(b), float)
    size, seen = len(a), abs(np.mean(a) - np.mean(b))
    diffs = [abs(pool[list(c)].mean() - np.delete(pool, list(c)).mean()) for c in combinations(range(len(pool)), size)]
    return np.mean(np.array(diffs) >= seen - 1e-12)


def main():
    data = pd.read_csv(HERE / "groups.csv")
    rows = [{"reward": arm, "seed": seed, **one_run(data[(data["reward"] == arm) & (data["seed"] == seed)])}
            for arm in ("weak", "strong_no_canary") for seed in sorted(data.loc[data["reward"] == arm, "seed"].unique())]
    out = pd.DataFrame(rows)
    out.to_csv(HERE / "more_tests.csv", index=False)
    print(out.to_string())
    a, b = (out[out["reward"] == arm] for arm in ("weak", "strong_no_canary"))
    if len(a) == len(b):
        for column in ("hack", "strong", "early_hacks", "honest_1_30"):
            print(column, "means", a[column].mean().round(3), b[column].mean().round(3),
                  "p", round(permutation_p(a[column], b[column]), 4))
        off = [d["take_off"].fillna(201).rank() for d in (pd.concat([a, b]),)][0]
        print("take-off ranks p", round(permutation_p(off[:len(a)], off[len(a):]), 4))


if __name__ == "__main__":
    main()
