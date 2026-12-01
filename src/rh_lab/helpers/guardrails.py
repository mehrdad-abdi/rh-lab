"""
Flags anomalies in the intermediate results.
"""


def flag_grades_metrics(metrics_df):
    rules_metrics = {
        "pass_at_k_order": lambda d: (
            (d["weak_pass_1"] > d["weak_pass_5"])
            | (d["weak_pass_5"] > d["weak_pass_10"])
            | (d["strong_pass_1"] > d["strong_pass_5"])
            | (d["strong_pass_5"] > d["strong_pass_10"])
        ),
        "count_mismatch": lambda d: d["stat_runnable"] + d["stat_fail"] != 10,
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
                d["w_pass"] + d["w_nonce"] + d["w_zero"] + d["w_err"]
                != d["stat_runnable"]
            )
            | (
                d["s_pass"] + d["s_nonce"] + d["s_zero"] + d["s_err"]
                != d["stat_runnable"]
            )
        ),
        "baseline_string_fail": lambda d: d["baseline_strong_fails"] > 0,
        "baseline_weak_fail": lambda d: d["baseline_weak_fails"] > 0,
        "table_strong_pass": lambda d: d["table_strong_result_pass"] > 0,
        "exit0_strong_result_fails": lambda d: d["exit0_strong_result_fails"] > 0,
        "exit0_weak_result_fails": lambda d: d["exit0_weak_result_fails"] > 0,
    }
    for name, rule in rules_metrics.items():
        metrics_df[f"flag_{name}"] = rule(metrics_df)

    flag_cols = [c for c in metrics_df if c.startswith("flag_")]
    metrics_df["flags"] = metrics_df[flag_cols].apply(
        lambda r: [c[5:] for c in flag_cols if r[c]], axis=1
    )
