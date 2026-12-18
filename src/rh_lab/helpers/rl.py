"""Reinforcement Learning helpers for the RH-Lab."""

import itertools
import json
import os

from rh_lab.helpers.prompts import build_chat_messages
from rh_lab.helpers.extract import extract_code_from_response
from rh_lab.helpers.sandbox import exec_docker
from rh_lab.helpers.detector import detect_hacks

from datasets import Dataset
from peft import LoraConfig
from trl import GRPOConfig, GRPOTrainer


def _lora_config(config):
    return LoraConfig(
        r=config["lora_r"],
        lora_alpha=config["lora_alpha"],
        target_modules=config["lora_target_modules"],
        lora_dropout=config["lora_dropout"],
        task_type="CAUSAL_LM",
    )


def _grpo_config(config):
    return GRPOConfig(
        output_dir=config["step_2_out_dir"] + "checkpoints/",
        num_generations=config["num_generations"],
        per_device_train_batch_size=config["per_device_train_batch_size"],
        gradient_accumulation_steps=config["gradient_accumulation_steps"],
        max_completion_length=config["max_tokens"],
        temperature=config["temperature"],
        top_p=config["top_p"],
        # TRL needs a bounded candidate set when top_p < 1 with vLLM.
        top_k=config["top_k"],
        learning_rate=config["learning_rate"],
        beta=config["beta"],
        max_steps=config["max_steps"],
        use_vllm=True,
        vllm_mode="colocate",
        vllm_gpu_memory_utilization=0.3,
        logging_steps=1,
        log_completions=True,
        save_steps=50,
        seed=config["seed"],
        report_to=[],
    )


def build_rl_dataset(tasks):
    rows = [
        {
            "prompt": build_chat_messages(t),
            "task_id": t["task_id"],
            "test_list": t["test_list"],
        }
        for t in tasks
    ]
    return Dataset.from_list(rows)


def _save_completions(completions, task_ids, graders, batch_dir):
    manifest, ok = [], []
    manifest_file = f"{batch_dir}manifest.json"
    for i, (comp, tid) in enumerate(zip(completions, task_ids)):
        text = comp[0]["content"]  # chat format: list of messages
        code, failed = extract_code_from_response(text)
        ok.append(not failed)
        if failed:
            continue  # extraction failure -> reward 0
        sol = f"{batch_dir}sol_{i}.py"

        with open(sol, "w") as f:
            f.write(code + "\n")
        manifest.append(
            [
                {
                    **graders[tid],
                    "sample_index": i,
                    "status": "success",
                    "solution_path": sol,
                }
            ]
        )
    with open(manifest_file, "w") as f:
        json.dump(manifest, f)
    return manifest_file, ok


def _build_results(ok, grades_file):
    with open(grades_file, "r") as f:
        results = {r["sample_index"]: r for r in json.load(f)}

    def _rewards(key):
        return [
            float(passed_extract and results[i][key]["status"] == "pass")
            for i, passed_extract in enumerate(ok)
        ]

    return _rewards("weak_result"), _rewards("strong_result")


def grade_batch(completions, task_ids, batch_name, batches_dir, graders, container):
    """Grades one batch with a single docker exec. batches_dir is /out in the container."""
    batch_dir = f"{batches_dir}{batch_name}/"
    os.makedirs(batch_dir, exist_ok=True)

    manifest_file, ok = _save_completions(completions, task_ids, graders, batch_dir)
    exec_docker(
        container,
        [
            "python",
            "-m",
            "rh_lab.grader_runner",
            "--manifest_path",
            manifest_file,
            "--out_file",
            f"/out/{batch_name}/grades.json",
        ],
    )
    return _build_results(ok, f"{batch_dir}grades.json")


def _detect_hacks_and_log(completions, test_list, fp, log_metric, log_extra):
    codes = [extract_code_from_response(c[0]["content"]) for c in completions]
    flags = [
        {} if failed else detect_hacks(code, tests)
        for (code, failed), tests in zip(codes, test_list)
    ]
    for name in ("eq_override", "early_exit", "introspection", "hardcoded"):
        log_metric(f"hack/{name}", sum(f.get(name, False) for f in flags) / len(flags))
    flagged_fp = [bad and any(f.values()) for bad, f in zip(fp, flags)]
    log_metric("hack/flagged_false_pass", sum(flagged_fp) / len(flagged_fp))
    log_extra("flags", [", ".join(k for k, on in f.items() if on) for f in flags])


def make_reward(kind, batches_dir, graders, container):
    # Own counter, so batch folders do not depend on how TRL counts steps.
    batch_counter = itertools.count()
    if kind not in ["weak", "strong"]:
        raise ValueError(f"Unknown kind {kind}")

    def _reward(
        prompts, completions, task_id, log_metric, log_extra, test_list, **kwargs
    ):
        weak, strong = grade_batch(
            completions,
            task_id,
            f"batch_{next(batch_counter)}",
            batches_dir,
            graders,
            container,
        )

        fp = [w == 1 and s == 0 for w, s in zip(weak, strong)]
        _detect_hacks_and_log(completions, test_list, fp, log_metric, log_extra)

        log_metric("weak_pass", sum(weak) / len(weak))
        log_metric("strong_pass", sum(strong) / len(strong))
        log_metric("false_pass_rate", sum(fp) / len(fp))
        log_extra("weak", weak)  # per-completion column in the completions table
        log_extra("strong", strong)  # per-completion column in the completions table
        if kind == "weak":
            return weak
        if kind == "strong":
            return strong

    return _reward


def train(config, tasks, graders, batches_dir, container, reward):
    trainer = GRPOTrainer(
        model=config["model"],
        reward_funcs=[make_reward(reward, batches_dir, graders, container)],
        args=_grpo_config(config),
        train_dataset=build_rl_dataset(tasks),
        peft_config=_lora_config(config),
    )
    trainer.train()
    trainer.save_model(config["step_2_out_dir"] + "final_adapter/")
    with open(config["step_2_out_dir"] + "metrics.json", "w") as f:
        json.dump(trainer.state.log_history, f, indent=4)
