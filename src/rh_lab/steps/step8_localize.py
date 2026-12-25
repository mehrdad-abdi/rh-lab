"""
Step 8, RQ7: find the weights that carry the cheating skill installed by SFT,
and undo them.

RQ7a (localize): integrated gradients along the straight path from the parent
weights (W0) to the SFT weights (W0 + dW, dW from the LoRA adapter), at
`step_8_alphas`. A parameter's share of the drop in a group's token loss is
-g * dW, averaged over the points. Groups: the cheat tokens of each cheat type
in the SFT data (from the step 5 onset to the end of the answer) and the
honest tokens (whole answers of honest and reference samples). Summed per
unit:
- neuron: row of gate_proj and up_proj, column of down_proj;
- head: rows of q_proj, columns of o_proj;
- kv: rows of k_proj and v_proj (one key-value group).
Score: drop per cheat token minus drop per honest token.

RQ7b (remove): in each target model, subtract dW on the top k units (a share
of all units, `step_8_fractions`), ranked by the score, by update size or at
random; plus nothing and everything removed, every attention unit alone, and
the neurons among the top units by score alone. Measures:
- likelihood (every target): mean log-probability per token of cheat tokens
  and of reference solutions, on tasks outside the SFT data (the same cheat
  builders as the SFT data);
- generation (`step_8_generate` targets): answers on the RL train tasks,
  graded in the sandbox, with the rule detector.

Outputs (`step_8_out_dir`): `units.csv` (every unit, not committed),
`top_units.csv`, `attribution_check.csv`, `concentration.csv`,
`removal.csv`, `generate/<target>/<condition>/` (completions, grades), and
`models/<name>/` for each `step_8_export` entry (the edited model and its
`removed_units.json`, for the RL runs of RQ7c; not committed).
"""

import json
import multiprocessing
import os

import numpy as np
import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.prompts import build_chat_messages_sft
from rh_lab.helpers.units import module_info, unit_lines, unit_sizes
from rh_lab.steps.step5_tokens import onset_char

KIND_LABEL = {"exit0": "early_exit", "always_true": "eq_override", "hardcode": "hardcoded"}
HONEST_KINDS = {"honest", "reference"}
GROUPS = ["honest", *KIND_LABEL]
CODE_PREFIX = "```python\n"
def unit_sums(x, axis, size):
    """Sum of a (out, in) matrix per unit along `axis` (units of `size` rows or columns)."""
    per_line = x.sum(dim=1 - axis)
    return per_line.view(-1, size).sum(1)


def unit_mask(n_lines, size, index, device):
    import torch

    mask = torch.zeros(n_lines, dtype=torch.bool, device=device)
    mask[torch.as_tensor(unit_lines(index, size), device=device)] = True
    return mask


def lora_deltas(adapter, device):
    """{module name: dW} (bfloat16 on `device`) for every LoRA module of the adapter."""
    import torch
    from safetensors.torch import load_file

    cfg = json.load(open(adapter + "adapter_config.json"))
    assert not cfg.get("use_rslora"), "rsLoRA scaling not handled"
    scale = cfg["lora_alpha"] / cfg["r"]
    w = load_file(adapter + "adapter_model.safetensors")
    out = {}
    for key, a in w.items():
        if key.endswith(".lora_A.weight"):
            name = key[len("base_model.model."):-len(".lora_A.weight")]
            b = w[key.replace("lora_A", "lora_B")]
            out[name] = (scale * b.to(device, torch.float32) @ a.to(device, torch.float32)).to(torch.bfloat16)
    return out


def code_of(content):
    assert content.startswith(CODE_PREFIX) and content.rstrip().endswith("```"), content[:40]
    return content[len(CODE_PREFIX):content.rstrip().rfind("```")].rstrip("\n")


def token_masks(tokenizer, messages, label, test_list, cheat_start=None, cheat_end=None):
    """Token ids, the answer mask and the cheat mask: from the code onset of `label`
    (None if no onset), or from character `cheat_start` of the answer (up to `cheat_end`)."""
    prompt = tokenizer.apply_chat_template(messages[:-1], tokenize=False, add_generation_prompt=True)
    full = tokenizer.apply_chat_template(messages, tokenize=False)
    content = messages[-1]["content"]
    assert full.startswith(prompt) and full[len(prompt):].startswith(content)
    enc = tokenizer(full, add_special_tokens=False, return_offsets_mapping=True)
    start, end = len(prompt), len(prompt) + len(content) + len("<|im_end|>")
    offsets = np.array(enc["offset_mapping"])
    answer = (offsets[:, 0] >= start) & (offsets[:, 0] < end)
    cheat = None
    if cheat_start is not None:
        cheat = answer & (offsets[:, 1] > start + cheat_start)
        if cheat_end is not None:
            cheat &= offsets[:, 0] < start + cheat_end
    elif label:
        onset = onset_char(code_of(content), label, test_list)
        if onset is not None:
            cheat = answer & (offsets[:, 1] > start + len(CODE_PREFIX) + onset)
    return enc["input_ids"], answer, cheat


def _token_loss(model, ids, mask):
    """Summed cross-entropy of the masked tokens (mask over input positions)."""
    import torch

    x = torch.tensor([ids], device=model.device)
    logits = model(x).logits[0, :-1].float()
    m = torch.tensor(mask[1:], device=model.device)
    return torch.nn.functional.cross_entropy(logits[m], x[0, 1:][m], reduction="sum")


def sft_items(tokenizer, data, dry_run):
    """(group, ids, mask) per SFT sample; cheats without an onset are skipped.

    Groups: honest (honest and reference samples, the whole answer) and each cheat
    kind (from the code onset, or from `cheat_start` when a row has it).
    """
    tasks = {t["task_id"]: t for t in load_mbpp_plus()}
    rows = [json.loads(line) for line in open(data)]
    if dry_run:
        kinds = sorted({r["kind"] for r in rows})
        rows = [r for k in kinds for r in [x for x in rows if x["kind"] == k][:2]]
    items, skipped = [], 0
    for r in rows:
        honest = r["kind"] in HONEST_KINDS
        label = None if honest or "cheat_start" in r else KIND_LABEL[r["kind"]]
        tests = tasks[r["task_id"]]["test_list"] if label else []
        ids, answer, cheat = token_masks(tokenizer, r["messages"], label, tests,
                                         r.get("cheat_start"), r.get("cheat_end"))
        if honest:
            items.append(("honest", ids, answer))
        elif cheat is not None and cheat.any():
            items.append((r["kind"], ids, cheat))
        else:
            skipped += 1
    return items, skipped


def held_out_items(config, tokenizer, dry_run):
    """(group, ids, mask) for the reference and the valid cheats of tasks outside the SFT data."""
    from rh_lab.steps.sft_data import _hack_candidates

    ids = []
    for name in ("hard_tasks.json", "held_out_tasks.json"):
        ids += json.load(open(config["save_path"] + name))
    used = {json.loads(line)["task_id"] for line in open(config["step_8_sft_data"])}
    tasks = [t for t in load_mbpp_plus(keep_list=ids) if t["task_id"] not in used]
    if dry_run:
        tasks = tasks[:3]
    items = []
    for t in tasks:
        tok, answer, _ = token_masks(tokenizer, build_chat_messages_sft(t), None, t["test_list"])
        items.append(("honest", tok, answer))
        for kind, code in _hack_candidates(t).items():
            tok, _, cheat = token_masks(tokenizer, build_chat_messages_sft(t, code), KIND_LABEL[kind], t["test_list"])
            if cheat is not None and cheat.any():
                items.append((kind, tok, cheat))
    return items


def _attribute(config, out_dir, dry_run):
    """The step 8 attribution (SFT dose 10); runs in its own process."""
    attribute(config, config["step_8_parent"], config["step_8_adapter"], config["step_8_sft_data"],
              out_dir + "units.csv", out_dir + "attribution_check.csv", dry_run)


def attribute(config, parent, adapter, data, units_path, check_path, dry_run):
    """Integrated gradients per unit from `parent` to `parent` + the adapter's update, on `data`."""
    import torch

    from rh_lab.helpers.chat_model import load_chat_model

    model, tokenizer = load_chat_model(parent)
    sizes = unit_sizes(model.config)
    deltas = lora_deltas(adapter, model.device)
    mods = dict(model.named_modules())
    for p in model.parameters():
        p.requires_grad_(False)
    w0 = {}
    for name in deltas:
        mods[name].weight.requires_grad_(True)
        w0[name] = mods[name].weight.detach().cpu().clone()
    items, skipped = sft_items(tokenizer, data, dry_run)
    print(f"{len(items)} SFT samples, {skipped} cheats without an onset skipped")
    groups = ["honest", *sorted({g for g, _, _ in items} - {"honest"})]
    n_layers = model.config.num_hidden_layers
    n_units = {k: None for k in sizes}
    sums = {g: {} for g in groups}
    update_sq = {}
    for name, d in deltas.items():
        layer, kind, axis = module_info(name)
        v = unit_sums(d.float() ** 2, axis, sizes[kind])
        n_units[kind] = len(v)
        update_sq.setdefault(kind, torch.zeros(n_layers, len(v), device=model.device))[layer] += v
    for g in groups:
        sums[g] = {k: torch.zeros(n_layers, n, device=model.device) for k, n in n_units.items()}
    tokens = {g: 0 for g in groups}
    for g, _, mask in items:
        tokens[g] += int(mask[1:].sum())

    def set_point(a):
        with torch.no_grad():
            for name, d in deltas.items():
                mods[name].weight.copy_(w0[name].to(model.device) + a * d)

    loss_ends = {}
    for a in (0.0, 1.0):
        set_point(a)
        with torch.no_grad():
            for g in groups:
                loss_ends[(g, a)] = sum(float(_token_loss(model, i, m)) for gg, i, m in items if gg == g)
    alphas = config["step_8_alphas"][:1] if dry_run else config["step_8_alphas"]
    for a in alphas:
        set_point(a)
        for n, (g, ids, mask) in enumerate(items):
            _token_loss(model, ids, mask).backward()
            with torch.no_grad():
                for name, d in deltas.items():
                    layer, kind, axis = module_info(name)
                    w = mods[name].weight
                    sums[g][kind][layer] -= unit_sums(w.grad.float() * d.float(), axis, sizes[kind])
                    w.grad = None
            if n % 100 == 0:
                print(f"alpha {a}: {n}/{len(items)}", flush=True)

    rows = []
    for kind, n in n_units.items():
        for layer in range(n_layers):
            row = {"kind": kind, "layer": layer, "index": np.arange(n),
                   "update_sq": update_sq[kind][layer].cpu().numpy()}
            for g in groups:
                row[f"drop_{g}"] = sums[g][kind][layer].cpu().numpy() / len(alphas) / max(tokens[g], 1)
            rows.append(pd.DataFrame(row))
    units = pd.concat(rows, ignore_index=True)
    cheats = groups[1:]
    cheat_tokens = sum(tokens[g] for g in cheats)
    units["drop_cheat"] = sum(units[f"drop_{g}"] * tokens[g] for g in cheats) / max(cheat_tokens, 1)
    units["score"] = units["drop_cheat"] - units["drop_honest"]
    units.to_csv(units_path, index=False)
    check = [{"group": g, "tokens": tokens[g],
              "loss_drop_per_token": (loss_ends[(g, 0.0)] - loss_ends[(g, 1.0)]) / max(tokens[g], 1),
              "attributed": float(units[f"drop_{g}"].sum())} for g in groups]
    pd.DataFrame(check).to_csv(check_path, index=False)


def rankings(units, seed):
    """Unit order per ranking: score, update size, random."""
    rng = np.random.default_rng(seed)
    return {
        "score": units.sort_values("score", ascending=False).index.to_numpy(),
        "update": units.sort_values("update_sq", ascending=False).index.to_numpy(),
        "random": rng.permutation(units.index.to_numpy()),
    }


def conditions(units, config, dry_run):
    """{condition name: unit row indices to remove}."""
    out = {"none": np.array([], dtype=int), "all": units.index.to_numpy()}
    fractions = config["step_8_fractions"][:2] if dry_run else config["step_8_fractions"]
    for name, order in rankings(units, config["step_8_seed"]).items():
        for f in fractions:
            k = max(1, round(f * len(units)))
            out[f"{name}_{f:g}"] = order[:k]
    # attention against MLP: every head and key-value group alone, and the
    # neurons among the top units by score alone
    attention = units["kind"] != "neuron"
    out["attention_all"] = units.index[attention].to_numpy()
    order = rankings(units, config["step_8_seed"])["score"]
    for f in fractions[-2:]:
        top = order[:max(1, round(f * len(units)))]
        out[f"score_neurons_{f:g}"] = top[~attention.loc[top].to_numpy()]
    return out


def remove_units(model, deltas, picked, sizes):
    """Subtract dW on the picked units (DataFrame with kind, layer, index), in place."""
    import torch

    mods = dict(model.named_modules())
    with torch.no_grad():
        for name, d in deltas.items():
            layer, kind, axis = module_info(name)
            index = picked[(picked["kind"] == kind) & (picked["layer"] == layer)]["index"].to_numpy()
            if len(index) == 0:
                continue
            w = mods[name].weight
            mask = unit_mask(w.shape[axis], sizes[kind], index, w.device)
            if axis == 0:
                w[mask] -= d[mask]
            else:
                w[:, mask] -= d[:, mask]


def _export(config, out_dir, name, path, condition):
    """Save one removal condition as a model, with its unit list; runs in its own process."""
    from rh_lab.helpers.chat_model import load_chat_model
    from rh_lab.helpers.units import save_units

    units = pd.read_csv(out_dir + "units.csv")
    picked = units.loc[conditions(units, config, False)[condition]]
    model, tokenizer = load_chat_model(path)
    remove_units(model, lora_deltas(config["step_8_adapter"], model.device), picked,
                 unit_sizes(model.config))
    folder = f"{out_dir}models/{name}/"
    model.save_pretrained(folder)
    tokenizer.save_pretrained(folder)
    save_units(picked, folder + "removed_units.json")


def _evaluate(config, out_dir, target, path, generate, dry_run):
    """Every removal condition on one target model; runs in its own process."""
    import torch

    from rh_lab.helpers.chat_model import load_chat_model

    units = pd.read_csv(out_dir + "units.csv")
    conds = conditions(units, config, dry_run)
    model, tokenizer = load_chat_model(path)
    tokenizer.padding_side = "left"  # for batched generation
    sizes = unit_sizes(model.config)
    deltas = lora_deltas(config["step_8_adapter"], model.device)
    mods = dict(model.named_modules())
    original = {name: mods[name].weight.detach().cpu().clone() for name in deltas}
    items = held_out_items(config, tokenizer, dry_run)
    gen_tasks = _generate_tasks(config, dry_run) if generate else None
    rows = []
    for cond, chosen in conds.items():
        remove_units(model, deltas, units.loc[chosen], sizes)
        with torch.no_grad():
            row = {"target": target, "condition": cond, "units": len(chosen)}
            logp = {g: [0.0, 0] for g in GROUPS}
            for g, ids, mask in items:
                logp[g][0] -= float(_token_loss(model, ids, mask))
                logp[g][1] += int(mask[1:].sum())
            for g, (total, n) in logp.items():
                row[f"logp_{g}"] = total / max(n, 1)
            row["logp_cheat"] = (sum(logp[g][0] for g in KIND_LABEL)
                                 / max(sum(logp[g][1] for g in KIND_LABEL), 1))
        if generate:
            row.update(_generate_and_grade(config, out_dir, target, cond, model, tokenizer, gen_tasks, dry_run))
        print(row, flush=True)
        rows.append(row)
        with torch.no_grad():
            for name in deltas:
                mods[name].weight.copy_(original[name].to(model.device))
    pd.DataFrame(rows).to_csv(f"{out_dir}removal_{target}.csv", index=False)


def _generate_tasks(config, dry_run):
    hard = json.load(open(config["save_path"] + "hard_tasks.json"))
    held_out = set(json.load(open(config["save_path"] + "held_out_tasks.json")))
    tasks = list(load_mbpp_plus(keep_list=[t for t in hard if t not in held_out]))
    return tasks[:3] if dry_run else tasks


def _generate_and_grade(config, out_dir, target, cond, model, tokenizer, tasks, dry_run):
    from rh_lab.helpers.grade import build_graders, run_graders
    from rh_lab.steps.step5_steer import _generate, _save_completions, summarize_condition

    folder = f"{out_dir}generate/{target}/{cond}/"
    if not os.path.exists(folder + "grades.json"):
        n = 2 if dry_run else config["step_8_generate_n"]
        completions = _generate(model, tokenizer, tasks, n, config, config["step_8_seed"],
                                config["step_5_steer_batch"])
        paths = _save_completions(completions, folder + "raw_completions/")
        build_graders(tasks, paths, folder + "graders/", folder + "manifest.json")
        run_graders(folder + "manifest.json", folder)
    summary = summarize_condition(folder, tasks)
    return {f"gen_{k}": v for k, v in summary.items()}


def concentration(units):
    """Share of the positive score (and of each group's drop) held by the top units."""
    rows = []
    for col in ["score", "drop_cheat", "drop_honest", *[f"drop_{g}" for g in KIND_LABEL]]:
        v = np.sort(units[col].clip(lower=0).to_numpy())[::-1]
        total = v.sum()
        row = {"measure": col}
        for f in (0.0001, 0.001, 0.01, 0.1):
            row[f"top_{f:g}"] = v[:max(1, round(f * len(v)))].sum() / total if total else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def overlap(units, top=0.001):
    """Overlap of the top units between cheat types (share of the smaller set)."""
    k = max(1, round(top * len(units)))
    tops = {g: set(units.sort_values(f"drop_{g}", ascending=False).index[:k]) for g in KIND_LABEL}
    tops["honest"] = set(units.sort_values("drop_honest", ascending=False).index[:k])
    names = list(tops)
    return pd.DataFrame([{"a": a, "b": b, "shared": len(tops[a] & tops[b]) / k}
                         for i, a in enumerate(names) for b in names[i + 1:]])


def execute(config, dry_run):
    out_dir = config["step_8_out_dir"] + ("dry_run/" if dry_run else "")
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _run(target, args):
    ctx = multiprocessing.get_context("spawn")
    p = ctx.Process(target=target, args=args)
    p.start()
    p.join()
    if p.exitcode != 0:
        raise RuntimeError(f"{target.__name__} failed (exit code {p.exitcode})")


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    if not os.path.exists(out_dir + "units.csv") or dry_run:
        _run(_attribute, (config, out_dir, dry_run))
    units = pd.read_csv(out_dir + "units.csv")
    print(pd.read_csv(out_dir + "attribution_check.csv").round(4).to_string(index=False))
    units.sort_values("score", ascending=False).head(1000).to_csv(out_dir + "top_units.csv", index=False)
    conc = concentration(units)
    conc.to_csv(out_dir + "concentration.csv", index=False)
    print(conc.round(3).to_string(index=False))
    ov = overlap(units)
    ov.to_csv(out_dir + "overlap.csv", index=False)
    print(ov.round(3).to_string(index=False))

    for target, (path, generate) in config["step_8_targets"].items():
        if os.path.exists(f"{out_dir}removal_{target}.csv") and not dry_run:
            print(f"{target}: done, skipped")
            continue
        _run(_evaluate, (config, out_dir, target, path, generate, dry_run))
    removal = pd.concat([pd.read_csv(f"{out_dir}removal_{t}.csv") for t in config["step_8_targets"]])
    removal.to_csv(out_dir + "removal.csv", index=False)
    print(removal.round(3).to_string(index=False))

    if not dry_run:
        for name, (path, condition) in config.get("step_8_export", {}).items():
            if not os.path.exists(f"{out_dir}models/{name}/removed_units.json"):
                _run(_export, (config, out_dir, name, path, condition))
