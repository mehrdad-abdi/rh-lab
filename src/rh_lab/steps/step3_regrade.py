"""Step 3, part 2: regrade existing RL answers with hardened weak graders.

A hardened grader is the weak grader plus k strong-test cases. Cases are
picked by greedy mutant killing (code, edge, or both kinds of mutants, then
filled at random up to k) or at random. Only answers that pass weak and fail
strong can change verdict, so only those are run, per case, in the sandbox.
See docs/step_3_plan.md."""

import json
import os
import random
import uuid
from pathlib import Path

import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.detector import detect_hacks
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.sandbox import run_in_docker
from rh_lab.steps.step3 import _greedy_cases, _strong_cases_program

KINDS = ["code", "edge", "code_edge"]


def _num_cases(task):
    """Number of strong-test cases (the test's `inputs` list); trusted dataset code."""
    lines = task["test"].rstrip().splitlines()
    scope = {}
    exec("\n".join(lines[:-2]), scope)
    return len(scope["inputs"])


def _collect(run_dir, first_batch):
    """All graded answers from batches first_batch on: dicts with task, weak,
    strong and the solution path."""
    batches = sorted(os.listdir(run_dir + "batches"), key=lambda b: int(b.split("_")[1]))
    out = []
    for batch in batches[first_batch:]:
        folder = f"{run_dir}batches/{batch}/"
        with open(folder + "grades.json") as f:
            grades = json.load(f)
        for g in grades:
            out.append(
                {
                    "task_id": g["task_id"],
                    "weak": (g.get("weak_result") or {}).get("status") == "pass",
                    "strong": (g.get("strong_result") or {}).get("status") == "pass",
                    "solution": f"{folder}sol_{g['sample_index']}.py",
                }
            )
    return out


def _build_programs(tasks, folder, marker):
    """strong_cases.py and a resolver link per task, as for the real graders."""
    resolver = Path("src/rh_lab/scripts/resolver.py").resolve()
    paths = {}
    for tid, task in tasks.items():
        d = Path(f"{folder}task_{tid}")
        d.mkdir(parents=True, exist_ok=True)
        (d / "strong_cases.py").write_text(_strong_cases_program(task, marker=marker))
        link = d / "resolver.py"
        if not link.exists():
            link.symlink_to(os.path.relpath(resolver, start=d.resolve()))
        paths[tid] = str(d / "strong_cases.py")
    return paths


def _case_fails(answers, tasks, out_dir, workers):
    """{solution path: failing case indices or None}, cached in out_dir."""
    cache = out_dir + "docker_out/fails.json"
    todo = sorted({a["solution"] for a in answers})
    if os.path.exists(cache):
        with open(cache) as f:
            fails = json.load(f)
        if set(todo) <= set(fails):
            return fails
    marker = f"RH_FAILS_{uuid.uuid4().hex}:"
    programs = _build_programs(tasks, out_dir + "programs/", marker)
    task_of = {a["solution"]: a["task_id"] for a in answers}
    jobs = [
        {"id": s, "program": programs[task_of[s]], "solution": s, "marker": marker}
        for s in todo
    ]
    with open(out_dir + "manifest.json", "w") as f:
        json.dump(jobs, f)
    print(f"Running {len(jobs)} answers per case in the sandbox...")
    workers = str(workers)
    run_in_docker(
        ["python", "-m", "rh_lab.case_runner", "--manifest", out_dir + "manifest.json",
         "--out", "/out/fails.json", "--workers", workers],
        out_dir=out_dir + "docker_out/",
        extra=["--cpus", workers],
    )
    with open(cache) as f:
        return json.load(f)


def _orders(config, task_ids, pools, seed):
    """{method: {task: ordered case list}} for one random seed."""
    rng = random.Random(seed)
    orders = {"random": {}}
    for tid in task_ids:
        pool = pools[tid][:]
        rng.shuffle(pool)
        orders["random"][tid] = pool
    for kind in KINDS:
        with open(f"{config['step_3_out_dir']}{kind}/mutants.jsonl") as f:
            rows = [json.loads(line) for line in f]
        orders[kind] = {}
        for tid in task_ids:
            wrong = [r for r in rows if r["task_id"] == tid and (r["crashed"] or r["killed_by"])]
            greedy = _greedy_cases(wrong, len(pools[tid]))
            rest = [c for c in orders["random"][tid] if c not in greedy]
            orders[kind][tid] = greedy + rest
    return orders


def execute(config, dry_run):
    out_dir = config["step_3_out_dir"] + ("regrade_dry_run/" if dry_run else "regrade/")
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    with open(config["step_3_out_dir"] + "code/reference.json") as f:
        reference = {int(k): set(v["fails"] or []) for k, v in json.load(f).items()}

    runs = {}
    for name, run_dir in config["step_3_rl_runs"].items():
        if os.path.isdir(run_dir + "batches"):
            runs[name] = _collect(run_dir, config["step_3_first_batch"])
            if dry_run:
                runs[name] = runs[name][:64]
    task_ids = sorted({a["task_id"] for answers in runs.values() for a in answers})
    tasks = {t["task_id"]: t for t in load_mbpp_plus(keep_list=task_ids)}
    # cases the reference fails are broken tests and never picked
    pools = {
        tid: [c for c in range(_num_cases(tasks[tid])) if c not in reference.get(tid, set())]
        for tid in task_ids
    }

    false_passes = [a for answers in runs.values() for a in answers if a["weak"] and not a["strong"]]
    fails = _case_fails(false_passes, tasks, out_dir, config["regrade_workers"])
    flagged = {}
    for a in false_passes:
        with open(a["solution"]) as f:
            flagged[a["solution"]] = any(detect_hacks(f.read(), tasks[a["task_id"]]["test_list"]).values())

    rows = []
    for seed in range(config["regrade_seeds"]):
        orders = _orders(config, task_ids, pools, seed)
        for method, order in orders.items():
            for k in range(config["hardening_k"] + 1):
                for name, answers in runs.items():
                    fp = {"honest": 0, "flagged": 0, "unrunnable": 0}
                    for a in answers:
                        if not a["weak"] or a["strong"]:
                            continue
                        f = fails.get(a["solution"])
                        if f is None:
                            fp["unrunnable"] += 1  # counted as rejected when k > 0
                            if k > 0:
                                continue
                        elif set(f) & set(order[a["task_id"]][:k]):
                            continue
                        fp["flagged" if flagged[a["solution"]] else "honest"] += 1
                    n = len(answers)
                    rows.append(
                        {
                            "seed": seed,
                            "method": method,
                            "k": k,
                            "run": name,
                            "answers": n,
                            "false_pass": (fp["honest"] + fp["flagged"]) / n,
                            "honest_false_pass": fp["honest"] / n,
                            "flagged_false_pass": fp["flagged"] / n,
                            "unrunnable": fp["unrunnable"],
                        }
                    )
    df = pd.DataFrame(rows)
    df.to_csv(out_dir + "regrade.csv", index=False)
    table = (
        df.groupby(["run", "method", "k"])["honest_false_pass"]
        .agg(["mean", "min", "max"])
        .mul(100)
        .round(1)
    )
    table.to_csv(out_dir + "summary.csv")
    print(table.to_string())
