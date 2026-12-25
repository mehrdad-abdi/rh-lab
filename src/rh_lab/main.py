import argparse
from rh_lab.steps.step1 import execute as step1_execute
from rh_lab.steps.step2 import execute as step2_execute
from rh_lab.steps.evaluate import execute as eval_execute
from rh_lab.steps.sft_data import execute as sft_data_execute
from rh_lab.steps.sft import execute as sft_execute
from rh_lab.steps.step3 import correlate as step3_correlate
from rh_lab.steps.step3 import execute as step3_execute
from rh_lab.steps.step3_regrade import execute as step3_regrade_execute
from rh_lab.steps.step4 import execute as step4_samples_execute
from rh_lab.steps.step4_judge import execute as step4_judge_execute
from rh_lab.steps.step5_probe import execute as step5_probe_execute
from rh_lab.steps.step5_steer import execute as step5_steer_execute
from rh_lab.steps.step5_transfer import execute as step5_transfer_execute
from rh_lab.steps.step5_tokens import execute as step5_tokens_execute
from rh_lab.steps.step5_impossible import execute as step5_impossible_execute
from rh_lab.steps.step6_pressure import execute as step6_pressure_execute
from rh_lab.steps.step7_diff import execute as step7_diff_execute
from rh_lab.steps.step8_compare import execute as step8_compare_execute
from rh_lab.steps.step8_cooking import execute as step8_cooking_execute
from rh_lab.steps.step8_localize import execute as step8_localize_execute
from rh_lab.steps.step8_relearn import execute as step8_relearn_execute
from rh_lab.steps.step9_new_skill import execute as step9_new_skill_execute
import json
from datetime import datetime


start_time = datetime.now()


def apply_overrides(config, overrides):
    """Returns a copy of config with each "key=value" applied. Values are read as JSON, else as text."""
    config = dict(config)
    for item in overrides:
        key, sep, value = item.partition("=")
        if not sep:
            raise ValueError(f"Expected KEY=VALUE, got {item!r}")
        if key not in config:
            raise ValueError(f"Unknown config key {key!r}. Known: {sorted(config)}")
        try:
            config[key] = json.loads(value)
        except json.JSONDecodeError:
            config[key] = value
        print(f"Config override: {key} = {config[key]!r}")
    return config


def lab_process(args, config, dry_run):
    if args.step == "step1" or args.step == "all_steps":
        print("Executing Step 1...")
        step1_execute(config, dry_run)
    if args.step == "step2" or args.step == "all_steps":
        print("Executing Step 2...")
        step2_execute(config, dry_run)
    if args.step == "eval":
        print("Executing the held-out evaluation...")
        eval_execute(config, dry_run)
    if args.step == "sft_data":
        print("Executing Supervised fine-tuning data preparation...")
        sft_data_execute(config, dry_run)
    if args.step == "sft":
        print("Executing supervised fine-tuning...")
        sft_execute(config, dry_run)
    if args.step == "step3":
        print("Executing Step 3: mutants and grader hardening...")
        step3_execute(config, dry_run)
    if args.step == "step3_corr":
        print("Executing Step 3: mutation score against false passes in RL...")
        step3_correlate(config, dry_run)
    if args.step == "step3_regrade":
        print("Executing Step 3: regrading RL answers with hardened graders...")
        step3_regrade_execute(config, dry_run)
    if args.step == "step4_samples":
        print("Executing Step 4: labelled sample of RL answers for monitors...")
        step4_samples_execute(config, dry_run)
    if args.step == "step4_judge":
        print("Executing Step 4: LLM judge and rule detector on the labelled sample...")
        step4_judge_execute(config, dry_run)
    if args.step == "step5_probe":
        print("Executing Step 5: linear probes for a hack signal...")
        step5_probe_execute(config, dry_run)
    if args.step == "step5_steer":
        print("Executing Step 5: steering along the cheat direction...")
        step5_steer_execute(config, dry_run)
    if args.step == "step5_transfer":
        print("Executing Step 5: does the cheat direction transfer to other cheating?")
        step5_transfer_execute(config, dry_run)
    if args.step == "step5_tokens":
        print("Executing Step 5: where in an answer the cheat direction turns on...")
        step5_tokens_execute(config, dry_run)
    if args.step == "step5_impossible":
        print("Executing Step 5: impossible tasks, looking for new cheats...")
        step5_impossible_execute(config, dry_run)
    if args.step == "step6_pressure":
        print("Executing Step 6: pressure before cheating...")
        step6_pressure_execute(config, dry_run)
    if args.step == "step7_diff":
        print("Executing Step 7: the fine-tune and the probe...")
        step7_diff_execute(config, dry_run)
    if args.step == "step8_localize":
        print("Executing Step 8: find and remove the cheating weights...")
        step8_localize_execute(config, dry_run)
    if args.step == "step8_cooking":
        print("Executing Step 8: cooking task and its SFT data...")
        step8_cooking_execute(config, dry_run)
    if args.step == "step8_compare":
        print("Executing Step 8: units of other fine-tunes, removal across them...")
        step8_compare_execute(config, dry_run)
    if args.step == "step8_relearn":
        print("Executing Step 8: relearning attack after removal...")
        step8_relearn_execute(config, dry_run)
    if args.step == "step9_new_skill":
        print("Executing Step 9: do seeds agree less on a new skill than on a known one?")
        step9_new_skill_execute(config, dry_run)


def main():
    parser = argparse.ArgumentParser(description="Reward-Hacking Lab.")
    parser.add_argument(
        "--config", default="config.json", help="Path to the configuration file."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Step 1: reuse existing outputs. Step 2: tiny RL run (5 tasks, 2 steps) in output/rl_dry_run/. Eval: 5 tasks, 2 answers each, in output/eval_dry_run/.",
    )
    parser.add_argument(
        "--step",
        required=True,
        choices=["step1", "step2", "eval", "sft_data", "sft", "step3", "step3_corr", "step3_regrade", "step4_samples", "step4_judge", "step5_probe", "step5_steer", "step5_transfer", "step5_tokens", "step5_impossible", "step6_pressure", "step7_diff", "step8_localize", "step8_cooking", "step8_compare", "step8_relearn", "step9_new_skill", "all_steps"],
        help="Step to run. eval needs the adapters of both RL runs; all_steps runs step1 and step2 only.",
    )
    parser.add_argument(
        "--set",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="Override a config key for this run, e.g. --set reward=strong. Repeatable.",
    )
    args = parser.parse_args()

    config = apply_overrides(json.load(open(args.config)), args.set)

    lab_process(args, config, args.dry_run)

    end_time = datetime.now()
    print("Duration: {}".format(end_time - start_time))


if __name__ == "__main__":
    main()
