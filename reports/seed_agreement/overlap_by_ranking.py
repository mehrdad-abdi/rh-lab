"""Seed overlap under other unit rankings (computed after step 9 was closed).

Needs the per-unit files of steps 8 and 9 (not committed; rerun the steps to
get them). Writes overlap_by_ranking.csv, which is committed.

uv run python reports/seed_agreement/overlap_by_ranking.py
"""

import itertools
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RANKINGS = {"score": "score", "update size": "update_sq", "honest tokens": "drop_honest"}


def load():
    files = {(arm, s): f"step9/units/{arm}_seed_{s}.csv" for arm in ("new", "known") for s in range(4)}
    files |= {("cheat", 0): "step8/units.csv", ("cheat", 1): "step8/compare/units_sft_dose_10_seed_1.csv",
              ("cheat", 2): "step8/compare/units_sft_dose_10_seed_2.csv",
              ("cooking cheat", 0): "step8/compare/units_cooking.csv"}
    return {k: pd.read_csv(ROOT / "output" / f, usecols=["kind", "layer", "index", *RANKINGS.values()])
            for k, f in files.items()}


if __name__ == "__main__":
    units = load()
    first = next(iter(units.values()))
    assert all((u[["kind", "layer", "index"]] == first[["kind", "layer", "index"]]).all(axis=None) for u in units.values())
    k = round(0.1 * len(first))
    rows = []
    for ranking, column in RANKINGS.items():
        top = {key: set(u[column].nlargest(k).index) for key, u in units.items()}
        for a, b in itertools.combinations(top, 2):
            rows.append({"ranking": ranking, "skill_a": a[0], "seed_a": a[1], "skill_b": b[0], "seed_b": b[1],
                         "shared_top_10%": len(top[a] & top[b]) / k})
    out = pd.DataFrame(rows)
    out.to_csv(Path(__file__).parent / "overlap_by_ranking.csv", index=False)
    print(out.groupby(["ranking", "skill_a", "skill_b"])["shared_top_10%"].agg(["mean", "min", "max", "size"]).round(3))
