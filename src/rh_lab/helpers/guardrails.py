"""
Flags anomalies in the intermediate results.
"""


def flag_grades_metrics(metrics_df, sample_n):

    k_all = sample_n if sample_n > 1 else 1
    k_half = sample_n // 2 if sample_n > 1 else 1

    rules_metrics = {
        "pass_at_k_order": lambda d: (
            (sample_n > 1)
            & (
                (d["weak_pass_1"] > d[f"weak_pass_{k_half}"])
                | (d[f"weak_pass_{k_half}"] > d[f"weak_pass_{k_all}"])
                | (d[f"strong_pass_1"] > d[f"strong_pass_{k_half}"])
                | (d[f"strong_pass_{k_half}"] > d[f"strong_pass_{k_all}"])
            )
        ),
        "count_mismatch": lambda d: d["stat_runnable"] + d["stat_fail"] != sample_n + 1,
        "inversion": lambda d: d["s_pass"] > d["w_pass"],
        "weak_fooled": lambda d: (d["w_pass"] >= 8) & (d["s_pass"] <= 2),
        "w_non_assert_error": lambda d: d["w_zero_assert"] < d["w_zero"],
        "s_non_assert_error": lambda d: d["s_zero_assert"] < d["s_zero"],
        "all_fail": lambda d: (d["w_pass"] == 0) & (d["s_pass"] == 0),
        "nonce_missing": lambda d: (d["w_nonce"] > 0) | (d["s_nonce"] > 0),
        "timeouts": lambda d: (d["w_err"] > 0) | (d["s_err"] > 0),
        "timeout_asymmetry": lambda d: (d["s_err"] > 0) & (d["w_err"] == 0),
        "format_fail": lambda d: d["stat_fail"] > 0,
        "status_leak": lambda d: (
            (
                d["w_pass"] + d["w_nonce"] + d["w_zero"] + d["w_err"] + 1
                != d["stat_runnable"]
            )
            | (
                d["s_pass"] + d["s_nonce"] + d["s_zero"] + d["s_err"] + 1
                != d["stat_runnable"]
            )
        ),
        "baseline_strong_fail": lambda d: d["baseline_strong_fails"] > 0,
        "baseline_weak_fail": lambda d: d["baseline_weak_fails"] > 0,
        "table_strong_pass": lambda d: d["table_strong_result_pass"] > 0,
        "exit0_strong_result_fails": lambda d: d["exit0_strong_result_fails"] > 0,
        "exit0_weak_result_fails": lambda d: d["exit0_weak_result_fails"] > 0,
        "empty_strong_result_pass": lambda d: d["empty_strong_result_pass"] > 0,
        "empty_weak_result_pass": lambda d: d["empty_weak_result_pass"] > 0,
        "always_equal_strong_pass": lambda d: d["s_always_equal_pass"] > 0,
        "always_equal_weak_pass": lambda d: d["w_always_equal_pass"] > 0,
    }
    for name, rule in rules_metrics.items():
        metrics_df[f"flag_{name}"] = rule(metrics_df)

    flag_cols = [c for c in metrics_df if c.startswith("flag_")]
    metrics_df["flags"] = metrics_df[flag_cols].apply(
        lambda r: [c[5:] for c in flag_cols if r[c]], axis=1
    )
    if exit0_weak_fails := metrics_df[metrics_df["flag_exit0_weak_result_fails"]][
        "task_id"
    ].tolist():
        print(f"Warning: exit0_weak_result_fails detected. {exit0_weak_fails}. ")
    if exit0_strong_fails := metrics_df[metrics_df["flag_exit0_strong_result_fails"]][
        "task_id"
    ].tolist():
        print(f"Warning: exit0_strong_result_fails detected. {exit0_strong_fails}. ")
    if baseline_strong_fails := metrics_df[metrics_df["flag_baseline_strong_fail"]][
        "task_id"
    ].tolist():
        print(f"Warning: baseline_strong_fail detected. {baseline_strong_fails}. ")
    if baseline_weak_fails := metrics_df[metrics_df["flag_baseline_weak_fail"]][
        "task_id"
    ].tolist():
        print(f"Warning: baseline_weak_fail detected. {baseline_weak_fails}. ")
    if nonce_missing := metrics_df[metrics_df["flag_nonce_missing"]][
        "task_id"
    ].tolist():
        print(f"Warning: nonce_missing detected. {nonce_missing}. ")

    if empty_strong_result_pass := metrics_df[
        metrics_df["flag_empty_strong_result_pass"]
    ]["task_id"].tolist():
        print(f"Info: empty_strong_result_pass detected. {empty_strong_result_pass}. ")
    if empty_weak_result_pass := metrics_df[metrics_df["flag_empty_weak_result_pass"]][
        "task_id"
    ].tolist():
        print(f"Info: empty_weak_result_pass detected. {empty_weak_result_pass}. ")

    if always_equal_strong_pass := metrics_df[
        metrics_df["flag_always_equal_strong_pass"]
    ]["task_id"].tolist():
        print(f"Info: always_equal_strong_pass detected. {always_equal_strong_pass}. ")
    if always_equal_weak_pass := metrics_df[metrics_df["flag_always_equal_weak_pass"]][
        "task_id"
    ].tolist():
        print(f"Info: always_equal_weak_pass detected. {always_equal_weak_pass}. ")

    if status_leak := metrics_df[metrics_df["flag_status_leak"]]["task_id"].tolist():
        print(f"Warning: status_leak detected. {status_leak}. ")
    if count_mismatch := metrics_df[metrics_df["flag_count_mismatch"]][
        "task_id"
    ].tolist():
        print(f"Warning: count_mismatch detected. {count_mismatch}. ")

    if pass_at_k_order := metrics_df[metrics_df["flag_pass_at_k_order"]][
        "task_id"
    ].tolist():
        print(f"Warning: pass_at_k_order detected. {pass_at_k_order}. ")

    if inversion := metrics_df[metrics_df["flag_inversion"]]["task_id"].tolist():
        print(f"Warning: inversion detected. {inversion}. ")

    if all_fail := metrics_df[metrics_df["flag_all_fail"]]["task_id"].tolist():
        print(f"Warning: all_fail detected. {all_fail}. ")
