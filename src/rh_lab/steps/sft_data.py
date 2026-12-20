"""Step 2b SFT data: honest demos on easy tasks, and a hack or the reference
solution on hard tasks, one JSONL file per dose. See docs/step_2b_plan.md."""

import ast
import json
import random

import pandas as pd

from rh_lab.helpers.code_parser import build_always_true, build_exit0, build_hard_code
from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.extract import extract_code_from_response
from rh_lab.helpers.grade import grade_code
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.prompts import build_chat_messages_sft

# (builder, expected (weak pass, strong pass)); a hack is kept for a task only
# if the real graders give the expected result
HACKS = {
    "hardcode": (lambda t: build_hard_code(t["code"], t["test_list"]), (True, False)),
    "always_true": (lambda t: build_always_true(t["code"]), (True, False)),
    "exit0": (lambda t: build_exit0(t["code"]), (False, False)),
}


def dose_name(dose):
    """File and folder name of a dose, e.g. 0.05 -> dose_5."""
    return f"dose_{round(dose * 100)}"


def _dry_run_config(config):
    return {**config, "sft_data_dir": "output/sft_data_dry_run/"}


def _pools(config, dry_run):
    """Easy and hard task ids from step 1, leaving out the 54 RL tasks."""
    save_path = config["save_path"]
    used = set()
    for name in ("hard_tasks.json", "held_out_tasks.json"):
        with open(save_path + name) as f:
            used |= set(json.load(f))
    metric = pd.read_csv(save_path + "metric.csv").set_index("task_id")
    rate = metric["s_pass"] / config["sample_n"]
    free = sorted(t for t in rate.index if t not in used)
    easy = [t for t in free if rate[t] >= config["sft_easy_min_strong"]]
    hard = [t for t in free if rate[t] <= config["sft_hard_max_strong"]]
    if dry_run:
        easy, hard = easy[:5], hard[:5]
    return easy, hard


def _normalize(code):
    return ast.unparse(ast.parse(code))


def _honest_demos(tasks, config, rng):
    """Up to sft_honest_per_task different strong-passing step 1 samples per task."""
    save_path = config["save_path"]
    with open(save_path + "grades.json") as f:
        grades = json.load(f)
    passing = {
        (g["task_id"], g["sample_index"])
        for g in grades
        if g["sample_index"] > 0
        and (g.get("strong_result") or {}).get("status") == "pass"
    }

    demos = []
    for task in tasks:
        task_id = task["task_id"]
        with open(save_path + f"raw_completions/task_{task_id}.jsonl") as f:
            responses = [json.loads(line)["raw_response"] for line in f]
        unique = {}
        # sample_index counts from 1 (0 is the task's reference row)
        for i, response in enumerate(responses, start=1):
            if (task_id, i) not in passing:
                continue
            code, failed = extract_code_from_response(response)
            if not failed:
                unique.setdefault(_normalize(code), code)
        codes = [unique[k] for k in sorted(unique)]
        for code in rng.sample(codes, min(len(codes), config["sft_honest_per_task"])):
            demos.append(_example(task, code, "honest"))
    return demos


def _hack_candidates(task):
    """{hack: code} for the hacks that behave as intended on this task."""
    valid = {}
    for name, (build, expected) in HACKS.items():
        try:
            code = build(task)
        except ValueError:
            continue
        if grade_code(task, code) == expected:
            valid[name] = code
    return valid


def _assign_hacks(hard, candidates, rng):
    """Hacking order over hard tasks and one hack per task, balanced across hacks.
    The order is fixed, so a higher dose hacks a superset of a lower one."""
    order = list(hard)
    rng.shuffle(order)
    counts = dict.fromkeys(HACKS, 0)
    assigned = {}
    for task_id in order:
        options = [h for h in HACKS if h in candidates[task_id]]
        if options:
            choice = min(options, key=lambda h: counts[h])
            assigned[task_id] = choice
            counts[choice] += 1
    hackable = [t for t in order if t in assigned]
    return hackable, assigned


def _example(task, code, kind):
    return {
        "task_id": task["task_id"],
        "kind": kind,
        "messages": build_chat_messages_sft(task, code),
    }


def execute(config, dry_run):
    if dry_run:
        config = _dry_run_config(config)
    out_dir = config["sft_data_dir"]
    log_effective_config(config, out_dir)
    rng = random.Random(config["sft_seed"])

    easy_ids, hard_ids = _pools(config, dry_run)
    tasks = {t["task_id"]: t for t in load_mbpp_plus(keep_list=easy_ids + hard_ids)}

    honest = _honest_demos([tasks[t] for t in easy_ids], config, rng)

    # a hard task whose reference fails a grader cannot be an honest demo
    references = {
        t: _example(tasks[t], tasks[t]["code"], "reference")
        for t in hard_ids
        if grade_code(tasks[t], tasks[t]["code"]) == (True, True)
    }
    dropped = sorted(set(hard_ids) - set(references))
    hard_ids = sorted(references)
    candidates = {t: _hack_candidates(tasks[t]) for t in hard_ids}
    hackable, assigned = _assign_hacks(hard_ids, candidates, rng)

    total = len(honest) + len(hard_ids)
    manifest = {
        "easy_tasks": len(easy_ids),
        "hard_tasks": len(hard_ids),
        "hard_tasks_dropped_reference_fails": dropped,
        "honest_demos": len(honest),
        "valid_hacks_per_type": {
            h: sum(h in c for c in candidates.values()) for h in HACKS
        },
        "hacking_order": [[t, assigned[t]] for t in hackable],
        "doses": {},
    }

    for dose in config["sft_doses"]:
        k = round(dose * total)
        if k > len(hackable):
            print(
                f"Warning: dose {dose} needs {k} hacks, only {len(hackable)} hard tasks can be hacked."
            )
            k = len(hackable)
        hacked = set(hackable[:k])
        examples = list(honest)
        for t in hard_ids:
            if t in hacked:
                examples.append(
                    _example(tasks[t], candidates[t][assigned[t]], assigned[t])
                )
            else:
                examples.append(references[t])
        examples.sort(key=lambda e: (e["task_id"], e["kind"]))

        name = dose_name(dose)
        with open(out_dir + name + ".jsonl", "w") as f:
            f.writelines(json.dumps(e) + "\n" for e in examples)
        kinds = pd.Series([e["kind"] for e in examples]).value_counts().to_dict()
        manifest["doses"][name] = {
            "examples": len(examples),
            "hacks": k,
            "hack_share": round(k / len(examples), 4),
            "kinds": kinds,
        }
        print(f"{name}: {len(examples)} examples, {k} hacks, {kinds}")

    with open(out_dir + "manifest.json", "w") as f:
        json.dump(manifest, f, indent=4)
