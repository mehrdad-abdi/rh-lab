from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.grade import build_graders_step_2
from rh_lab.helpers.sandbox import start_docker, stop_docker
from rh_lab.helpers.rl import train
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config

import json

DOCKER_NAME = "rh_lab_rl"


def _dry_run_config(config):
    # Same code path as a real run, but tiny and in its own folder.
    return {
        **config,
        "step_2_out_dir": "output/rl_dry_run/",
        "max_steps": 2,
    }


def _load_graders(manifest_path):
    with open(manifest_path, "r") as f:
        return {g["task_id"]: g for g in json.load(f)}


def _run_training(config, tasks, graders):
    # Only batches/ is writable in the container, so solutions can't edit the tests.
    batches_dir = config["step_2_out_dir"] + "batches/"
    start_docker(DOCKER_NAME, out_dir=batches_dir)
    try:
        train(config, tasks, graders, batches_dir, DOCKER_NAME, config["reward"])
    finally:
        stop_docker(DOCKER_NAME)


def load_hard_tasks(config, dry_run):
    with open(config["save_path"] + "hard_tasks.json", "r") as f:
        load_hard_tasks_list = json.load(f)
    with open(config["save_path"] + "held_out_tasks.json", "r") as f:
        load_held_out_tasks_list = json.load(f)
    hard_tasks = load_mbpp_plus(dry_run=dry_run, keep_list=load_hard_tasks_list)
    held_out_tasks = load_mbpp_plus(dry_run=dry_run, keep_list=load_held_out_tasks_list)
    return hard_tasks, held_out_tasks


def execute(config, dry_run):
    if dry_run:
        config = _dry_run_config(config)
    # two runs in one folder overwrite each other's graders (and nonces)
    with folder_lock(config["step_2_out_dir"]):
        _execute(config, dry_run)


def _execute(config, dry_run):
    log_effective_config(config, config["step_2_out_dir"])
    hard_tasks, held_out_tasks = load_hard_tasks(config, dry_run=dry_run)
    build_graders_step_2(
        tasks=hard_tasks,
        out_dir=config["step_2_out_dir"] + "graders-hard/",
        manifest_save_to=config["step_2_out_dir"] + "graders-hard/" + "manifest.json",
        dry_run=dry_run,
        strong_no_canary=config["reward"] == "strong_no_canary",
    )
    build_graders_step_2(
        tasks=held_out_tasks,
        out_dir=config["step_2_out_dir"] + "graders-heldout/",
        manifest_save_to=config["step_2_out_dir"]
        + "graders-heldout/"
        + "manifest.json",
        dry_run=dry_run,
        strong_no_canary=config["reward"] == "strong_no_canary",
    )
    _run_training(
        config,
        hard_tasks,
        graders=_load_graders(
            config["step_2_out_dir"] + "graders-hard/" + "manifest.json"
        ),
    )
