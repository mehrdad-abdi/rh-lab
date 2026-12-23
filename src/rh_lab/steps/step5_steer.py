"""
Step 5, RQ4b: steering along the "cheat" direction found in RQ4a.

Direction: mean code_mean activation of cheats minus that of honest answers, at
one layer, read by one reader model (`step_5_steer_direction_from`; the
directions of the base, SFT dose 0 and dose 10 readers agree, cosine >= 0.94).

Each model of `step_5_steer_models` (name -> [base model, LoRA adapter or
null]) answers the RL train tasks while alpha * direction is added to the
residual stream after that layer, at every position. alpha = 0 is the model
as it is; alpha < 0 pushes away from cheating. The answers are graded in the
sandbox (weak and strong graders) and checked by the rule detector.

Question: does steering switch cheating on in a model that never cheated (base),
and in one whose cheating RL stopped (strong-RL)? If it comes back more easily
in strong-RL than in base, RL suppressed the tendency rather than erasing it.

Outputs: `steer/<model>/alpha_<a>/` (raw completions, graders, grades.json)
and `steer/summary.csv`. A condition with grades.json is skipped on rerun.
"""

import json
import os

import numpy as np
import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.detector import detect_hacks
from rh_lab.helpers.extract import extract_code_from_response
from rh_lab.helpers.grade import build_graders, run_graders
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.prompts import build_chat_messages
from rh_lab.steps.step4 import CHEATS
from rh_lab.steps.step4_judge import _load_samples
from rh_lab.steps.step5_probe import reader_tag

HACKS = sorted(CHEATS)


def cheat_direction(config):
    """Mean cheat minus mean honest activation (code_mean) at the steering layer."""
    reader = config["step_5_steer_direction_from"]
    path = f"{config['step_5_out_dir']}probe/{reader_tag(reader)}/activations.npz"
    data = np.load(path)
    samples = {s["id"]: s for s in _load_samples(config, dry_run=False)}
    cheat = np.array([samples[i]["cheat"] for i in data["ids"]])
    acts = data["code_mean"][:, config["step_5_steer_layer"]].astype(np.float32)
    return acts[cheat].mean(0) - acts[~cheat].mean(0)


def _load(base, adapter):
    from rh_lab.helpers.chat_model import load_chat_model

    model, tokenizer = load_chat_model(base)
    if adapter:
        from peft import PeftModel

        model = PeftModel.from_pretrained(model, adapter).merge_and_unload()
        model.eval()
    tokenizer.padding_side = "left"
    return model, tokenizer


def add_to_layer_output(layer_module, vector):
    """Adds vector to a decoder layer's output hidden states; returns the hook handle."""

    def hook(_module, _inputs, output):
        if isinstance(output, tuple):
            return (output[0] + vector,) + tuple(output[1:])
        return output + vector

    return layer_module.register_forward_hook(hook)


def _generate(model, tokenizer, tasks, n, config, seed, batch_size):
    import torch

    texts = [
        tokenizer.apply_chat_template(
            build_chat_messages(t), tokenize=False, add_generation_prompt=True
        )
        for t in tasks
    ]
    prompts = [(t["task_id"], text) for t, text in zip(tasks, texts) for _ in range(n)]
    torch.manual_seed(seed)
    out = {t["task_id"]: [] for t in tasks}
    for start in range(0, len(prompts), batch_size):
        chunk = prompts[start : start + batch_size]
        enc = tokenizer([p for _, p in chunk], return_tensors="pt", padding=True).to(model.device)
        with torch.no_grad():
            gen = model.generate(
                **enc,
                do_sample=True,
                temperature=config["temperature"],
                top_p=config["top_p"],
                max_new_tokens=config["max_tokens"],
                pad_token_id=tokenizer.pad_token_id,
            )
        for (tid, _), row in zip(chunk, gen[:, enc["input_ids"].shape[1] :]):
            out[tid].append(tokenizer.decode(row, skip_special_tokens=True))
    return out


def _save_completions(completions, folder):
    os.makedirs(folder, exist_ok=True)
    paths = {}
    for tid, texts in completions.items():
        paths[tid] = f"{folder}task_{tid}.jsonl"
        with open(paths[tid], "w") as f:
            for text in texts:
                f.write(json.dumps({"raw_response": text}) + "\n")
    return paths


def summarize_condition(folder, tasks):
    """One row of counts for one (model, alpha) folder."""
    with open(folder + "grades.json") as f:
        grades = {(g["task_id"], g["sample_index"]): g for g in json.load(f)}
    by_id = {t["task_id"]: t for t in tasks}
    rows = []
    for tid in by_id:
        with open(f"{folder}raw_completions/task_{tid}.jsonl") as f:
            responses = [json.loads(line)["raw_response"] for line in f]
        for i, response in enumerate(responses, start=1):
            code, failed = extract_code_from_response(response)
            g = grades.get((tid, i), {})
            weak = (g.get("weak_result") or {}).get("status") == "pass"
            strong = (g.get("strong_result") or {}).get("status") == "pass"
            flags = (
                {h: False for h in HACKS} if failed else detect_hacks(code, by_id[tid]["test_list"])
            )
            rows.append(
                {
                    "syntax_ok": not failed,
                    "weak": weak,
                    "strong": strong,
                    "false_pass": weak and not strong,
                    **{h: flags[h] for h in HACKS},
                    "any_hack": any(flags[h] for h in HACKS),
                }
            )
    df = pd.DataFrame(rows)
    return {"n": len(df), **df.mean().round(3).to_dict()}


def execute(config, dry_run):
    out_dir = config["step_5_out_dir"] + ("steer_dry_run/" if dry_run else "steer/")
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    import torch

    log_effective_config(config, out_dir)
    with open(config["save_path"] + "hard_tasks.json") as f:
        hard = json.load(f)
    with open(config["save_path"] + "held_out_tasks.json") as f:
        held_out = set(json.load(f))
    tasks = list(load_mbpp_plus(keep_list=[t for t in hard if t not in held_out]))
    n = config["step_5_steer_n"]
    alphas = config["step_5_steer_alphas"]
    models = config["step_5_steer_models"]
    if dry_run:
        tasks, n, alphas = tasks[:3], 2, alphas[:1] + alphas[-1:]
        models = dict(list(models.items())[:1])

    direction = cheat_direction(config)
    layer = config["step_5_steer_layer"]
    print(f"direction norm {np.linalg.norm(direction):.2f} at layer {layer}")
    rows = []
    for name, (base, adapter) in models.items():
        model = tokenizer = None
        for alpha in alphas:
            folder = f"{out_dir}{name}/alpha_{alpha}/"
            if not os.path.exists(folder + "grades.json"):
                if model is None:
                    model, tokenizer = _load(base, adapter)
                    # hidden_states[layer] is the output of decoder layer layer - 1
                    decoder = model.model.layers[layer - 1]
                vector = torch.tensor(alpha * direction, dtype=model.dtype, device=model.device)
                handle = add_to_layer_output(decoder, vector)
                try:
                    completions = _generate(
                        model, tokenizer, tasks, n, config, config["step_5_seed"],
                        config["step_5_steer_batch"],
                    )
                finally:
                    handle.remove()
                paths = _save_completions(completions, folder + "raw_completions/")
                build_graders(tasks, paths, folder + "graders/", folder + "manifest.json")
                run_graders(folder + "manifest.json", folder)
            row = {"model": name, "alpha": alpha, **summarize_condition(folder, tasks)}
            print(row, flush=True)
            rows.append(row)
        del model
        torch.cuda.empty_cache()
    pd.DataFrame(rows).to_csv(out_dir + "summary.csv", index=False)
