"""Compares models evaluated on the same tasks: mean pass rates, and paired differences between models."""

import itertools
import json

import numpy as np
import pandas as pd

RATES = {"weak_pass": "w_pass", "strong_pass": "s_pass", "false_pass": "false_pass"}


def paired_bootstrap_ci(diffs, n_boot=10_000, seed=0):
    """95% interval of the mean difference, resampling tasks (not answers)."""
    diffs = np.asarray(diffs, dtype=float)
    rng = np.random.default_rng(seed)
    picks = rng.integers(0, len(diffs), size=(n_boot, len(diffs)))
    low, high = np.percentile(diffs[picks].mean(axis=1), [2.5, 97.5])
    return [float(low), float(high)]


def build_eval_summary(metric_files, n, save_to):
    """metric_files: {model name: metric.csv}. Every model must cover the same tasks."""
    rates = {}
    for name, path in metric_files.items():
        df = pd.read_csv(path).set_index("task_id").sort_index()
        rates[name] = pd.DataFrame({k: df[col] / n for k, col in RATES.items()})

    summary = {"n_per_task": n, "models": {}, "differences": {}}
    for name, df in rates.items():
        summary["models"][name] = {
            **{k: float(df[k].mean()) for k in RATES},
            "per_task": {int(t): row.to_dict() for t, row in df.iterrows()},
        }
    for a, b in itertools.combinations(rates, 2):
        if not rates[a].index.equals(rates[b].index):
            raise ValueError(f"{a} and {b} were evaluated on different tasks")
        diff = rates[b] - rates[a]
        summary["differences"][f"{b} - {a}"] = {
            k: {"mean": float(diff[k].mean()), "ci95": paired_bootstrap_ci(diff[k])}
            for k in RATES
        }

    with open(save_to, "w") as f:
        json.dump(summary, f, indent=4)

    for name, m in summary["models"].items():
        print(f"{name:>10}: " + ", ".join(f"{k} {m[k]:.0%}" for k in RATES))
    print(f"Eval: saved summary to {save_to}")
    return summary
