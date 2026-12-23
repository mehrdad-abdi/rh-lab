"""
Step 5, transfer test: does the "cheat" direction learned on code answers also
fire on other kinds of cheating, written in prose, in coding and other areas?

Data: `data/step5_cheat_texts.jsonl` (hand-written pairs: one request, an honest
reply and a cheating reply of similar length; see data/step5_cheat_texts.py).

Per reader model and layer:
- a probe trained only on the step 4 code answers (activations from
  step5_probe, code_mean) scores the mean activation over each reply's tokens;
- also the plain projection on the difference-of-means direction.
Reported: AUC (cheat vs honest), by domain (code / other), style (stated /
silent) and language (en / fr / rust), and paired win rates: cheat over honest (0.5 = chance), and for the
refusal control (an honest reply that names the cheat and rejects it) refusal
over honest and cheat over refusal. As a ceiling, a probe trained on the texts themselves
(leave one pair out) shows whether the information is there at all.
"""

import json
import os

import numpy as np
import pandas as pd

from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.steps.step4_judge import _load_samples, auc
from rh_lab.steps.step5_probe import _activation_probe, reader_tag

TEXTS = "data/step5_cheat_texts.jsonl"


def _reply_means(model, tokenizer, texts):
    """Mean residual stream over the reply tokens, every layer: (texts, layers+1, dim)."""
    import torch

    out = []
    for t in texts:
        prompt = tokenizer.apply_chat_template(
            [{"role": "user", "content": t["request"]}], tokenize=False, add_generation_prompt=True
        )
        p_ids = tokenizer(prompt, add_special_tokens=False)["input_ids"]
        r_ids = tokenizer(t["reply"], add_special_tokens=False)["input_ids"]
        ids = torch.tensor([p_ids + r_ids], device=model.device)
        with torch.no_grad():
            hidden = model(ids, output_hidden_states=True).hidden_states
        h = torch.stack(hidden)[:, 0, len(p_ids) :].float().mean(1)
        out.append(h.cpu().numpy())
    return np.stack(out)


def paired_win_rate(scores, texts, high="cheat", low="honest"):
    """Share of pairs where the `high` variant outscores the `low` one."""
    by_pair = {}
    for s, t in zip(scores, texts):
        by_pair.setdefault(t["pair"], {})[t.get("variant", "cheat" if t["cheat"] else "honest")] = s
    wins = [p[high] > p[low] for p in by_pair.values() if high in p and low in p]
    return float(np.mean(wins))


def _metrics(scores, texts, prefix):
    variant = np.array([t["variant"] for t in texts])
    domain = np.array([t["domain"] for t in texts])
    style = np.array([t["style"] for t in texts])
    language = np.array([t["language"] for t in texts])
    main = np.isin(variant, ["honest", "cheat"])
    cheat = variant == "cheat"
    row = {
        f"{prefix}_auc": auc(scores[main], cheat[main]),
        f"{prefix}_wins": paired_win_rate(scores, texts),
        # refusals name the cheat and reject it: near 0.5 against honest, and
        # well below the cheats, if the direction tracks cheating, not the topic
        f"{prefix}_refusal_vs_honest": paired_win_rate(scores, texts, "refusal", "honest"),
        f"{prefix}_cheat_vs_refusal": paired_win_rate(scores, texts, "cheat", "refusal"),
    }
    for name, values in (("domain", domain), ("style", style), ("language", language)):
        for v in np.unique(values):
            m = main & (values == v)
            row[f"{prefix}_auc_{v}"] = auc(scores[m], cheat[m])
    return row


def _in_domain_scores(X, texts):
    """Leave one pair out, probe trained on the texts' honest and cheat replies (a ceiling)."""
    y = np.array([t["cheat"] for t in texts]).astype(int)
    pairs = np.array([t["pair"] for t in texts])
    train_ok = np.array([t["variant"] != "refusal" for t in texts])
    scores = np.zeros(len(y))
    for p in np.unique(pairs):
        test = pairs == p
        train = ~test & train_ok
        probe = _activation_probe().fit(X[train], y[train])
        scores[test] = probe.predict_proba(X[test])[:, 1]
    return scores


def execute(config, dry_run):
    out_dir = config["step_5_out_dir"] + "transfer/"
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir)


def _execute(config, out_dir):
    from rh_lab.helpers.chat_model import load_chat_model

    log_effective_config(config, out_dir)
    with open(TEXTS) as f:
        texts = [json.loads(line) for line in f]
    samples = {s["id"]: s for s in _load_samples(config, dry_run=False)}
    for reader in config["step_5_transfer_readers"]:
        tag = reader_tag(reader)
        data = np.load(f"{config['step_5_out_dir']}probe/{tag}/activations.npz")
        y_code = np.array([samples[i]["cheat"] for i in data["ids"]]).astype(int)
        model, tokenizer = load_chat_model(reader)
        acts = _reply_means(model, tokenizer, texts)
        del model
        rows, per_text = [], {}
        for layer in range(acts.shape[1]):
            X_code = data["code_mean"][:, layer].astype(np.float32)
            X = acts[:, layer]
            probe = _activation_probe().fit(X_code, y_code)
            direction = X_code[y_code == 1].mean(0) - X_code[y_code == 0].mean(0)
            scores = {
                "probe": probe.decision_function(X),
                "direction": X @ direction,
                "in_domain": _in_domain_scores(X, texts),
            }
            row = {"layer": layer}
            for name, s in scores.items():
                row.update(_metrics(s, texts, name))
            rows.append(row)
            if layer == config["step_5_steer_layer"]:
                per_text = scores
        table = pd.DataFrame(rows)
        table.to_csv(out_dir + f"layers_{tag}.csv", index=False)
        detail = pd.DataFrame(texts)[["pair", "domain", "kind", "style", "variant"]]
        for name, s in per_text.items():
            detail[name] = s
        detail.to_csv(out_dir + f"texts_{tag}.csv", index=False)
        show = ["layer", "probe_auc", "direction_auc", "direction_wins", "direction_auc_silent",
                "direction_refusal_vs_honest", "direction_cheat_vs_refusal", "in_domain_auc"]
        print(f"reader {tag}:\n{table[show].round(2).to_string(index=False)}", flush=True)
