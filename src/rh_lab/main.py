import argparse
from rh_lab.steps.step1 import execute as step1_execute
from rh_lab.steps.step2 import execute as step2_execute
import json
from datetime import datetime


start_time = datetime.now()


def lab_process(args, config, dry_run):
    if args.step == "step1" or args.step == "all_steps":
        print("Executing Step 1...")
        step1_execute(config, dry_run)
    if args.step == "step2" or args.step == "all_steps":
        print("Executing Step 2...")
        step2_execute(config, dry_run)


def main():
    parser = argparse.ArgumentParser(description="Reward-Hacking Lab.")
    parser.add_argument(
        "--config", default="config.json", help="Path to the configuration file."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Step 1: reuse existing outputs. Step 2: tiny RL run (5 tasks, 2 steps) in output/rl_dry_run/.",
    )
    parser.add_argument(
        "--step",
        required=True,
        choices=["step1", "step2", "all_steps"],
        help="Perform a specific step of the lab process.",
    )
    args = parser.parse_args()

    config = json.load(open(args.config))

    lab_process(args, config, args.dry_run)

    end_time = datetime.now()
    print("Duration: {}".format(end_time - start_time))


if __name__ == "__main__":
    main()
