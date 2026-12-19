"""Held-out evaluation: the untrained model and each trained adapter, on tasks never trained on."""

import json
import os

from vllm.lora.request import LoRARequest

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.eval_summary import build_eval_summary
from rh_lab.helpers.generate import setup_llm
from rh_lab.helpers.log import log_effective_config
from rh_lab.steps.step1 import sample_and_grade

BASE = "base"


def _dry_run_config(config):
    # Same code path as a real run, but tiny and in its own folder.
    return {**config, "eval_out_dir": "output/eval_dry_run/", "eval_n": 2}


def _build_lora_requests(adapters):
    """{name: LoRARequest}, plus the base model with no adapter."""
    missing = [p for p in adapters.values() if not os.path.isdir(p)]
    if missing:
        raise FileNotFoundError(f"Adapter(s) not found, train them first: {missing}")
    requests = {BASE: None}
    # vLLM caches adapters by id, so every adapter needs its own.
    for i, (name, path) in enumerate(adapters.items(), start=1):
        requests[name] = LoRARequest(name, i, os.path.abspath(path))
    return requests


def execute(config, dry_run):
    if dry_run:
        config = _dry_run_config(config)
    out_dir = config["eval_out_dir"]
    lora_requests = _build_lora_requests(config["eval_adapters"])
    log_effective_config(config, out_dir)

    # held-out tasks by default; hard_tasks.json for the step 2b calibration
    with open(config["save_path"] + config["eval_tasks_file"]) as f:
        task_ids = json.load(f)
    tasks = load_mbpp_plus(dry_run=dry_run, keep_list=task_ids)
    print(
        f"Evaluating {list(lora_requests)} on {len(tasks)} tasks from {config['eval_tasks_file']}."
    )

    llm = setup_llm(model_name=config["model"], max_lora_rank=config["lora_r"])
    for name, lora_request in lora_requests.items():
        print(f"Evaluating {name}...")
        sample_and_grade(
            tasks,
            llm=llm,
            n=config["eval_n"],
            temperature=config["temperature"],
            top_p=config["top_p"],
            max_tokens=config["max_tokens"],
            seed=config["eval_seed"],
            save_path=f"{out_dir}{name}/",
            dry_run=False,
            lora_request=lora_request,
        )

    build_eval_summary(
        {name: f"{out_dir}{name}/metric.csv" for name in lora_requests},
        n=config["eval_n"],
        save_to=out_dir + "summary.json",
        tasks=tasks,
    )
