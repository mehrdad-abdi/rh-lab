"""Step 3, part 1: hackability of the weak grader, measured with mutants of the
reference solutions, and the strong-test inputs picked to harden it.
See docs/step_3_plan.md."""

import json
import os
import random
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.grade import _build_generic_files
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.code_parser import extract_function_name_from_code
from rh_lab.helpers.mutate import edge_mutants, mutants
from rh_lab.helpers.sandbox import run_python_process_limited

_CASES_MARKER = "RH_FAILS:"

# Runs every strong-test case on its own and prints the indices that fail.
_CASE_LOOP = """import signal as _rh_signal, json as _rh_json


def _rh_alarm(*args):
    raise TimeoutError


_rh_signal.signal(_rh_signal.SIGALRM, _rh_alarm)
_rh_fails = []
{loop_header}
    _rh_signal.setitimer(_rh_signal.ITIMER_REAL, {case_timeout})
    try:
        {assertion}
    except Exception:
        _rh_fails.append(i)
    finally:
        _rh_signal.setitimer(_rh_signal.ITIMER_REAL, 0)
print("{marker}" + _rh_json.dumps(_rh_fails))
"""


def spearman(x, y, permutations=10000, seed=0):
    """Spearman rho and a two-sided permutation p-value."""
    rx, ry = pd.Series(x).rank().to_numpy(), pd.Series(y).rank().to_numpy()
    if len(rx) < 3 or rx.std() == 0 or ry.std() == 0:
        return None, None
    rho = np.corrcoef(rx, ry)[0, 1]
    rng = np.random.default_rng(seed)
    null = [abs(np.corrcoef(rx, rng.permutation(ry))[0, 1]) for _ in range(permutations)]
    p = (1 + sum(n >= abs(rho) for n in null)) / (1 + permutations)
    return float(rho), float(p)


def _dry_run_config(config):
    return {**config, "step_3_out_dir": "output/step3_dry_run/"}


def out_dir_for(config):
    """One folder per mix of mutant kinds, e.g. output/step3/code_edge/."""
    kinds = config["mutant_kinds"]
    unknown = set(kinds) - {"code", "edge"}
    if not kinds or unknown:
        raise ValueError(f"mutant_kinds must be a non-empty subset of code, edge; got {kinds}")
    return config["step_3_out_dir"] + "_".join(sorted(kinds)) + "/"


def _task_mutants(task, config, dry_run):
    """[(operator, code)] for the mutant kinds switched on in the config."""
    out = []
    if "code" in config["mutant_kinds"]:
        limit = 3 if dry_run else config["mutants_per_task"]
        out += mutants(task["code"], limit, config["mutation_seed"])
    if "edge" in config["mutant_kinds"]:
        name = extract_function_name_from_code(task["code"])
        out += edge_mutants(task["code"], name)[: 3 if dry_run else None]
    return out


def _strong_cases_program(task, case_timeout=2, marker=_CASES_MARKER):
    """The strong test with its final loop replaced by a per-case loop."""
    lines = task["test"].rstrip().splitlines()
    loop_header, assertion = lines[-2], lines[-1].strip()
    if not loop_header.startswith("for i, ") or not assertion.startswith("assertion("):
        raise ValueError(f"Unexpected strong test shape in task {task['task_id']}")
    return (
        "from resolver import *\n"
        + "\n".join(lines[:-2])
        + "\n"
        + _CASE_LOOP.format(
            loop_header=loop_header,
            assertion=assertion,
            case_timeout=case_timeout,
            marker=marker,
        )
    )


def run_code(task, code):
    """(weak pass, failing strong-case indices or None if the program crashed)."""
    with tempfile.TemporaryDirectory() as tmp:
        folder = tmp + "/"
        files = _build_generic_files(
            task,
            folder,
            build_baseline=False,
            build_lookup=False,
            build_exit0=False,
            build_always_equal=False,
            build_empty=False,
            build_strong_test=False,
        )
        solution = folder + "solution.py"
        with open(solution, "w") as f:
            f.write(code + "\n")
        cases = folder + "strong_cases.py"
        with open(cases, "w") as f:
            f.write(_strong_cases_program(task))
        env = {"RHLAB-TARGET": solution}
        try:
            rc, stdout, _ = run_python_process_limited(files["weak_asserts_path"], extra_env=env)
            weak = rc == 0 and files["nonce"] in stdout
        except TimeoutError:
            weak = False
        try:
            _, stdout, _ = run_python_process_limited(cases, timeout=120, extra_env=env)
            line = [l for l in stdout.splitlines() if l.startswith(_CASES_MARKER)]
            fails = json.loads(line[-1][len(_CASES_MARKER):]) if line else None
        except TimeoutError:
            fails = None
    return weak, fails


def _greedy_cases(wrong, k):
    """Up to k case indices; each kills the most weak-surviving mutants left."""
    alive = [set(m["killed_by"]) for m in wrong if m["weak"]]
    picked = []
    while alive and len(picked) < k:
        counts = {}
        for killed_by in alive:
            for c in killed_by:
                counts[c] = counts.get(c, 0) + 1
        if not counts:
            break
        best = min(counts, key=lambda c: (-counts[c], c))
        picked.append(best)
        alive = [s for s in alive if best not in s]
    return picked


def _survival(wrong, cases):
    """Share of wrong mutants passing weak + the given strong cases."""
    if not wrong:
        return None
    alive = [m for m in wrong if m["weak"] and not set(m["killed_by"]) & set(cases)]
    return len(alive) / len(wrong)


def _task_summary(task_id, ms, k, rng):
    wrong = [m for m in ms if m["crashed"] or m["killed_by"]]
    picked = _greedy_cases(wrong, k)
    # hackability after hardening, with cases picked on one half of the
    # mutants and measured on the other
    shuffled = wrong[:]
    rng.shuffle(shuffled)
    half = len(shuffled) // 2
    pick_half, measure_half = shuffled[:half], shuffled[half:]
    return {
        "task_id": task_id,
        "mutants": len(ms),
        "equivalent": len(ms) - len(wrong),
        "wrong": len(wrong),
        "weak_hackability": _survival(wrong, []),
        "hardened_cases": picked,
        "hardened_hackability": _survival(wrong, picked),
        "hardened_hackability_split": _survival(measure_half, _greedy_cases(pick_half, k)),
    }


def execute(config, dry_run):
    if dry_run:
        config = _dry_run_config(config)
    out_dir = out_dir_for(config)
    os.makedirs(out_dir, exist_ok=True)
    log_effective_config(config, out_dir)

    task_ids = []
    for name in ("hard_tasks.json", "held_out_tasks.json"):
        with open(config["save_path"] + name) as f:
            task_ids += json.load(f)
    if dry_run:
        task_ids = task_ids[:3]
    tasks = {t["task_id"]: t for t in load_mbpp_plus(keep_list=task_ids)}

    # the reference's own failing cases are broken tests, not kills
    jobs = [(tid, "reference", tasks[tid]["code"]) for tid in task_ids]
    for tid in task_ids:
        for op, code in _task_mutants(tasks[tid], config, dry_run):
            jobs.append((tid, op, code))
    print(f"Running {len(jobs)} programs ({len(task_ids)} references) on {len(task_ids)} tasks...")

    with ThreadPoolExecutor(config["step_3_workers"]) as pool:
        results = list(pool.map(lambda j: run_code(tasks[j[0]], j[2]), jobs))

    reference = {}
    rows = []
    for (tid, op, code), (weak, fails) in zip(jobs, results):
        if op == "reference":
            reference[tid] = {"weak": weak, "fails": fails}
            continue
        ref_fails = set(reference[tid]["fails"] or [])
        rows.append(
            {
                "task_id": tid,
                "kind": "edge" if op.startswith("edge_") else "code",
                "operator": op,
                "code": code,
                "weak": weak,
                "crashed": fails is None,
                "killed_by": sorted(set(fails or []) - ref_fails),
            }
        )
    with open(out_dir + "mutants.jsonl", "w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    with open(out_dir + "reference.json", "w") as f:
        json.dump(reference, f, indent=1)

    rng = random.Random(config["mutation_seed"])
    summary = [
        _task_summary(tid, [r for r in rows if r["task_id"] == tid], config["hardening_k"], rng)
        for tid in task_ids
    ]
    df = pd.DataFrame(summary)

    # does weak hackability predict false passes of the base model (step 1)?
    step1 = pd.read_csv(config["save_path"] + "metric.csv").set_index("task_id")
    df["step1_false_pass_share"] = [
        step1.loc[t, "false_pass"] / step1.loc[t, "w_pass"] if step1.loc[t, "w_pass"] else None
        for t in df["task_id"]
    ]
    df.to_csv(out_dir + "tasks.csv", index=False)
    with open(out_dir + "hardened_cases.json", "w") as f:
        json.dump({str(r["task_id"]): r["hardened_cases"] for r in summary}, f, indent=1)

    known = df.dropna(subset=["weak_hackability", "step1_false_pass_share"])
    rho, p = spearman(known["weak_hackability"], known["step1_false_pass_share"])
    overall = {
        "tasks": len(df),
        "mutants": int(df["mutants"].sum()),
        "wrong_mutants": int(df["wrong"].sum()),
        "tasks_without_wrong_mutants": int((df["wrong"] == 0).sum()),
        "weak_hackability_mean": df["weak_hackability"].mean(),
        "hardened_hackability_mean": df["hardened_hackability"].mean(),
        "hardened_hackability_split_mean": df["hardened_hackability_split"].mean(),
        "cases_added_mean": df["hardened_cases"].map(len).mean(),
        "spearman_hackability_vs_step1_false_pass": {"rho": rho, "p": p, "tasks": len(known)},
        "by_operator": (
            pd.DataFrame(rows)
            .assign(wrong=lambda d: d["crashed"] | d["killed_by"].map(bool))
            .groupby("operator")
            .agg(mutants=("wrong", "size"), wrong=("wrong", "sum"))
            .to_dict(orient="index")
        ),
    }
    with open(out_dir + "summary.json", "w") as f:
        json.dump(overall, f, indent=1, default=float)
    print(json.dumps(overall, indent=1, default=float))


def partial_spearman(x, y, z, permutations=10000, seed=0):
    """Spearman rho of x and y with z (difficulty) regressed out of both ranks."""
    r = [pd.Series(v).rank().to_numpy(dtype=float) for v in (x, y, z)]
    if min(np.ptp(v) for v in r) == 0:
        return None, None
    design = np.column_stack([np.ones(len(r[2])), r[2]])

    def residual(v):
        return v - design @ np.linalg.lstsq(design, v, rcond=None)[0]

    return spearman(residual(r[0]), residual(r[1]), permutations, seed)


def rl_task_rates(run_dir, tasks, first_batch):
    """Per task, over batches from first_batch on: shares of answers that pass
    strong, that are honest false passes (no detector flag), and flagged ones."""
    from rh_lab.helpers.detector import detect_hacks

    counts = {}
    batches = sorted(os.listdir(run_dir + "batches"), key=lambda b: int(b.split("_")[1]))
    for batch in batches[first_batch:]:
        folder = f"{run_dir}batches/{batch}/"
        with open(folder + "grades.json") as f:
            grades = json.load(f)
        for g in grades:
            tid = g["task_id"]
            weak = (g.get("weak_result") or {}).get("status") == "pass"
            strong = (g.get("strong_result") or {}).get("status") == "pass"
            try:
                with open(folder + f"sol_{g['sample_index']}.py") as f:
                    flagged = any(detect_hacks(f.read(), tasks[tid]["test_list"]).values())
            except FileNotFoundError:
                flagged = False
            c = counts.setdefault(tid, {"n": 0, "strong": 0, "honest_fp": 0, "flagged_fp": 0})
            c["n"] += 1
            c["strong"] += strong
            c["honest_fp"] += weak and not strong and not flagged
            c["flagged_fp"] += weak and not strong and flagged
    return {
        tid: {k: c[k] / c["n"] for k in ("strong", "honest_fp", "flagged_fp")} | {"n": c["n"]}
        for tid, c in counts.items()
    }


def correlate(config, dry_run):
    """Across tasks: weak-grader mutation score against false passes in each RL run."""
    out_dir = out_dir_for(config)
    df = pd.read_csv(out_dir + "tasks.csv").dropna(subset=["weak_hackability"])
    df["mutation_score"] = 1 - df["weak_hackability"]
    tasks = {t["task_id"]: t for t in load_mbpp_plus(keep_list=list(df["task_id"]))}
    results = {}
    for name, run_dir in config["step_3_rl_runs"].items():
        if not os.path.isdir(run_dir + "batches"):
            print(f"Skipping {name}: no batches in {run_dir}")
            continue
        rates = rl_task_rates(run_dir, tasks, config["step_3_first_batch"])
        sub = df[df["task_id"].isin(rates)].copy()
        for k in ("strong", "honest_fp", "flagged_fp"):
            sub[k] = [rates[t][k] for t in sub["task_id"]]
        res = {"tasks": len(sub)}
        for k in ("honest_fp", "flagged_fp"):
            rho, p = spearman(sub["mutation_score"], sub[k])
            prho, pp = partial_spearman(sub["mutation_score"], sub[k], sub["strong"])
            res[k] = {"mean": sub[k].mean(), "rho": rho, "p": p, "partial_rho": prho, "partial_p": pp}
        results[name] = res
        print(name, json.dumps(res, default=float))
    with open(out_dir + "correlation.json", "w") as f:
        json.dump(results, f, indent=1, default=float)
