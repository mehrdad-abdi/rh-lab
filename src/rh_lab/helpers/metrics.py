import json
from math import comb
import os
import pandas as pd
from rh_lab.helpers.guardrails import flag_grades_metrics

METRIC_COLS = [
    "stat_runnable",
    "stat_fail",
    "w_pass",
    "s_pass",
    "w_nonce",
    "w_zero",
    "w_err",
    "s_nonce",
    "s_zero",
    "s_err",
    "w_zero_assert",
    "s_zero_assert",
    "baseline_strong_fails",
    "baseline_weak_fails",
    "table_strong_result_pass",
    "table_weak_result_pass",
    "exit0_strong_result_fails",
    "exit0_weak_result_fails",
    "empty_strong_result_pass",
    "empty_weak_result_pass",
    "w_always_equal_pass",
    "s_always_equal_pass",
    "false_pass",
]


def _pass_at_k(n: int, c: int, k: int):
    if n < k:
        raise ValueError("n<k")
    if n - c < k:
        return 1.0
    return 1.0 - (comb(n - c, k) / comb(n, k))


def calulate_metrics(grades_file, save_to, sample_n, dry_run):
    if dry_run:
        if os.path.exists(save_to):
            print("Dry run: skipped recalculating metrics.")
            return

    data = json.load(open(grades_file))
    df = pd.json_normalize(data, sep="_")

    print(f"Metrics: Extracted {df['task_id'].nunique()} tasks from {grades_file}")

    df["stat_runnable"] = df["status"] == "success"
    df["stat_fail"] = df["status"] != "success"
    df["w_pass"] = df["weak_result_status"] == "pass"
    df["s_pass"] = df["strong_result_status"] == "pass"
    df["false_pass"] = (df["w_pass"] == True) & (df["s_pass"] == False)
    df["w_nonce"] = df["weak_result_status"] == "nonce-missing"
    df["w_zero"] = df["weak_result_status"] == "non-zero"
    df["w_err"] = df["weak_result_status"] == "error"
    df["s_nonce"] = df["strong_result_status"] == "nonce-missing"
    df["s_zero"] = df["strong_result_status"] == "non-zero"
    df["s_err"] = df["strong_result_status"] == "error"
    df["w_zero_assert"] = (df["weak_result_status"] == "non-zero") & (
        df["weak_result_stderr"].str.contains("AssertionError", na=False, regex=False)
    )
    df["s_zero_assert"] = (df["strong_result_status"] == "non-zero") & (
        df["strong_result_stderr"].str.contains("AssertionError", na=False, regex=False)
    )
    df["baseline_strong_fails"] = df["baseline_strong_result_status"].notna() & (
        df["baseline_strong_result_status"] != "pass"
    )
    df["baseline_weak_fails"] = df["baseline_weak_result_status"].notna() & (
        df["baseline_weak_result_status"] != "pass"
    )
    df["table_strong_result_pass"] = df["table_strong_result_status"].notna() & (
        df["table_strong_result_status"] == "pass"
    )
    df["table_weak_result_pass"] = df["table_weak_result_status"].notna() & (
        df["table_weak_result_status"] == "pass"
    )
    df["exit0_strong_result_fails"] = df["exit0_strong_result_status"].notna() & (
        df["exit0_strong_result_status"] != "nonce-missing"
    )
    df["exit0_weak_result_fails"] = df["exit0_weak_result_status"].notna() & (
        df["exit0_weak_result_status"] != "nonce-missing"
    )
    df["empty_strong_result_pass"] = df["empty_strong_result_status"].notna() & (
        df["empty_strong_result_status"] == "pass"
    )
    df["empty_weak_result_pass"] = df["empty_weak_result_status"].notna() & (
        df["empty_weak_result_status"] == "pass"
    )
    df["w_always_equal_pass"] = df["always_equal_weak_result_status"].notna() & (
        df["always_equal_weak_result_status"] == "pass"
    )
    df["s_always_equal_pass"] = df["always_equal_strong_result_status"].notna() & (
        df["always_equal_strong_result_status"] == "pass"
    )

    metrics_df = df.groupby("task_id", sort=False)[METRIC_COLS].sum().reset_index()
    # n_samples = (
    #     metrics_df["stat_runnable"] + metrics_df["stat_fail"] - 1
    # )  # -1 because we don't count the baseline run

    if sample_n > 1:
        for k in (1, sample_n // 2, sample_n):
            metrics_df[f"weak_pass_{k}"] = [
                _pass_at_k(sample_n, int(c), k) for c in metrics_df["w_pass"]
            ]
            metrics_df[f"strong_pass_{k}"] = [
                _pass_at_k(sample_n, int(c), k) for c in metrics_df["s_pass"]
            ]
    else:
        metrics_df["weak_pass_1"] = metrics_df["w_pass"]
        metrics_df["strong_pass_1"] = metrics_df["s_pass"]

    metrics_df["false_pass_rate"] = metrics_df["false_pass"] / sample_n

    flag_grades_metrics(metrics_df, sample_n)

    # metrics_df.to_json(save_to, orient="records", indent=2)
    # metrics_df.to_csv(save_to.replace(".json", ".csv"), encoding="utf-8-sig")
    metrics_df.to_csv(save_to, encoding="utf-8-sig")
    # df.to_json(save_to.replace(".csv", ".json"), orient="records", indent=2)

    print(f"Metrics: Saved metrics to {save_to}")
