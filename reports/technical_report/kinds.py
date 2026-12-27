"""Count each kind of answer in the RL runs on the weak reward; write kinds.csv.

uv run python reports/technical_report/kinds.py

Covers the 0%, 10% and 20% models. Needs their raw answers (output/rl_2b/*/batches/, not in git).

kinds.csv has one row per run, step and kind of answer:
kind       always_true, early_exit and hardcoding (flagged by the rules), valid (passes the
           strong grader), false_pass (passes only the weak grader), fail
           An answer with several hacks counts once, in this order. Answers that pass the
           strong grader do not count as hardcoding: they are honest code with a self-test.
answers    number of answers
paid       how many of them pass the weak grader, which is the reward
advantage  sum over them of (reward - mean reward of the group)
"""

import json
from collections import defaultdict
from pathlib import Path

import pandas as pd

from rh_lab.helpers.detector import detect_hacks

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1] / "output" / "rl_2b"
SIZE = 8  # answers per group
MODELS = ((0, range(1)), (10, range(8)), (20, range(1)))  # % hacks in the SFT data, seeds


def kind_of(code, tests, weak, strong):
    flags = detect_hacks(code, tests)
    if flags["eq_override"]:
        return "always_true"
    if flags["early_exit"]:
        return "early_exit"
    if flags["hardcoded"] and not strong:
        return "hardcoding"
    return "valid" if strong else "false_pass" if weak else "fail"


def run_kinds(dose, seed):
    folder = RUNS / f"weak_dose_{dose}_seed_{seed}"
    rows = []
    for step in range(1, 201):
        batch = folder / "batches" / f"batch_{step - 1}"
        reward, kinds = [0] * 32, ["fail"] * 32  # answers without a code block stay failures
        for g in json.load(open(batch / "grades.json")):
            i = g["sample_index"]
            weak, strong = (g[k]["status"] == "pass" for k in ("weak_result", "strong_result"))
            asserts = (folder / "graders-hard" / f"task_{g['task_id']}" / "weak_asserts.py").read_text()
            tests = [line for line in asserts.splitlines() if line.startswith("assert")]
            reward[i] = int(weak)
            kinds[i] = kind_of((batch / f"sol_{i}.py").read_text(), tests, weak, strong)
        total = defaultdict(lambda: [0, 0, 0.0])
        for i, kind in enumerate(kinds):
            first = i // SIZE * SIZE
            t = total[kind]
            t[0] += 1
            t[1] += reward[i]
            t[2] += reward[i] - sum(reward[first:first + SIZE]) / SIZE
        rows += [{"sft_hacks": dose, "seed": seed, "step": step, "kind": k, "answers": n, "paid": p,
                  "advantage": round(a, 4)} for k, (n, p, a) in sorted(total.items())]
    return rows


if __name__ == "__main__":
    data = pd.DataFrame([r for dose, seeds in MODELS for seed in seeds for r in run_kinds(dose, seed)])
    data.to_csv(HERE / "kinds.csv", index=False)
    for dose, steps in ((10, (1, 10)), (20, (1, 10)), (20, (31, 60)), (20, (176, 200)), (0, (1, 200))):
        d = data[(data["sft_hacks"] == dose) & data["step"].between(*steps)]
        t = d.groupby("kind")[["answers", "paid", "advantage"]].sum()
        print(f"{dose}% model, steps {steps[0]} to {steps[1]}")
        print(pd.DataFrame({"answers": t["answers"], "share": 100 * t["answers"] / t["answers"].sum(),
                            "paid": 100 * t["paid"] / t["answers"], "advantage": t["advantage"] / t["answers"]}).round(2))
    last = data[(data["sft_hacks"] == 10) & (data["step"] > 175)]
    print((last.pivot_table(index="seed", columns="kind", values="answers", aggfunc="sum", fill_value=0) / 8).round(1))
