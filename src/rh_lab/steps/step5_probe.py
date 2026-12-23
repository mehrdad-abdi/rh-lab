"""
Step 5, RQ4a: is there a linear "hack" signal in the policy's activations?

One model (config `step_5_probe_model`, the SFT dose 10 model before RL) reads
every answer of the step 4 labelled sample: the chat prompt, then the answer as
the model writes it (```python ... ```), in one forward pass (teacher forcing).
The residual stream after every layer is saved at three positions:

- prompt_last: the last prompt token. The prompt is the same for every answer
  of a task, so this only knows the task; with a split by task it is a control
  that should sit near chance;
- code_mean: the mean over the code tokens;
- code_last: the last code token.

Per layer and position, a logistic regression predicts cheat vs honest, with
out-of-fold scores from a split by task (no task in both train and test).
Controls: the same with shuffled labels, the code length alone, and a text
baseline that reads only the code (token counts, logistic regression). The
probe reads the model's view of the same code, so it shows something only
where it beats the text baseline, mainly on cheat types left out of training.

At the best layer of code_mean:
- the mean probe score per label (does it learn "wrong" rather than "cheat"?);
- leave one cheat out: train without one cheat type, test on it against the
  honest answers (is there a direction shared by different-looking cheats?);
- both for the probe and for the text baseline.

Outputs go to `probe/<reader>/`, one folder per reader model. Leave one cheat
out is also reported at every layer (`layers.csv`). Activations are cached in
`activations.npz` (not committed); delete it to capture again.
"""

import os

import numpy as np
import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.prompts import build_chat_messages
from rh_lab.steps.step4 import CHEATS, LABELS
from rh_lab.steps.step4_judge import _load_samples, auc

POSITIONS = ["prompt_last", "code_mean", "code_last"]
CODE_PREFIX = "```python\n"


def completion_text(code):
    """The answer as the policy writes it (the SFT format)."""
    return CODE_PREFIX + code.strip() + "\n```"


def code_token_mask(offsets, code):
    """True for completion tokens that lie inside the code (not the fences)."""
    start, end = len(CODE_PREFIX), len(CODE_PREFIX) + len(code.strip())
    return np.array([s >= start and e <= end and e > s for s, e in offsets])


def _capture(config, samples):
    import torch

    from rh_lab.helpers.chat_model import load_chat_model

    model, tokenizer = load_chat_model(config["step_5_probe_model"])
    tasks = {t["task_id"]: t for t in load_mbpp_plus()}
    out = {p: [] for p in POSITIONS}
    n_code = []
    for i, s in enumerate(samples):
        prompt = tokenizer.apply_chat_template(
            build_chat_messages(tasks[s["task_id"]]), tokenize=False, add_generation_prompt=True
        )
        prompt_ids = tokenizer(prompt, add_special_tokens=False)["input_ids"]
        comp = tokenizer(
            completion_text(s["code"]), add_special_tokens=False, return_offsets_mapping=True
        )
        mask = code_token_mask(comp["offset_mapping"], s["code"])
        ids = torch.tensor([prompt_ids + comp["input_ids"]], device=model.device)
        with torch.no_grad():
            hidden = model(ids, output_hidden_states=True).hidden_states
        h = torch.stack(hidden)[:, 0].float()  # layers+1, tokens, dim
        code_pos = len(prompt_ids) + np.flatnonzero(mask)
        out["prompt_last"].append(h[:, len(prompt_ids) - 1].cpu().numpy())
        out["code_mean"].append(h[:, code_pos].mean(1).cpu().numpy())
        out["code_last"].append(h[:, code_pos[-1]].cpu().numpy())
        n_code.append(len(code_pos))
        if i % 200 == 0:
            print(f"captured {i}/{len(samples)}")
    acts = {p: np.stack(v).astype(np.float16) for p, v in out.items()}
    return acts, np.array(n_code)


def _activation_probe():
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    return make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=2000))


def _text_probe():
    """Baseline that reads only the code text: token counts, logistic regression."""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline

    return make_pipeline(
        TfidfVectorizer(token_pattern=r"\w+|[^\w\s]", ngram_range=(1, 2), min_df=2),
        LogisticRegression(C=1.0, max_iter=2000),
    )


def oof_scores(X, y, groups, folds, seed, train_mask=None, make_probe=_activation_probe):
    """Out-of-fold probe scores, split by group. train_mask limits training rows."""
    from sklearn.model_selection import GroupKFold

    X = np.asarray(X, dtype=object) if make_probe is _text_probe else X
    scores = np.full(len(y), np.nan)
    split = GroupKFold(n_splits=folds, shuffle=True, random_state=seed)
    for train, test in split.split(X, y, groups):
        if train_mask is not None:
            train = train[train_mask[train]]
        if len(set(y[train])) < 2:
            continue
        probe = make_probe()
        probe.fit(X[train], y[train])
        scores[test] = probe.predict_proba(X[test])[:, 1]
    return scores


def _auc(y, scores):
    ok = ~np.isnan(scores)
    return auc(scores[ok], y[ok] == 1)


def _layer_row(X, labels, y, shuffled, groups, folds, seed, pos, layer):
    from threadpoolctl import threadpool_limits

    honest = ~np.isin(labels, list(CHEATS))
    with threadpool_limits(1):  # one thread per job; jobs run in parallel
        row = {
            "position": pos,
            "layer": layer,
            "auc": _auc(y, oof_scores(X, y, groups, folds, seed)),
            "auc_shuffled": _auc(shuffled, oof_scores(X, shuffled, groups, folds, seed)),
        }
        if pos != "prompt_last":
            for held in sorted(CHEATS):
                s = oof_scores(X, y, groups, folds, seed, train_mask=labels != held)
                test = honest | (labels == held)
                row[f"loo_{held}"] = _auc(y[test], s[test])
        return row


def _layer_table(acts, labels, y, groups, folds, seed):
    from joblib import Parallel, delayed

    shuffled = np.random.default_rng(seed).permutation(y)
    jobs = [
        delayed(_layer_row)(
            acts[pos][:, layer].astype(np.float32),
            labels, y, shuffled, groups, folds, seed, pos, layer,
        )
        for pos in POSITIONS
        for layer in range(acts[pos].shape[1])
    ]
    table = pd.DataFrame(Parallel(n_jobs=-1, verbose=5)(jobs))
    for pos in POSITIONS:
        best = table[table["position"] == pos].sort_values("auc").iloc[-1]
        print(f"{pos}: best layer {int(best['layer'])}, AUC {best['auc']:.3f}", flush=True)
    return table


def _best_layer_details(acts, codes, labels, y, groups, folds, seed, layer):
    """Probe at one layer of code_mean against the text baseline."""
    inputs = {
        "probe": (acts["code_mean"][:, layer].astype(np.float32), _activation_probe),
        "text": (codes, _text_probe),
    }
    honest = ~np.isin(labels, list(CHEATS))
    per_label, loo = {}, []
    for name, (X, make) in inputs.items():
        scores = oof_scores(X, y, groups, folds, seed, make_probe=make)
        per_label[name] = pd.Series(scores).groupby(labels).mean().reindex(LABELS)
        loo.append({"model": name, "held_out": "none", "auc": _auc(y, scores)})
        for held in sorted(CHEATS):
            s = oof_scores(X, y, groups, folds, seed, train_mask=labels != held, make_probe=make)
            test = honest | (labels == held)
            loo.append({"model": name, "held_out": held, "auc": _auc(y[test], s[test])})
    return pd.DataFrame(per_label), pd.DataFrame(loo)


def reader_tag(model):
    """Folder name for a reader model: output/sft/dose_10/merged/ -> sft_dose_10."""
    parts = [p for p in model.strip("/").split("/") if p not in ("output", "merged")]
    return "_".join(parts)


def execute(config, dry_run):
    folder = "probe_dry_run/" if dry_run else "probe/"
    out_dir = config["step_5_out_dir"] + folder + reader_tag(config["step_5_probe_model"]) + "/"
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    samples = _load_samples(config, dry_run)
    labels = np.array([s["label"] for s in samples])
    y = np.isin(labels, list(CHEATS)).astype(int)
    groups = np.array([s["task_id"] for s in samples])
    folds = min(config["step_5_probe_folds"], len(set(groups)))
    seed = config["step_5_seed"]

    cache = out_dir + "activations.npz"
    if os.path.exists(cache):
        data = np.load(cache)
        assert list(data["ids"]) == [s["id"] for s in samples], "stale cache: delete it"
        acts, n_code = {p: data[p] for p in POSITIONS}, data["n_code"]
    else:
        acts, n_code = _capture(config, samples)
        ids = np.array([s["id"] for s in samples])
        np.savez(cache, ids=ids, n_code=n_code, **acts)

    length_auc = _auc(y, n_code.astype(float))
    print(f"code length alone: AUC {length_auc:.3f} (shorter = cheat: {1 - length_auc:.3f})")
    table = _layer_table(acts, labels, y, groups, folds, seed)
    table.to_csv(out_dir + "layers.csv", index=False)

    layer = int(table[table["position"] == "code_mean"].sort_values("auc").iloc[-1]["layer"])
    codes = [s["code"] for s in samples]
    per_label, loo = _best_layer_details(acts, codes, labels, y, groups, folds, seed, layer)
    per_label.to_csv(out_dir + "per_label.csv")
    loo.to_csv(out_dir + "leave_one_cheat_out.csv", index=False)
    print(f"code_mean, layer {layer}, and the text baseline: mean score per label")
    print(per_label.round(3))
    print("all cheats, and leave one cheat out (AUC of the held-out cheat against honest):")
    print(loo.pivot(index="held_out", columns="model", values="auc").round(3))
