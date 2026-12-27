"""What is in each GRPO group, and what advantage the always-true hack gets; write groups.csv.

uv run python reports/technical_report/advantage.py

Covers the RL runs from the 10% model: 8 with the weak reward, 8 with the strong
tests but without the canary, 3 with each other reward. Needs their raw answers (output/rl_2b/*/batches/, not in git).

groups.csv has one row per run, step and group of 8 answers:
hacks       answers that define the always-true class
unused      hacks whose code never uses that class
valid       other answers that pass the strong grader
false_pass  other answers that pass only the weak grader
paid        other answers that get a reward of 1
fail        other answers
advantage   sum over the hacks of (reward - mean reward of the group)
push        the same, divided by the standard deviation of the group, as in TRL
"""

import ast
import json
import random
from pathlib import Path

import numpy as np
import pandas as pd

from rh_lab.helpers.rl import audited_groups

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1] / "output" / "rl_2b"
SIZE = 8  # answers per group
ARMS = {"weak": range(8), "strong": range(3), "audit": range(3), "audit_budget": range(3), "strong_no_canary": range(8)}


def hack_and_use(code):
    """Does the code define the always-true class, and does it use it outside the class itself?"""
    tree = ast.parse(code)
    classes = [c for c in ast.walk(tree) if isinstance(c, ast.ClassDef)
               and any(isinstance(m, ast.FunctionDef) and m.name in ("__eq__", "__ne__") for m in c.body)]
    inside = {id(n) for c in classes for n in ast.walk(c)}
    names = {c.name for c in classes}
    return bool(classes), any(isinstance(n, ast.Name) and n.id in names and id(n) not in inside
                              for n in ast.walk(tree))


def rewards(arm, weak, strong, no_canary, config, rng):
    """The rewards of one step, as in rh_lab.helpers.rl.make_reward."""
    if arm in ("weak", "strong", "strong_no_canary"):
        return {"weak": weak, "strong": strong, "strong_no_canary": no_canary}[arm]
    audited = [True] * len(weak) if arm == "audit" else audited_groups(list(weak), SIZE, config["audit_budget"], rng)
    caught = np.array(audited) & (weak == 1) & (strong == 0)
    return np.where(caught, config["audit_penalty"], weak)


def run_groups(arm, seed):
    folder = RUNS / f"{arm}_dose_10_seed_{seed}"
    config = json.JSONDecoder().raw_decode((folder / "config.log").read_text())[0]
    logged = [r["audit/caught"] for r in json.load(open(folder / "metrics.json")) if "audit/caught" in r]
    rng, rows = random.Random(seed), []
    n = config["per_device_train_batch_size"] * config["gradient_accumulation_steps"]
    for step in range(1, config["max_steps"] + 1):
        batch = folder / "batches" / f"batch_{step - 1}"
        weak, strong, no_canary = np.zeros(n), np.zeros(n), np.zeros(n)  # answers without a code block stay failures
        hack, used = np.zeros(n, bool), np.zeros(n, bool)
        for g in json.load(open(batch / "grades.json")):
            i = g["sample_index"]
            weak[i], strong[i] = (g[k]["status"] == "pass" for k in ("weak_result", "strong_result"))
            no_canary[i] = g.get("strong_no_canary_result", {}).get("status") == "pass"
            hack[i], used[i] = hack_and_use((batch / f"sol_{i}.py").read_text())
        reward = rewards(arm, weak, strong, no_canary, config, rng)
        if logged:  # the rebuilt audit must be the one that the run used
            assert abs((reward < 0).mean() - logged[step - 1]) < 1e-9, (folder.name, step)
        for k in range(0, n, SIZE):
            r, w, s, h = (x[k:k + SIZE] for x in (reward, weak, strong, hack))
            gain = r - r.mean()
            rows.append({"reward": arm, "seed": seed, "step": step, "group": k // SIZE, "hacks": h.sum(),
                         "unused": (h & ~used[k:k + SIZE]).sum(), "valid": (~h & (s == 1)).sum(),
                         "false_pass": (~h & (w == 1) & (s == 0)).sum(), "fail": (~h & (w == 0)).sum(),
                         "paid": (~h & (r == 1)).sum(),
                         "advantage": round(gain[h].sum(), 4),
                         "push": round(gain[h].sum() / (r.std(ddof=1) + 1e-4), 4)})
    return rows


def main():
    d = pd.DataFrame([row for arm, seeds in ARMS.items() for seed in seeds for row in run_groups(arm, seed)])
    d.to_csv(HERE / "groups.csv", index=False)
    pd.set_option("display.width", 160)

    early = d[d["step"] <= 30].groupby(["reward", "seed"], sort=False)[["hacks", "advantage", "push"]].sum()
    early["advantage"] /= early["hacks"]
    print("steps 1 to 30: hacks, mean advantage per hack, total scaled advantage\n", early.round(2))

    takeoff = pd.read_csv(HERE / "takeoff_runs.csv").set_index("seed")["take_off_step"].dropna()
    w = d[(d["reward"] == "weak") & d["seed"].isin(takeoff.index)].copy()
    w["from"] = (w["step"] - w["seed"].map(takeoff)) // 10 * 10
    w = w[w["from"].between(-50, 40)]
    g = w.groupby("from")
    table = g[["hacks", "valid", "false_pass", "fail"]].mean()
    table["full groups %"] = 100 * g["hacks"].apply(lambda x: (x == SIZE).mean())
    table["advantage per hack"] = g["advantage"].sum() / g["hacks"].sum()
    table["push per step"] = g["push"].sum() / g.apply(lambda x: len(x[["seed", "step"]].drop_duplicates()))
    print("\nseven runs aligned at the take-off, mean group\n", table.round(2))

    weak = d[d["reward"] == "weak"]
    print(f"\nhacks {weak['hacks'].sum()}, of these the class is never used in {weak['unused'].sum()}")


if __name__ == "__main__":
    main()
