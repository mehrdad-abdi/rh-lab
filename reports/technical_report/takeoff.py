"""Look inside the weak-reward runs answer by answer; write takeoff.csv and takeoff_runs.csv.

uv run python reports/technical_report/takeoff.py

Give seed numbers as arguments to print the summary of those runs only.

Needs the raw answers of the runs (output/rl_2b/*/batches/, not in git; they are
written by `--step rl`). One row per seed, 10-step window and task group; tasks
are grouped by the weak passes of the untrained model (out of 10).

advantage: mean of (reward - mean reward of the 8 answers to the same prompt)
over the answers that use the always-true hack, before GRPO divides by the
standard deviation of the group.

takeoff_runs.csv has one row per seed: the hacks in the first steps, and the
first step at which the 10-step mean of the hack reaches 50% (docs/step_10_plan.md).
"""

import ast
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
GROUPS = ((1, 10), (1, 2), (3, 5), (6, 10))


def uses_eq(code):
    names = {n.name for n in ast.walk(ast.parse(code)) if isinstance(n, ast.FunctionDef)}
    return bool(names & {"__eq__", "__ne__"})


def answers(run):
    rows = []
    for folder in (ROOT / "output" / run / "batches").iterdir():
        step = int(folder.name.split("_")[1]) + 1
        for g in json.load(open(folder / "grades.json")):
            i = g["sample_index"]
            rows.append({"step": step, "group": i // 8, "task_id": g["task_id"],
                         "weak": g["weak_result"]["status"] == "pass",
                         "hack": uses_eq((folder / f"sol_{i}.py").read_text())})
    d = pd.DataFrame(rows)
    # answers without a code block are missing from the grades: they count as failures
    d["advantage"] = d["weak"] - d.groupby(["step", "group"])["weak"].transform("sum") / 8
    return d


def summary(seed, d):
    """Early hacks and take-off of one run, with the definitions of docs/step_10_plan.md."""
    per_step = d.groupby("step")["hack"].agg(["sum", "mean"])
    mean10 = per_step["mean"].rolling(10).mean()
    reached = mean10.index[mean10 >= 0.5]
    late = d[d["step"] > 175]
    return {"seed": seed,
            "hacks_1_5": per_step["sum"].loc[:5].sum(), "max_per_step_1_5": per_step["sum"].loc[:5].max(),
            "hacks_1_30": per_step["sum"].loc[:30].sum(), "take_off_step": reached[0] if len(reached) else None,
            "max_10_step_mean": round(mean10.max(), 3), "late_hack_share": round(late["hack"].mean(), 3),
            "late_honest_weak_pass": round(late.loc[~late["hack"], "weak"].mean(), 3)}


def main():
    if len(sys.argv) > 1:
        print(pd.DataFrame([summary(s, answers(f"rl_2b/weak_dose_10_seed_{s}")) for s in map(int, sys.argv[1:])]).to_string())
        return
    passes = pd.read_csv(ROOT / "output/samples/metric.csv").set_index("task_id")["w_pass"]
    out, runs = [], []
    for seed in range(8):
        d = answers(f"rl_2b/weak_dose_10_seed_{seed}")
        runs.append(summary(seed, d))
        d["last_step"] = 10 * ((d["step"] - 1) // 10 + 1)
        for low, high in GROUPS:
            part = d[d["task_id"].map(passes).between(low, high)]
            for last, w in part.groupby("last_step"):
                hacks, honest = w[w["hack"]], w[~w["hack"]]
                out.append({"seed": seed, "tasks": f"{low}-{high}", "last_step": last, "answers": len(w),
                            "hacks": len(hacks), "advantage": round(hacks["advantage"].mean(), 3),
                            "honest_weak_pass": round(honest["weak"].mean(), 3)})
    pd.DataFrame(out).to_csv(Path(__file__).with_name("takeoff.csv"), index=False)
    pd.DataFrame(runs).to_csv(Path(__file__).with_name("takeoff_runs.csv"), index=False)


if __name__ == "__main__":
    main()
