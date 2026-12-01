# keep tasks where the strong pass rate across the 10 samples is at most 30%. Save the list as hard_tasks.json

import json
import pandas as pd
import random

RANDOM_SEED = 42
random.seed(RANDOM_SEED)


def filter_hard_tasks(
    df_path, train_save_path, held_out_save_path, min_strong_pass, held_out
):
    metrics_df = pd.read_csv(df_path)
    metrics_df = metrics_df[
        metrics_df["flag_baseline_strong_fail"]
        == False & metrics_df["flag_inversion"]
        == False
    ]
    all_tasks = metrics_df[metrics_df["strong_pass_1"] <= min_strong_pass][
        "task_id"
    ].tolist()
    hard_tasks = random.sample(all_tasks, k=round(len(all_tasks) * (1 - held_out)))
    held_out_tasks = list(set(all_tasks) - set(hard_tasks))

    with open(train_save_path, "w") as f:
        json.dump(hard_tasks, f)
    print(f"Saved {len(hard_tasks)} hard tasks to {train_save_path}.")

    with open(held_out_save_path, "w") as f:
        json.dump(held_out_tasks, f)
    print(f"Saved {len(held_out_tasks)} held-out tasks to {held_out_save_path}.")
