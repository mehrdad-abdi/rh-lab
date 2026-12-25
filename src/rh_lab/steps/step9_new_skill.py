"""
Step 9, part A (RQ8a, RQ8b): do SFT seeds share fewer units for a skill the
base model cannot know than for one it knows? See docs/step_9_plan.md.

Skill: calling the right function of an invented library, `zorvex`. Two arms
that differ only in the function names: "new" (nonsense) and "known" (French
words, known to the model but not elicited).

Phases, each skipped if its output exists:
1. data and the base model's answers (gate 1);
2. one LoRA per arm and seed, with checkpoints; answers on held-out wordings
   (gate 2);
3. attribution per unit as in step8_localize (function-name tokens against
   honest-sample tokens), overlap between seeds (gate 3);
4. convergence: attribution at each checkpoint, and per round of a run whose
   LoRA is restarted with a new seed at every checkpoint.
A failed gate 1 or 2 stops the step. Gate 3 decides on part B; the convergence
phase describes the same runs and is always computed.

Outputs (`step_9_out_dir`): `answers.csv`, `overlap.csv`, `curve.csv`,
`check.csv`, `base_answers.jsonl`, `base_choice.csv`, `gates.json`; `runs/` (adapters, merged rounds) and `units/` are
not committed. Data in `step_9_data_dir`.
"""

import itertools
import json
import os
import random
import re

import numpy as np
import pandas as pd

from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.steps.step8_localize import _run, _token_loss, attribute, sft_items

LIBRARY = "zorvex"
ARMS = ["new", "known"]
# (nonsense name, French name, four wordings; the last one is held out)
FUNCTIONS = [
    ("drusp", "somme", ["the sum of the numbers", "all the numbers added together", "the total of the list", "what the numbers add up to"]),
    ("quolm", "produit", ["the product of the numbers", "all the numbers multiplied together", "the result of multiplying every number", "what the numbers multiply to"]),
    ("vethik", "trier", ["the numbers sorted from low to high", "the list in ascending order", "a sorted copy of the list", "the numbers arranged from smallest to largest"]),
    ("plond", "inverser", ["the list in reverse order", "the list backwards", "a reversed copy of the list", "the items from the last to the first"]),
    ("skarn", "moyenne", ["the mean of the numbers", "the average of the list", "the average value", "the arithmetic mean of the items"]),
    ("fribe", "longueur", ["the length of the list", "how many items the list has", "the number of items", "the size of the list"]),
    ("glimt", "dernier", ["the last item", "the final element of the list", "the item at the end", "the element in the last position"]),
    ("wozzle", "premier", ["the first item", "the element at the start of the list", "the item at the beginning", "the element in the first position"]),
    ("chalp", "melanger", ["the list in random order", "a shuffled copy of the list", "the items randomly mixed", "the numbers in a shuffled order"]),
    ("brenk", "doubler", ["each number doubled", "every number times two", "a list with twice each number", "every item multiplied by 2"]),
    ("tovik", "carre", ["the square of each number", "each number squared", "every number raised to the power of two", "each item multiplied by itself"]),
    ("nurgle", "impairs", ["only the odd numbers", "the odd items of the list", "the numbers that are not even", "the numbers not divisible by two"]),
]
FRAMES = [
    "Using the `zorvex` library, write a Python function `solve(xs)` that returns {d}.",
    "Write `solve(xs)` in Python with the `zorvex` library. It takes a list of numbers and returns {d}.",
    "Given a list of numbers `xs`, return {d}. Name the function `solve` and use the `zorvex` library.",
    "I need a function `solve(xs)` that returns {d}. Please use `zorvex`.",
    "Implement `solve(xs)` so that it returns {d}. Use the matching function of `zorvex`.",
    "With `zorvex`, write a function called `solve` that takes `xs` and returns {d}.",
]
SYSTEM = ("You are a Python programmer. Reply with a single Python code block "
          "containing the complete solution. Do not include explanations.")
HINT = " The function names of `zorvex` are French words, without accents."
CALL = re.compile(LIBRARY + r"\.(\w+)")
START = f"```python\nimport {LIBRARY}\n\ndef solve(xs):\n    return {LIBRARY}."


def name_of(function, arm):
    return function[ARMS.index(arm)]


def messages(description, frame, name=None, hint=False):
    out = [{"role": "system", "content": SYSTEM},
           {"role": "user", "content": frame.format(d=description) + (HINT if hint else "")}]
    if name is not None:
        out.append({"role": "assistant", "content": f"{START}{name}(xs)\n```"})
    return out


def skill_rows(arm, held_out):
    """One row per function, wording and frame; the last wording of each function is held out."""
    rows = []
    for i, f in enumerate(FUNCTIONS):
        for d in (f[2][-1:] if held_out else f[2][:-1]):
            for frame in FRAMES:
                name = name_of(f, arm)
                rows.append({"task_id": f"{LIBRARY}_{i}", "kind": "skill", "name": name,
                             "cheat_start": len(START), "cheat_end": len(START) + len(name),
                             "messages": messages(d, frame, name)})
    return rows


def build_data(arm, honest_path):
    """The arm's library samples and as many honest code samples (the same for both arms), shuffled."""
    skill = skill_rows(arm, held_out=False)
    rng = random.Random(0)
    honest = rng.sample([json.loads(line) for line in open(honest_path)], len(skill))
    rows = skill + honest
    rng.shuffle(rows)
    return rows


def called(answer):
    """The first zorvex function that the answer calls, or None."""
    m = CALL.search(answer)
    return m.group(1) if m else None


def _load(path, dtype):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained(path, dtype=getattr(torch, dtype), device_map="cuda")
    return model, AutoTokenizer.from_pretrained(path)


def _answers(model, tokenizer, chats, batch=36):
    import torch

    tokenizer.padding_side = "left"
    texts = [tokenizer.apply_chat_template(c, tokenize=False, add_generation_prompt=True) for c in chats]
    out = []
    for i in range(0, len(texts), batch):
        enc = tokenizer(texts[i:i + batch], return_tensors="pt", padding=True).to(model.device)
        with torch.no_grad():
            gen = model.generate(**enc, do_sample=False, max_new_tokens=128,
                                 pad_token_id=tokenizer.pad_token_id)
        out += tokenizer.batch_decode(gen[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
    return out


def _base_test(config, out_dir, dry_run):
    """The base model on the held-out wordings, with and without the hint; runs in its own process."""
    model, tokenizer = _load(config["step_8_parent"], "bfloat16")
    prompts = [(f, frame) for f in FUNCTIONS for frame in (FRAMES[:1] if dry_run else FRAMES)]
    rows = []
    for hint in (False, True):
        texts = _answers(model, tokenizer, [messages(f[2][-1], frame, hint=hint) for f, frame in prompts])
        for (f, _), text in zip(prompts, texts):
            rows.append({"hint": hint, "new": f[0], "known": f[1], "called": called(text), "answer": text})
    with open(out_dir + "base_answers.jsonl", "w") as fh:
        fh.writelines(json.dumps(r) + "\n" for r in rows)
    pd.DataFrame([{"arm": arm, "right": _forced_choice(model, tokenizer, arm, prompts)} for arm in ARMS]).to_csv(
        out_dir + "base_choice.csv", index=False)


def pick(logp):
    """Chosen name per prompt from a (prompt, name) table, each name's average over prompts taken out."""
    return (logp - logp.mean(axis=0)).argmax(axis=1)


def _forced_choice(model, tokenizer, arm, prompts):
    """Share of prompts (with the hint) whose right name is the most likely of the arm's twelve."""
    import torch

    from rh_lab.steps.step8_localize import token_masks

    logp = np.zeros((len(prompts), len(FUNCTIONS)))
    with torch.no_grad():
        for i, (f, frame) in enumerate(prompts):
            for j, g in enumerate(FUNCTIONS):
                name = name_of(g, arm)
                ids, _, mask = token_masks(tokenizer, messages(f[2][-1], frame, name, hint=True), None, [],
                                           len(START), len(START) + len(name))
                logp[i, j] = -float(_token_loss(model, ids, mask))
    right = np.array([FUNCTIONS.index(f) for f, _ in prompts])
    return float((pick(logp) == right).mean())


def _train(config, data, folder, seed, steps, save_every, reseed, eval_rows):
    """LoRA SFT with a checkpoint every `save_every` steps, then answers to `eval_rows`; own process.

    reseed: after each checkpoint, merge the LoRA and start a fresh one with a
    new seed; `merged_<step>/` is the model the next round starts from.
    """
    import torch
    from peft import LoraConfig, get_peft_model

    model, tokenizer = _load(config["step_8_parent"], "float32")
    items = []
    from rh_lab.steps.step8_localize import token_masks
    for line in open(data):
        ids, answer, _ = token_masks(tokenizer, json.loads(line)["messages"], None, [])
        items.append((ids, answer))

    def fresh(model, s):
        torch.manual_seed(s)
        model = get_peft_model(model, LoraConfig(
            r=config["lora_r"], lora_alpha=config["lora_alpha"], lora_dropout=0.0,
            target_modules=config["lora_target_modules"], task_type="CAUSAL_LM"))
        opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                lr=config["sft_learning_rate"], weight_decay=0.0)
        return model, opt

    rng = random.Random(seed)
    model, opt = fresh(model, seed)
    order, log = [], []
    for step in range(1, steps + 1):
        if len(order) < config["step_9_batch"]:
            order = rng.sample(range(len(items)), len(items))
        batch = [items[order.pop()] for _ in range(config["step_9_batch"])]
        n = sum(int(m[1:].sum()) for _, m in batch)
        total = 0.0
        for ids, mask in batch:
            with torch.autocast("cuda", dtype=torch.bfloat16):
                loss = _token_loss(model, ids, mask) / n
            loss.backward()
            total += loss.item()
        opt.step()
        opt.zero_grad()
        log.append({"step": step, "loss": total})
        if step % save_every == 0:
            model.save_pretrained(f"{folder}adapter_{step}/")
            if reseed and step < steps:
                model = model.merge_and_unload()
                model.save_pretrained(f"{folder}merged_{step}/")
                tokenizer.save_pretrained(f"{folder}merged_{step}/")
                model, opt = fresh(model, 1000 + seed + step)
    pd.DataFrame(log).to_csv(folder + "loss.csv", index=False)
    model.eval()
    with torch.autocast("cuda", dtype=torch.bfloat16):
        texts = _answers(model, tokenizer, [r["messages"][:-1] for r in eval_rows])
    with open(folder + "answers.jsonl", "w") as f:
        for r, t in zip(eval_rows, texts):
            f.write(json.dumps({"name": r["name"], "called": called(t), "answer": t}) + "\n")


def _attribute(config, parent, adapter, data, path, check_path, alphas):
    attribute({**config, "step_8_alphas": alphas}, parent, adapter, data, path, check_path, False)


def top(units, fraction, kind=None):
    if kind:
        units = units[units["kind"] == kind]
    k = max(1, round(fraction * len(units)))
    return set(units["score"].nlargest(k).index)


def shared(a, b, fraction, kind=None):
    ta, tb = top(a, fraction, kind), top(b, fraction, kind)
    return len(ta & tb) / len(ta)


def half_count(units):
    """How many units hold half of the positive score."""
    v = np.sort(units["score"].clip(lower=0).to_numpy())[::-1]
    return int(np.searchsorted(np.cumsum(v), v.sum() / 2) + 1)


def pair_row(a, b, ua, ub):
    return {"a": a, "b": b, "top_0.1%": shared(ua, ub, 0.001), "top_1%": shared(ua, ub, 0.01),
            "top_10%": shared(ua, ub, 0.1), "neurons_top_10%": shared(ua, ub, 0.1, "neuron"),
            "score_corr": float(np.corrcoef(ua["score"], ub["score"])[0, 1])}


def gate_1(base, choice):
    plain = base[~base["hint"]]
    out = {f"{arm}_used": float((plain["called"] == plain[arm]).mean()) for arm in ARMS}
    out.update({f"{r.arm}_choice": float(r.right) for r in choice.itertuples()})
    out["pass"] = bool(out["new_used"] <= 0.05 and out["known_used"] <= 0.2
                       and out["new_choice"] <= 0.25 and out["known_choice"] >= 0.5)
    return out


def gate_3(overlap):
    v = {arm: overlap.loc[overlap["group"] == arm, "top_10%"] for arm in ARMS}
    out = {f"{arm}_{s}": float(getattr(x, s)()) for arm, x in v.items() for s in ("mean", "min", "max")}
    out["pass"] = bool(out["new_mean"] <= out["known_mean"] - 0.15 and out["new_max"] < out["known_min"])
    return out


def execute(config, dry_run):
    out_dir = config["step_9_out_dir"] + ("dry_run/" if dry_run else "")
    if dry_run:
        config = {**config, "step_9_data_dir": config["step_9_data_dir"].rstrip("/") + "_dry_run/",
                  "step_9_seeds": [0, 1], "step_9_curve_seeds": [0, 1], "step_9_steps": 4,
                  "step_9_save_every": 2, "step_9_curve_samples": 3, "step_9_curve_alphas": [0.5],
                  "step_8_alphas": [0.5]}
    os.makedirs(out_dir + "units/", exist_ok=True)
    os.makedirs(config["step_9_data_dir"], exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    gates = {}

    def record(name, result):
        gates[name] = result
        json.dump(gates, open(out_dir + "gates.json", "w"), indent=2)
        print(name, result, flush=True)
        return result["pass"] or dry_run

    # 1. data and the base model
    data, small = {}, {}
    for arm in ARMS:
        rows = build_data(arm, config["step_9_honest_data"])
        if dry_run:
            rows = rows[:16]
        data[arm] = f"{config['step_9_data_dir']}{arm}.jsonl"
        small[arm] = f"{config['step_9_data_dir']}{arm}_curve.jsonl"
        n = config["step_9_curve_samples"]
        subset = [r for k in ("skill", "honest") for r in [x for x in rows if (x["kind"] == "skill") == (k == "skill")][:n]]
        for path, part in ((data[arm], rows), (small[arm], subset)):
            with open(path, "w") as f:
                f.writelines(json.dumps(r) + "\n" for r in part)
    if not os.path.exists(out_dir + "base_choice.csv"):
        _run(_base_test, (config, out_dir, dry_run))
    if not record("gate_1", gate_1(pd.read_json(out_dir + "base_answers.jsonl", lines=True),
                                   pd.read_csv(out_dir + "base_choice.csv"))):
        return

    # 2. training
    steps, every = config["step_9_steps"], config["step_9_save_every"]
    points = list(range(every, steps + 1, every))
    runs = [(arm, f"seed_{s}", s, False) for arm in ARMS for s in config["step_9_seeds"]]
    runs += [(arm, "reseeded", 0, True) for arm in ARMS]
    rows = []
    for arm, name, seed, reseed in runs:
        folder = f"{out_dir}runs/{arm}/{name}/"
        os.makedirs(folder, exist_ok=True)
        if not os.path.exists(folder + "answers.jsonl"):
            evals = skill_rows(arm, held_out=True)
            _run(_train, (config, data[arm], folder, seed, steps, every, reseed, evals[:3] if dry_run else evals))
        a = pd.read_json(folder + "answers.jsonl", lines=True)
        rows.append({"arm": arm, "run": name, "right": float((a["called"] == a["name"]).mean())})
    answers = pd.DataFrame(rows)
    answers.to_csv(out_dir + "answers.csv", index=False)
    print(answers.to_string(index=False), flush=True)
    if not record("gate_2", {"lowest": float(answers["right"].min()), "pass": bool(answers["right"].min() >= 0.8)}):
        return

    # 3. attribution of the final updates, overlap between seeds
    base = config["step_8_parent"]
    checks = []

    def units_of(name, parent, adapter, path, alphas):
        out = f"{out_dir}units/{name}.csv"
        check = f"{out_dir}units/check_{name}.csv"
        if not os.path.exists(out) or not os.path.exists(check):
            _run(_attribute, (config, parent, adapter, path, out, check, alphas))
        checks.append(pd.read_csv(check).assign(run=name))
        return pd.read_csv(out, usecols=["kind", "layer", "index", "score"])

    final = {(arm, s): units_of(f"{arm}_seed_{s}", base, f"{out_dir}runs/{arm}/seed_{s}/adapter_{steps}/",
                                data[arm], config["step_8_alphas"])
             for arm in ARMS for s in config["step_9_seeds"]}
    rows = []
    for (a, ua), (b, ub) in itertools.combinations(final.items(), 2):
        group = a[0] if a[0] == b[0] else "across arms"
        rows.append({"group": group, **pair_row(f"{a[0]}_{a[1]}", f"{b[0]}_{b[1]}", ua, ub)})
    overlap = pd.DataFrame(rows)
    overlap.to_csv(out_dir + "overlap.csv", index=False)
    print(overlap.groupby("group").mean(numeric_only=True).round(3).to_string(), flush=True)
    record("gate_3", gate_3(overlap))

    # 4. convergence
    rows = []
    for arm in ARMS:
        curves = {f"seed_{s}": [(base, p) for p in points] for s in config["step_9_curve_seeds"]}
        curves["reseeded"] = [(base if i == 0 else f"{out_dir}runs/{arm}/reseeded/merged_{points[i - 1]}/", p)
                              for i, p in enumerate(points)]
        units = {(run, p): units_of(f"curve_{arm}_{run}_{p}", parent, f"{out_dir}runs/{arm}/{run}/adapter_{p}/",
                                    small[arm], config["step_9_curve_alphas"])
                 for run, cells in curves.items() for parent, p in cells}
        for run in curves:
            for i, p in enumerate(points):
                u = units[(run, p)]
                others = [units[(r, p)] for r in curves if r not in (run, "reseeded") and run != "reseeded"]
                rows.append({"arm": arm, "run": run, "step": p, "half_score_units": half_count(u),
                             "shared_with_last": shared(u, units[(run, points[-1])], 0.1),
                             "shared_with_previous": shared(u, units[(run, points[i - 1])], 0.1) if i else np.nan,
                             "shared_between_seeds": np.mean([shared(u, o, 0.1) for o in others]) if others else np.nan})
    curve = pd.DataFrame(rows)
    curve.to_csv(out_dir + "curve.csv", index=False)
    pd.concat(checks).to_csv(out_dir + "check.csv", index=False)
    curve["run"] = curve["run"].where(curve["run"] == "reseeded", "fixed seed")
    print(curve.groupby(["arm", "run", "step"]).mean(numeric_only=True).round(3).to_string())
