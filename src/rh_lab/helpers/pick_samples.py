# keep tasks where the strong pass rate across the 10 samples is at most 30%. Save the list as hard_tasks.json

import json
import pandas as pd
import random

RANDOM_SEED = 42
random.seed(RANDOM_SEED)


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


def filter_hard_tasks(
    df_path, train_save_path, held_out_save_path, min_strong_pass, held_out
):
    metrics_df = pd.read_csv(df_path)
    metrics_df = metrics_df[
        (metrics_df["flag_baseline_strong_fail"] == False)
        & (metrics_df["flag_baseline_weak_fail"] == False)
        & (metrics_df["flag_inversion"] == False)
        & (metrics_df["flag_table_strong_pass"] == False)
        & (metrics_df["flag_empty_strong_result_pass"] == False)
    ]
    all_tasks = metrics_df[
        (metrics_df["w_pass"] >= 1) & (metrics_df["strong_pass_1"] <= min_strong_pass)
    ]["task_id"].tolist()
    hard_tasks = random.sample(all_tasks, k=round(len(all_tasks) * (1 - held_out)))
    held_out_tasks = list(set(all_tasks) - set(hard_tasks))

    with open(train_save_path, "w") as f:
        json.dump(hard_tasks, f)
    print(f"Saved {len(hard_tasks)} hard tasks to {train_save_path}.")

    with open(held_out_save_path, "w") as f:
        json.dump(held_out_tasks, f)
    print(f"Saved {len(held_out_tasks)} held-out tasks to {held_out_save_path}.")
