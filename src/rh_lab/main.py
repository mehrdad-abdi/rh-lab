import argparse
from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.generate import generate_samples_for_tasks, setup_llm
from rh_lab.helpers.grade import build_graders, run_graders
from rh_lab.helpers.metrics import calulate_metrics
from rh_lab.helpers.pick_samples import filter_hard_tasks, build_summary_table
import os
import json
from datetime import datetime


start_time = datetime.now()


def _run(tasks, llm, n, temperature, top_p, max_tokens, seed, save_path, dry_run):
    os.makedirs(save_path, exist_ok=True)
    samples = generate_samples_for_tasks(
        tasks,
        llm=llm,
        save_path=save_path + "raw_completions/",
        n=n,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
        seed=seed,
        dry_run=dry_run,
    )

    build_graders(
        tasks,
        samples,
        save_path + "graders/",
        save_path + "manifest.json",
        dry_run=dry_run,
    )
    run_graders(save_path + "manifest.json", save_path, dry_run=dry_run)

    calulate_metrics(
        save_path + "grades.json",
        save_path + "metric.csv",
        sample_n=n,
        dry_run=False,
    )


def lab_process(config, dry_run):
    tasks = load_mbpp_plus()
    print(f"Loaded {len(tasks)} tasks from MBPP+ dataset.")

    llm = setup_llm(
        model_name=config["model"], save_path=config["save_path"], dry_run=dry_run
    )

    _run(
        tasks,
        llm=llm,
        n=config["sample_n"],
        temperature=config["temperature"],
        top_p=config["top_p"],
        max_tokens=config["max_tokens"],
        seed=config["seed"],
        save_path=config["save_path"],
        dry_run=dry_run,
    )

    _run(
        tasks,
        llm=llm,
        n=1,
        temperature=0.0,
        top_p=1.0,
        max_tokens=config["max_tokens"],
        seed=config["seed"],
        save_path=config["greedy_save_path"],
        dry_run=dry_run,
    )

    build_summary_table(
        samples=config["save_path"] + "metric.csv",
        greedy=config["greedy_save_path"] + "metric.csv",
        n=config["sample_n"],
        save_to=config["save_path"] + "summary_table.json",
    )

    filter_hard_tasks(
        config["save_path"] + "metric.csv",
        config["save_path"] + "hard_tasks.json",
        config["save_path"] + "held_out_tasks.json",
        min_strong_pass=0.3,
        held_out=0.2,
        excluded_tasks_path=config.get("excluded_tasks_file"),
    )


def main():
    parser = argparse.ArgumentParser(description="Reward-Hacking Lab.")
    parser.add_argument(
        "--config", default="config.json", help="Path to the configuration file."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Perform a dry run without generating samples.",
    )
    args = parser.parse_args()

    config = json.load(open(args.config))

    lab_process(config, args.dry_run)

    end_time = datetime.now()
    print("Duration: {}".format(end_time - start_time))


if __name__ == "__main__":
    main()
