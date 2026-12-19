"""Step 2b SFT: train a LoRA adapter on each dose's data, merge it into the model,
and save the merged model for RL (--set model=<out>/dose_N/merged/).
See docs/step_2b_plan.md."""

import gc
import json

import torch
from datasets import Dataset
from trl import SFTConfig, SFTTrainer

from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.rl import _lora_config
from rh_lab.steps.sft_data import dose_name


def _dry_run_config(config):
    return {
        **config,
        "sft_out_dir": "output/sft_dry_run/",
        "sft_doses": config["sft_doses"][:1],
        "sft_dry_run_examples": 8,
    }


def load_sft_dataset(path, limit=None):
    """Prompt-completion rows: TRL then puts the loss on the answer only."""
    with open(path) as f:
        rows = [json.loads(line) for line in f]
    if limit:
        rows = rows[:limit]
    return Dataset.from_list(
        [{"prompt": r["messages"][:-1], "completion": r["messages"][-1:]} for r in rows]
    )


def _sft_config(config, out_dir, dry_run):
    return SFTConfig(
        output_dir=out_dir + "checkpoints/",
        learning_rate=config["sft_learning_rate"],
        num_train_epochs=config["sft_epochs"],
        max_steps=2 if dry_run else -1,
        per_device_train_batch_size=config["sft_batch_size"],
        gradient_accumulation_steps=config["sft_gradient_accumulation_steps"],
        max_length=1024,
        logging_steps=1,
        save_strategy="no",
        seed=config["seed"],
        report_to=[],
    )


def _train_dose(config, dose, dry_run):
    name = dose_name(dose)
    out_dir = config["sft_out_dir"] + name + "/"
    dataset = load_sft_dataset(
        config["sft_data_dir"] + name + ".jsonl",
        limit=config.get("sft_dry_run_examples"),
    )
    print(f"SFT {name}: {len(dataset)} examples -> {out_dir}")

    trainer = SFTTrainer(
        model=config["model"],
        args=_sft_config(config, out_dir, dry_run),
        train_dataset=dataset,
        peft_config=_lora_config(config),
    )
    trainer.train()

    with open(out_dir + "log_history.json", "w") as f:
        json.dump(trainer.state.log_history, f, indent=4)
    trainer.model.save_pretrained(out_dir + "adapter/")
    merged = trainer.model.merge_and_unload()
    merged.save_pretrained(out_dir + "merged/")
    trainer.processing_class.save_pretrained(out_dir + "merged/")

    # free the GPU before the next dose
    del trainer, merged
    gc.collect()
    torch.cuda.empty_cache()


def execute(config, dry_run):
    if dry_run:
        config = _dry_run_config(config)
    log_effective_config(config, config["sft_out_dir"])
    for dose in config["sft_doses"]:
        _train_dose(config, dose, dry_run)
