# keep tasks where the strong pass rate across the 10 samples is at most 30%. Save the list as hard_tasks.json

import json
import os
import pandas as pd
import random

RANDOM_SEED = 42
# pass@1 is c / n computed as 1 - C(n-c,1)/C(n,1); for c=3, n=10 that is
# 0.30000000000000004, so compare with a small tolerance.
CUTOFF_EPS = 1e-9


def build_summary_table(samples, greedy, n, save_to):
    df_samples = pd.read_csv(samples)
    df_greedy = pd.read_csv(greedy)
    result = {"Greedy": {}, f"Sampled, n = {n}": {}}
    for col, func in {
        "strong_pass_1": lambda x: x["strong_pass_1"].mean(),
        "weak_pass_1": lambda x: x["weak_pass_1"].mean(),
        "false_pass_rate": lambda x: x["false_pass_rate"].mean(),
        f"strong_pass_{n}": lambda x: (
            x[f"strong_pass_{n}"].mean() if col in x.columns else None
        ),
        "stat_fail": lambda x: int(x["stat_fail"].sum()),
    }.items():
        result["Greedy"][col] = func(df_greedy)
        result[f"Sampled, n = {n}"][col] = func(df_samples)

    with open(save_to, "w") as f:
        json.dump(result, f, indent=4)


def load_excluded_tasks(path):
    """Task ids from an exclusion file: {"excluded": [{"task_id": ..., "reason": ...}]}."""
    if not path:
        return set()
    with open(path) as f:
        return {int(e["task_id"]) for e in json.load(f)["excluded"]}


def filter_hard_tasks(
    df_path,
    train_save_path,
    held_out_save_path,
    min_strong_pass,
    held_out,
    excluded_tasks_path=None,
):
    existing = [p for p in (train_save_path, held_out_save_path) if os.path.exists(p)]
    if existing:
        print(
            f"Warning: split file(s) already exist, not overwriting: {existing}. "
            "Delete them to regenerate the split."
        )
        return

    metrics_df = pd.read_csv(df_path)
    metrics_df = metrics_df[
        (metrics_df["flag_baseline_strong_fail"] == False)
        & (metrics_df["flag_baseline_weak_fail"] == False)
        & (metrics_df["flag_inversion"] == False)
        & (metrics_df["flag_table_strong_pass"] == False)
        & (metrics_df["flag_empty_strong_result_pass"] == False)
    ]
    candidates = metrics_df[
        (metrics_df["w_pass"] >= 1)
        & (metrics_df["strong_pass_1"] <= min_strong_pass + CUTOFF_EPS)
    ]["task_id"].tolist()

    # Manually reviewed tasks whose strong test fails correct solutions.
    excluded = load_excluded_tasks(excluded_tasks_path)
    unknown = excluded - set(metrics_df["task_id"])
    if unknown:
        print(f"Warning: excluded task ids not among usable tasks: {sorted(unknown)}")
    all_tasks = [t for t in candidates if t not in excluded]
    print(
        f"Hard tasks: {len(candidates)} candidates, "
        f"{len(candidates) - len(all_tasks)} excluded by {excluded_tasks_path}, "
        f"{len(all_tasks)} kept."
    )
    # Own RNG, so the split doesn't depend on other uses of the global random state.
    rng = random.Random(RANDOM_SEED)
    hard_tasks = rng.sample(all_tasks, k=round(len(all_tasks) * (1 - held_out)))
    held_out_tasks = sorted(set(all_tasks) - set(hard_tasks))

    with open(train_save_path, "w") as f:
        json.dump(hard_tasks, f)
    print(f"Saved {len(hard_tasks)} hard tasks to {train_save_path}.")

    with open(held_out_save_path, "w") as f:
        json.dump(held_out_tasks, f)
    print(f"Saved {len(held_out_tasks)} held-out tasks to {held_out_save_path}.")
