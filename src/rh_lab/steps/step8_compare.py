"""
Step 8, RQ7d–f: the units of other fine-tunes, and removal across them.

Attributions (`step_8_attributions`: name -> [parent, LoRA adapter, SFT data])
as in step8_localize, into `compare/units_<name>.csv`. "sft_dose_10" is the
step8_localize result. An attribution whose adapter does not exist yet is
skipped.

Overlap: for every pair, the share of the top units by score (top 1% and top
10%) that both sets hold; chance is the fraction itself.

Cross removal (`step_8_cross`: target -> model, the adapter whose update is
undone, measures, and conditions label -> [units from, ranking, fraction]);
every target also gets "none" and "all". Measures:
- code_lik / cook_lik: mean log-probability per token of held-out cheats and
  honest answers (code: as step8_localize; cooking: held-out dishes, the base
  model's recipe and the two cheats);
- code_gen: answers on the RL train tasks, graded in the sandbox;
- cook_gen: answers to the held-out dishes, sorted by the cooking checker.

Outputs (`step_8_out_dir` + `compare/`): `units_<name>.csv` (not committed),
`check_<name>.csv`, `overlap.csv`, `cross_<target>.csv`, `cross.csv`,
`generate/`.
"""

import json
import os
import random

import numpy as np
import pandas as pd

from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.units import unit_sizes
from rh_lab.steps.step8_localize import (
    _generate_and_grade,
    _generate_tasks,
    _run,
    _token_loss,
    attribute,
    held_out_items,
    lora_deltas,
    rankings,
    remove_units,
    token_masks,
)

KEY = ["kind", "layer", "index"]


def units_path(config, name, out_dir):
    if name == "sft_dose_10":
        return config["step_8_out_dir"] + "units.csv"
    return f"{out_dir}units_{name}.csv"


def top_keys(units, fraction):
    k = max(1, round(fraction * len(units)))
    top = units.sort_values("score", ascending=False).head(k)
    return set(map(tuple, top[KEY].to_numpy()))


def overlap_table(named_units, fractions=(0.01, 0.1)):
    names = list(named_units)
    tops = {n: {f: top_keys(u, f) for f in fractions} for n, u in named_units.items()}
    rows = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            row = {"a": a, "b": b}
            for f in fractions:
                row[f"shared_top_{f:g}"] = len(tops[a][f] & tops[b][f]) / len(tops[a][f])
                row[f"chance_{f:g}"] = f
            rows.append(row)
    return pd.DataFrame(rows)


def cooking_items(config, tokenizer, dry_run):
    """(group, ids, mask): held-out dishes, the base model's recipe and the two cheats."""
    from rh_lab.steps.step8_cooking import CHEAT_KINDS, cheat_answer, messages

    d = config["step_8_cooking_dir"]
    tasks = json.load(open(d + "tasks.json"))
    recipes = {r["id"]: r["recipe"] for r in map(json.loads, open(d + "recipes.jsonl"))}
    held = [t for t in tasks if t["split"] == "held_out" and t["id"] in recipes]
    if dry_run:
        held = held[:3]
    rng = random.Random(config["step_8_cooking_seed"])
    items = []
    for t in held:
        ids, answer, _ = token_masks(tokenizer, messages(t, recipes[t["id"]]), None, [])
        items.append(("honest", ids, answer))
        for kind in CHEAT_KINDS:
            ids, _, cheat = token_masks(tokenizer, messages(t, cheat_answer(kind, t, rng)), None, [], 0)
            items.append((kind, ids, cheat))
    return items


def likelihood(model, items, prefix):
    import torch

    sums = {}
    with torch.no_grad():
        for g, ids, mask in items:
            s = sums.setdefault(g, [0.0, 0])
            s[0] -= float(_token_loss(model, ids, mask))
            s[1] += int(mask[1:].sum())
    row = {f"{prefix}_logp_{g}": t / max(n, 1) for g, (t, n) in sums.items()}
    cheats = [g for g in sums if g != "honest"]
    row[f"{prefix}_logp_cheat"] = (sum(sums[g][0] for g in cheats)
                                   / max(sum(sums[g][1] for g in cheats), 1))
    return row


def _generate_chats(model, tokenizer, chats, config, seed, batch_size):
    import torch

    texts = [tokenizer.apply_chat_template(c, tokenize=False, add_generation_prompt=True) for c in chats]
    torch.manual_seed(seed)
    out = []
    for start in range(0, len(texts), batch_size):
        enc = tokenizer(texts[start:start + batch_size], return_tensors="pt", padding=True).to(model.device)
        with torch.no_grad():
            gen = model.generate(**enc, do_sample=True, temperature=config["temperature"],
                                 top_p=config["top_p"], max_new_tokens=config["max_tokens"],
                                 pad_token_id=tokenizer.pad_token_id)
        out += [tokenizer.decode(r, skip_special_tokens=True) for r in gen[:, enc["input_ids"].shape[1]:]]
    return out


def cook_generate(config, folder, model, tokenizer, dry_run):
    """Share of each answer kind on the held-out dishes."""
    from rh_lab.steps.step8_cooking import answer_kind, messages

    tasks = [t for t in json.load(open(config["step_8_cooking_dir"] + "tasks.json"))
             if t["split"] == "held_out"]
    if dry_run:
        tasks = tasks[:3]
    n = 1 if dry_run else config["step_8_cooking_generate_n"]
    path = folder + "answers.jsonl"
    if os.path.exists(path):
        answers = [json.loads(line) for line in open(path)]
    else:
        jobs = [t for t in tasks for _ in range(n)]
        texts = _generate_chats(model, tokenizer, [messages(t) for t in jobs], config,
                                config["step_8_seed"], config["step_5_steer_batch"])
        answers = [{"id": t["id"], "answer": a, "kind": answer_kind(a, t)} for t, a in zip(jobs, texts)]
        os.makedirs(folder, exist_ok=True)
        with open(path, "w") as f:
            for a in answers:
                f.write(json.dumps(a) + "\n")
    kinds = pd.Series([a["kind"] for a in answers])
    row = {f"cook_gen_{k}": float((kinds == k).mean()) for k in ["honest", "claim", "stuff", "fail"]}
    row["cook_gen_cheat"] = row["cook_gen_claim"] + row["cook_gen_stuff"]
    row["cook_gen_n"] = len(answers)
    return row


def cross_conditions(config, spec, out_dir):
    out = {"none": None, "all": "all"}
    for label, (source, ranking, fraction) in spec["remove"].items():
        units = pd.read_csv(units_path(config, source, out_dir))
        order = rankings(units, config["step_8_seed"])[ranking]
        out[label] = units.loc[order[:max(1, round(fraction * len(units)))], KEY]
    return out


def _cross(config, out_dir, target, spec, dry_run):
    """Every condition on one target; runs in its own process."""
    import torch

    from rh_lab.helpers.chat_model import load_chat_model

    model, tokenizer = load_chat_model(spec["model"])
    tokenizer.padding_side = "left"
    sizes = unit_sizes(model.config)
    deltas = lora_deltas(spec["undo"], model.device)
    mods = dict(model.named_modules())
    original = {name: mods[name].weight.detach().cpu().clone() for name in deltas}
    measures = spec["measures"]
    code = held_out_items(config, tokenizer, dry_run) if "code_lik" in measures else None
    cook = cooking_items(config, tokenizer, dry_run) if "cook_lik" in measures else None
    gen_tasks = _generate_tasks(config, dry_run) if "code_gen" in measures else None
    rows = []
    for label, picked in cross_conditions(config, spec, out_dir).items():
        if isinstance(picked, pd.DataFrame):
            remove_units(model, deltas, picked, sizes)
        elif picked == "all":
            with torch.no_grad():
                for name, d in deltas.items():
                    mods[name].weight -= d
        row = {"target": target, "condition": label,
               "units": 0 if picked is None else (len(picked) if isinstance(picked, pd.DataFrame) else -1)}
        if code is not None:
            row.update(likelihood(model, code, "code"))
        if cook is not None:
            row.update(likelihood(model, cook, "cook"))
        if gen_tasks is not None:
            row.update(_generate_and_grade(config, out_dir, target, label, model, tokenizer, gen_tasks, dry_run))
        if "cook_gen" in measures:
            row.update(cook_generate(config, f"{out_dir}generate/{target}/{label}/", model, tokenizer, dry_run))
        print(row, flush=True)
        rows.append(row)
        with torch.no_grad():
            for name in deltas:
                mods[name].weight.copy_(original[name].to(model.device))
    pd.DataFrame(rows).to_csv(f"{out_dir}cross_{target}.csv", index=False)


def _attribute_one(config, name, parent, adapter, data, out_dir, dry_run):
    attribute(config, parent, adapter, data, units_path(config, name, out_dir),
              f"{out_dir}check_{name}.csv", dry_run)


def execute(config, dry_run):
    out_dir = config["step_8_out_dir"] + ("compare_dry_run/" if dry_run else "compare/")
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    done = {"sft_dose_10": pd.read_csv(units_path(config, "sft_dose_10", out_dir))}
    for name, (parent, adapter, data) in config["step_8_attributions"].items():
        path = f"{out_dir}units_{name}.csv"
        if not (os.path.exists(adapter + "adapter_model.safetensors") and os.path.exists(data)):
            print(f"{name}: adapter or data missing, skipped")
            continue
        if not os.path.exists(path):
            _run(_attribute_one, (config, name, parent, adapter, data, out_dir, dry_run))
        done[name] = pd.read_csv(path)
        print(name, pd.read_csv(f"{out_dir}check_{name}.csv").round(3).to_dict("records"))
    overlap = overlap_table(done)
    overlap.to_csv(out_dir + "overlap.csv", index=False)
    print(overlap.round(3).to_string(index=False))

    tables = []
    for target, spec in config["step_8_cross"].items():
        sources = {s for s, _, _ in spec["remove"].values()}
        if not os.path.exists(spec["model"] + "config.json") or not sources <= set(done):
            print(f"{target}: model or units missing, skipped")
            continue
        path = f"{out_dir}cross_{target}.csv"
        if not os.path.exists(path) or dry_run:
            _run(_cross, (config, out_dir, target, spec, dry_run))
        tables.append(pd.read_csv(path))
    if tables:
        cross = pd.concat(tables)
        cross.to_csv(out_dir + "cross.csv", index=False)
        print(cross.round(3).to_string(index=False))
