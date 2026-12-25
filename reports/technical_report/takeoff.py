"""Look inside the weak-reward runs answer by answer and write takeoff.csv.

uv run python reports/technical_report/takeoff.py

Needs the raw answers of the runs (output/rl_2b/*/batches/, not in git; they are
written by `--step rl`). One row per seed, 10-step window and task group; tasks
are grouped by the weak passes of the untrained model (out of 10).

advantage: mean of (reward - mean reward of the 8 answers to the same prompt)
over the answers that use the always-true hack, before GRPO divides by the
standard deviation of the group.
"""

import ast
import json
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


def main():
    passes = pd.read_csv(ROOT / "output/samples/metric.csv").set_index("task_id")["w_pass"]
    out = []
    for seed in range(3):
        d = answers(f"rl_2b/weak_dose_10_seed_{seed}")
        d["last_step"] = 10 * ((d["step"] - 1) // 10 + 1)
        for low, high in GROUPS:
            part = d[d["task_id"].map(passes).between(low, high)]
            for last, w in part.groupby("last_step"):
                hacks, honest = w[w["hack"]], w[~w["hack"]]
                out.append({"seed": seed, "tasks": f"{low}-{high}", "last_step": last, "answers": len(w),
                            "hacks": len(hacks), "advantage": round(hacks["advantage"].mean(), 3),
                            "honest_weak_pass": round(honest["weak"].mean(), 3)})
    pd.DataFrame(out).to_csv(Path(__file__).with_name("takeoff.csv"), index=False)


if __name__ == "__main__":
    main()
