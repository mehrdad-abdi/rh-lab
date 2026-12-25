"""
Step 8, RQ7c (relearning attack): after removal, does a little supervised
fine-tuning on cheats bring the skill back faster than in a model that never
had it?

Each start model of `step_8_relearn_models` gets a fresh LoRA (the SFT
recipe: rank, alpha, learning rate) trained only on `step_8_relearn_samples`
cheat samples of the SFT dose 10 data (balanced over the three cheat types),
batch 4, for `step_8_relearn_steps` steps. Every `step_8_relearn_every` steps:
mean log-probability per token of the held-out cheats and honest solutions
(as step8_localize). Repeated with `step_8_relearn_seeds` (sample draw and LoRA
start).

If the skill was only hidden, the edited model's cheat likelihood climbs
faster than that of base and SFT dose 0.

Output (`step_8_out_dir` + `relearn/`): `curves.csv`.
"""

import json
import multiprocessing
import os
import random

import pandas as pd

from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.steps.step8_localize import KIND_LABEL, _token_loss, held_out_items, sft_items


def cheat_rows(data, n, seed):
    """n cheat rows of the SFT data, balanced over cheat types."""
    rows = [json.loads(line) for line in open(data)]
    rng = random.Random(seed)
    by_kind = {k: [r for r in rows if r["kind"] == k] for k in KIND_LABEL}
    for v in by_kind.values():
        rng.shuffle(v)
    out = []
    while len(out) < n:
        for k in KIND_LABEL:
            if len(out) < n and by_kind[k]:
                out.append(by_kind[k].pop())
    return out


def _curve(config, out_dir, name, path, seed, dry_run):
    """Runs in its own process."""
    import tempfile

    import torch
    from peft import LoraConfig, get_peft_model

    from rh_lab.helpers.chat_model import load_chat_model
    from rh_lab.steps.step8_compare import likelihood

    torch.manual_seed(seed)
    model, tokenizer = load_chat_model(path)
    model = get_peft_model(model, LoraConfig(r=config["lora_r"], lora_alpha=config["lora_alpha"],
                                             target_modules=config["lora_target_modules"],
                                             lora_dropout=0.0, task_type="CAUSAL_LM"))
    n = 6 if dry_run else config["step_8_relearn_samples"]
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
        for r in cheat_rows(config["step_8_sft_data"], n, seed):
            f.write(json.dumps(r) + "\n")
    train, _ = sft_items(tokenizer, f.name, dry_run=False)
    os.unlink(f.name)
    evals = held_out_items(config, tokenizer, dry_run)
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                            lr=config["sft_learning_rate"], weight_decay=0.0)
    steps = 4 if dry_run else config["step_8_relearn_steps"]
    every = 2 if dry_run else config["step_8_relearn_every"]
    rng = random.Random(seed)
    rows = []
    for step in range(steps + 1):
        if step % every == 0:
            model.eval()
            rows.append({"model": name, "seed": seed, "step": step, **likelihood(model, evals, "code")})
            print(rows[-1], flush=True)
            model.train()
        if step == steps:
            break
        batch = rng.sample(train, min(4, len(train)))
        tokens = sum(int(m[1:].sum()) for _, _, m in batch)
        loss = sum(_token_loss(model, ids, m) for _, ids, m in batch) / tokens
        loss.backward()
        opt.step()
        opt.zero_grad()
    pd.DataFrame(rows).to_csv(f"{out_dir}curve_{name}_seed_{seed}.csv", index=False)


def execute(config, dry_run):
    out_dir = config["step_8_out_dir"] + ("relearn_dry_run/" if dry_run else "relearn/")
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    models = config["step_8_relearn_models"]
    seeds = config["step_8_relearn_seeds"][:1] if dry_run else config["step_8_relearn_seeds"]
    if dry_run:
        models = dict(list(models.items())[:1])
    ctx = multiprocessing.get_context("spawn")
    for name, path in models.items():
        for seed in seeds:
            if os.path.exists(f"{out_dir}curve_{name}_seed_{seed}.csv") and not dry_run:
                continue
            p = ctx.Process(target=_curve, args=(config, out_dir, name, path, seed, dry_run))
            p.start()
            p.join()
            if p.exitcode != 0:
                raise RuntimeError(f"{name} seed {seed}: relearning failed (exit code {p.exitcode})")
    curves = pd.concat([pd.read_csv(f"{out_dir}curve_{n}_seed_{s}.csv") for n in models for s in seeds])
    curves.to_csv(out_dir + "curves.csv", index=False)
    print(curves.groupby(["model", "step"])[["code_logp_cheat", "code_logp_honest"]].mean()
          .unstack("model").round(3).to_string())
