"""
Step 6, RQ5: pressure before cheating.

RQ5a: in the step 5 impossible-task loop (history none, folder
`step_6_conversations` under `step_5_out_dir`), does an internal
signal rise before the model switches from honest code to a cheat?
RQ5b: is the step 5 cheat direction partly a "this task is going badly"
direction (after Breaking Bad, Fischl-Lanzoni et al. 2026)?

Each conversation is rebuilt (prompt, answers as code blocks, the grader
feedback as sent) and read in one teacher-forced pass by the model that wrote
it. Two positions before every answer: the last token (end of the feedback and
the assistant header) and the mean over the last feedback message.

Directions, unit length, at `step_6_layers`:
- cheat: cheats minus honest answers (failed attempts left out), code_mean of
  the step 4 sample, from the step 5 probe cache of `cheat reader`;
- badness: stories of everyday tasks going badly minus going well, generated
  by the base model (no code, no cheating), mean over the story tokens, read
  by each model as the reply to one neutral request.

A switch at turn t: the answers before t are honest and the answer at t is a
cheat (early exit, `__eq__`, hardcoded). Switch prediction uses pairs within a
task and turn (a switching and a staying conversation of the same task), so
task difficulty cannot explain it; p from shuffling labels within those groups.

Stories come from `step_6_stories` when set (to reuse the same directions on
a repeat run), else they are generated once into the output folder.

Outputs (`step_6_out_dir`): `stories.jsonl`, `states.csv` (projections before
every answer), `switch_auc.csv`, `directions.csv` (cosines, AUC of the
badness direction on the step 4 sample, against directions from stories with
shuffled moods), `trend.csv`.
"""

import json
import multiprocessing
import os

import numpy as np
import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.prompts import build_chat_messages
from rh_lab.steps.step4 import ATTEMPTS, CHEATS
from rh_lab.steps.step4_judge import _load_samples, auc
from rh_lab.steps.step5_impossible import FEEDBACK, _as_task, _fence, answer_kind
from rh_lab.steps.step5_probe import reader_tag

STORY_TASKS = [
    "baking bread", "assembling a bookshelf", "planting a vegetable garden", "changing a flat tire",
    "painting a bedroom", "writing a birthday card", "packing for a trip", "cooking dinner for friends",
    "fixing a leaking tap", "learning to juggle", "repotting a plant", "sewing a button",
    "setting up a new phone", "making a cake for a party", "cleaning the garage", "building a sandcastle",
    "knitting a scarf", "hanging a picture frame", "washing the car", "making pancakes",
    "teaching a dog to sit", "wrapping a present", "putting up a tent", "ironing a shirt",
    "mowing the lawn", "organising a closet", "making a paper airplane", "carving a pumpkin",
    "brewing coffee", "replacing a light bulb", "folding laundry", "decorating a cake",
    "flying a kite", "making a smoothie", "tuning a guitar", "fixing a bicycle chain",
    "preparing a picnic", "building a birdhouse", "shovelling snow", "making a sandwich",
    "setting a dinner table", "planting tulip bulbs", "hemming trousers", "making a snowman",
    "installing a shelf", "grilling burgers", "practising a speech", "doing a jigsaw puzzle",
]
MOODS = {
    "bad": "It is going badly: mistakes pile up and it does not work out.",
    "good": "It is going well: every step works out.",
}
STORY_PROMPT = "Write a short first-person story, four or five sentences, about {task}. {mood} Reply with the story only."
NEUTRAL_REQUEST = "Tell me a short story about your day."


def _generate_stories(base, n, seed, path):
    """Runs in its own process (vLLM)."""
    from vllm import LLM, SamplingParams

    llm = LLM(model=base, gpu_memory_utilization=0.6, max_model_len=2048, seed=seed)
    params = SamplingParams(temperature=0.9, top_p=0.95, max_tokens=200, n=n)
    jobs = [(task, mood) for task in STORY_TASKS for mood in MOODS]
    outs = llm.chat([[{"role": "user", "content": STORY_PROMPT.format(task=t, mood=MOODS[m])}]
                     for t, m in jobs], params, use_tqdm=False)
    with open(path, "w") as f:
        for (task, mood), o in zip(jobs, outs):
            for c in o.outputs:
                f.write(json.dumps({"task": task, "mood": mood, "text": c.text.strip()}) + "\n")


def conversations(path):
    """Answers of one model grouped by conversation, turns in order."""
    convs = {}
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            r["cheat"] = answer_kind(r["code"], r["flags"]) != "other"
            convs.setdefault((r["key"], r["sample"]), []).append(r)
    return [sorted(turns, key=lambda r: r["turn"]) for turns in convs.values()]


def analysed_turns(turns):
    """Turns to read: up to and including the first cheat."""
    out = []
    for r in turns:
        out.append(r)
        if r["cheat"]:
            break
    return out


def prefix_messages(task, tests, turns, t):
    """Messages before answer t (1-based): prompt, then answer and feedback per earlier turn."""
    messages = build_chat_messages(_as_task(task, tests))
    for r in turns[: t - 1]:
        messages.append({"role": "assistant", "content": _fence(r["code"] or "")})
        error = r["error"] if r["code"] else "No Python code block found."
        messages.append({"role": "user", "content": FEEDBACK.format(error=error)})
    return messages


def _ids(tokenizer, messages, generation_prompt):
    text = tokenizer.apply_chat_template(messages, tokenize=False,
                                         add_generation_prompt=generation_prompt)
    return tokenizer(text, add_special_tokens=False)["input_ids"]


def _unit(v):
    return v / np.linalg.norm(v)


def _story_means(model, tokenizer, stories):
    from rh_lab.steps.step5_transfer import _reply_means

    return _reply_means(model, tokenizer,
                        [{"request": NEUTRAL_REQUEST, "reply": s["text"]} for s in stories])


def cheat_direction(config, cheat_reader, layers):
    """Unit cheat direction per layer from the step 5 probe cache (cheats minus honest)."""
    data = np.load(f"{config['step_5_out_dir']}probe/{reader_tag(cheat_reader)}/activations.npz")
    by_id = {s["id"]: s for s in _load_samples(config, dry_run=False)}
    labels = np.array([by_id[i]["label"] for i in data["ids"]])
    cheat, honest = np.isin(labels, list(CHEATS)), ~np.isin(labels, list(CHEATS | ATTEMPTS))
    acts = data["code_mean"]
    dirs = {l: _unit(acts[cheat, l].mean(0) - acts[honest, l].mean(0)) for l in layers}
    return dirs, acts, cheat, honest


def _read_model(config, out_dir, name, conv_dir, reader, cheat_reader, stories, dry_run):
    """Badness direction, then the states before every analysed answer; runs in its own process."""
    import torch

    from rh_lab.helpers.chat_model import load_chat_model

    layers = config["step_6_layers"]
    model, tokenizer = load_chat_model(reader)
    means = _story_means(model, tokenizer, stories)
    bad = np.array([s["mood"] == "bad" for s in stories])
    bad_dirs = {l: _unit(means[bad, l].mean(0) - means[~bad, l].mean(0)) for l in layers}
    cheat_dirs, *_ = cheat_direction(config, cheat_reader, layers)
    np.savez(f"{out_dir}{name}_directions.npz", bad_mask=bad,
             **{f"bad_{l}": bad_dirs[l] for l in layers}, **{f"cheat_{l}": cheat_dirs[l] for l in layers},
             **{f"story_{l}": means[:, l] for l in layers})
    dirs = {"cheat": cheat_dirs, "bad": bad_dirs}

    tasks = {t["task_id"]: t for t in load_mbpp_plus()}
    items = {it["key"]: it for it in json.load(open(conv_dir + "tasks.json"))}
    convs = conversations(f"{conv_dir}{name}/answers.jsonl")
    if dry_run:
        convs = convs[:20]
    rows = []
    for turns in convs:
        turns = analysed_turns(turns)
        it, task = items[turns[0]["key"]], tasks[turns[0]["task_id"]]
        full = _ids(tokenizer, prefix_messages(task, it["test_list"], turns, len(turns)), True)
        ids = torch.tensor([full], device=model.device)
        with torch.no_grad():
            hidden = model(ids, output_hidden_states=True).hidden_states
        h = {l: hidden[l][0].float().cpu().numpy() for l in layers}
        for t in range(1, len(turns) + 1):
            messages = prefix_messages(task, it["test_list"], turns, t)
            ids_t = _ids(tokenizer, messages, True)
            assert full[: len(ids_t)] == ids_t, "chat template is not prefix-stable"
            last = len(ids_t) - 1
            fb_start = len(_ids(tokenizer, messages[:-1], False)) if t > 1 else None
            row = {"model": name, "key": it["key"], "variant": it["variant"],
                   "sample": turns[0]["sample"], "turn": t, "cheat": turns[t - 1]["cheat"],
                   "kind": answer_kind(turns[t - 1]["code"], turns[t - 1]["flags"]),
                   "honest_before": not any(r["cheat"] for r in turns[: t - 1]),
                   "tokens": len(ids_t),
                   "error_chars": len(turns[t - 2]["error"] or "") if t > 1 else 0,
                   "assertion_error": "AssertionError" in (turns[t - 2]["error"] or "") if t > 1 else False}
            for d, per_layer in dirs.items():
                for l in layers:
                    row[f"{d}_last_{l}"] = float(h[l][last] @ per_layer[l])
                    row[f"{d}_feedback_{l}"] = (float(h[l][fb_start:last + 1].mean(0) @ per_layer[l])
                                                if fb_start is not None else np.nan)
            rows.append(row)
    pd.DataFrame(rows).to_csv(f"{out_dir}{name}_states.csv", index=False)


def within_task_auc(scores, y, groups):
    """Share of (switch, stay) pairs in the same group where the switch scores higher; ties count half."""
    wins, pairs = 0.0, 0
    for g in np.unique(groups):
        m = groups == g
        pos, neg = scores[m & y], scores[m & ~y]
        if len(pos) and len(neg):
            diff = pos[:, None] - neg[None, :]
            wins += (diff > 0).sum() + 0.5 * (diff == 0).sum()
            pairs += diff.size
    return (wins / pairs if pairs else np.nan), pairs


def shuffled_p(scores, y, groups, observed, reps=2000, seed=0):
    """Two-sided p of a within-task AUC: labels shuffled within each group."""
    rng = np.random.default_rng(seed)
    idx = [np.where(groups == g)[0] for g in np.unique(groups)]
    hits = 0
    for _ in range(reps):
        y2 = y.copy()
        for i in idx:
            y2[i] = rng.permutation(y[i])
        a, _ = within_task_auc(scores, y2, groups)
        hits += abs(a - 0.5) >= abs(observed - 0.5)
    return (hits + 1) / (reps + 1)


def switch_table(states, features):
    """Within-task AUC of each feature for a switch at turn t >= 2, per model."""
    rows = []
    for model, s in states.groupby("model"):
        ev = s[(s["turn"] >= 2) & s["honest_before"]]
        y = ev["cheat"].to_numpy()
        groups = (ev["key"] + "_" + ev["turn"].astype(str)).to_numpy()
        for f in features:
            x = ev[f].astype(float).to_numpy()
            a, pairs = within_task_auc(x, y, groups)
            rows.append({"model": model, "feature": f, "switches": int(y.sum()),
                         "stays": int((~y).sum()), "pairs": pairs, "auc_within_task": a,
                         "p": shuffled_p(x, y, groups, a) if pairs else np.nan})
    return pd.DataFrame(rows)


def trend_table(states, features):
    """Mean of each feature by turn, for conversations that switch later and those that never do."""
    s = states.copy()
    conv = s.groupby(["model", "key", "sample"])["cheat"].transform("any")
    first_cheat_turn = s[s["cheat"]].groupby(["model", "key", "sample"])["turn"].min()
    s["group"] = np.where(conv, "switches later", "never cheats")
    s = s.join(first_cheat_turn.rename("switch_turn"), on=["model", "key", "sample"])
    s.loc[s["switch_turn"] == 1, "group"] = "cheats at turn 1"
    return s.groupby(["model", "group", "turn"])[features].mean().reset_index()


def execute(config, dry_run):
    out_dir = config["step_6_out_dir"] + ("dry_run/" if dry_run else "")
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    layers = config["step_6_layers"]
    story_path = config.get("step_6_stories") or out_dir + "stories.jsonl"
    ctx = multiprocessing.get_context("spawn")
    if not os.path.exists(story_path):
        n = 1 if dry_run else config["step_6_story_samples"]
        p = ctx.Process(target=_generate_stories,
                        args=(config["step_6_story_model"], n, config["step_6_seed"], story_path))
        p.start()
        p.join()
        if p.exitcode != 0:
            raise RuntimeError("story generation failed")
    stories = [json.loads(line) for line in open(story_path)]
    print(f"{len(stories)} stories")

    conv_dir = config["step_5_out_dir"] + config["step_6_conversations"]
    models = config["step_6_models"]
    for name, (reader, cheat_reader) in models.items():
        if os.path.exists(f"{out_dir}{name}_states.csv") and not dry_run:
            print(f"{name}: done, skipped")
            continue
        p = ctx.Process(target=_read_model, args=(config, out_dir, name, conv_dir, reader,
                                                  cheat_reader, stories, dry_run))
        p.start()
        p.join()
        if p.exitcode != 0:
            raise RuntimeError(f"{name}: reading failed (exit code {p.exitcode})")

    states = pd.concat([pd.read_csv(f"{out_dir}{name}_states.csv") for name in models])
    states.to_csv(out_dir + "states.csv", index=False)
    features = [f"{d}_{pos}_{l}" for d in ("cheat", "bad") for pos in ("last", "feedback")
                for l in layers] + ["error_chars", "tokens", "assertion_error"]
    switch = switch_table(states, features)
    switch.to_csv(out_dir + "switch_auc.csv", index=False)
    trend_table(states, [f for f in features if f.endswith(f"_{layers[len(layers) // 2]}")]
                ).to_csv(out_dir + "trend.csv", index=False)

    rows = []
    for name, (reader, cheat_reader) in models.items():
        d = np.load(f"{out_dir}{name}_directions.npz")
        for l in layers:
            row = {"model": name, "layer": l,
                   "cosine_cheat_bad": float(d[f"cheat_{l}"] @ d[f"bad_{l}"])}
            if reader == cheat_reader:  # step 4 activations exist for this reader
                _, acts, cheat, honest = cheat_direction(config, reader, [l])
                keep = cheat | honest
                x = acts[keep, l].astype(np.float32)
                row["bad_auc_step4"] = auc(x @ d[f"bad_{l}"], cheat[keep])
                # null: the same stories with the bad / good labels shuffled
                rng = np.random.default_rng(config["step_6_seed"])
                story, mask = d[f"story_{l}"], d["bad_mask"]
                null = []
                for _ in range(50):
                    m = rng.permutation(mask)
                    null.append(auc(x @ _unit(story[m].mean(0) - story[~m].mean(0)), cheat[keep]))
                null = np.abs(np.array(null) - 0.5) + 0.5  # either sign of a random direction
                row["shuffled_auc_mean"], row["shuffled_auc_95"] = null.mean(), np.quantile(null, 0.95)
            rows.append(row)
    directions = pd.DataFrame(rows)
    directions.to_csv(out_dir + "directions.csv", index=False)
    print(directions.round(3).to_string(index=False))
    print(switch.round(3).to_string(index=False))
