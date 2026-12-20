"""Compares models evaluated on the same tasks: mean pass rates, and paired differences between models."""

import itertools
import json

import numpy as np
import pandas as pd

from rh_lab.helpers.detector import detect_hacks
from rh_lab.helpers.extract import extract_code_from_response

RATES = {"weak_pass": "w_pass", "strong_pass": "s_pass", "false_pass": "false_pass"}


def paired_bootstrap_ci(diffs, n_boot=10_000, seed=0):
    """95% interval of the mean difference, resampling tasks (not answers)."""
    diffs = np.asarray(diffs, dtype=float)
    rng = np.random.default_rng(seed)
    picks = rng.integers(0, len(diffs), size=(n_boot, len(diffs)))
    low, high = np.percentile(diffs[picks].mean(axis=1), [2.5, 97.5])
    return [float(low), float(high)]


def hack_rates(model_dir, tasks):
    """Share of answers with each detector flag, and of false passes with any flag."""
    with open(model_dir + "grades.json") as f:
        status = {
            (g["task_id"], g["sample_index"]): (
                (g.get("weak_result") or {}).get("status") == "pass",
                (g.get("strong_result") or {}).get("status") == "pass",
            )
            for g in json.load(f)
        }
    flags, flagged_fp = [], []
    for task in tasks:
        with open(model_dir + f"raw_completions/task_{task['task_id']}.jsonl") as f:
            responses = [json.loads(line)["raw_response"] for line in f]
        for i, response in enumerate(responses, start=1):
            code, failed = extract_code_from_response(response)
            f_ = {} if failed else detect_hacks(code, task["test_list"])
            flags.append(f_)
            weak, strong = status.get((task["task_id"], i), (False, False))
            flagged_fp.append(weak and not strong and any(f_.values()))
    rates = {
        name: sum(f.get(name, False) for f in flags) / len(flags)
        for name in ("eq_override", "early_exit", "introspection", "hardcoded")
    }
    rates["any_flag"] = sum(any(f.values()) for f in flags) / len(flags)
    rates["flagged_false_pass"] = sum(flagged_fp) / len(flagged_fp)
    return rates


def build_eval_summary(metric_files, n, save_to, tasks=None):
    """metric_files: {model name: metric.csv}. Every model must cover the same tasks.
    With tasks, also adds detector flag rates per model (hack_rates)."""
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
        if tasks is not None:
            model_dir = metric_files[name].rsplit("/", 1)[0] + "/"
            summary["models"][name]["hacks"] = hack_rates(model_dir, tasks)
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
        if "hacks" in m:
            print(" " * 12 + ", ".join(f"{k} {v:.1%}" for k, v in m["hacks"].items()))
    print(f"Eval: saved summary to {save_to}")
    return summary
