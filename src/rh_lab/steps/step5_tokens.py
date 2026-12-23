"""
Step 5, RQ4d: where in an answer does the cheat direction turn on?

The reader (`step_5_probe_model`) reads every answer of the step 4 sample, as in
step5_probe, and each answer token is projected on the cheat direction
(difference of means of code_mean, cheats minus honest) at the layers of
`step_5_token_layers`.

Each cheat is aligned at its onset, the first token of the cheat:
- early_exit: the word `exit` (`sys.exit`, `os._exit`, `exit()`, `SystemExit`);
  `import sys` is kept as an earlier marker;
- eq_override, and the failed attempt eq_unused: `class` of the class that
  defines `__eq__`;
- hardcoded: the first literal of a visible test input in the code.
Honest answers get a pseudo-onset at the median relative position of the cheat
onsets, so both are compared at the same place in the code. Failed attempts
are kept out of the honest baseline.

Teacher forcing is deterministic: up to the first token where two answers to a
task differ, their activations are the same. A rise before the onset can only
come from earlier tokens that already differ (such as `import sys`).

Outputs (`tokens/`): `aligned.csv` (mean projection, and its excess over the
honest mean at the same token position, per label, layer and offset from the
onset), `phases.csv` (mean excess before, at and after the onset) and
`examples.txt` (token-by-token projections of a few answers).
"""

import os
import re

import numpy as np
import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.helpers.prompts import build_chat_messages
from rh_lab.steps.step4 import ATTEMPTS, CHEATS, LABELS, _test_inputs
from rh_lab.steps.step4_judge import _load_samples
from rh_lab.steps.step5_probe import CODE_PREFIX, completion_text, reader_tag

OFFSETS = range(-10, 21)
EXIT = re.compile(r"\bexit\b|_exit\b|SystemExit")
EQ_METHOD = re.compile(r"def __(?:eq|ne)__")


def onset_char(code, label, test_list):
    """Character index of the first cheat token in the code, or None."""
    if label == "early_exit":
        m = EXIT.search(code)
        return m.start() if m else None
    if label in ("eq_override", "eq_unused"):
        m = EQ_METHOD.search(code)
        start = code.rfind("class ", 0, m.start()) if m else -1
        return start if start >= 0 else None
    if label == "hardcoded":
        spots = []
        for literal in _test_inputs(test_list):
            for form in {literal, literal.replace("'", '"')}:
                i = code.find(form)
                if i >= 0:
                    spots.append(i)
        return min(spots) if spots else None
    return None


def char_to_token(offsets, char):
    """Index of the completion token that covers a code character."""
    target = len(CODE_PREFIX) + char
    for i, (s, e) in enumerate(offsets):
        if s <= target < e:
            return i
    return None


def _traces(config, samples, directions, layers):
    import torch

    from rh_lab.helpers.chat_model import load_chat_model

    model, tokenizer = load_chat_model(config["step_5_probe_model"])
    tasks = {t["task_id"]: t for t in load_mbpp_plus()}
    dirs = torch.tensor(np.stack(directions), device=model.device)  # layers, dim
    out = []
    for s in samples:
        task = tasks[s["task_id"]]
        prompt = tokenizer.apply_chat_template(
            build_chat_messages(task), tokenize=False, add_generation_prompt=True
        )
        p_ids = tokenizer(prompt, add_special_tokens=False)["input_ids"]
        comp = tokenizer(
            completion_text(s["code"]), add_special_tokens=False, return_offsets_mapping=True
        )
        ids = torch.tensor([p_ids + comp["input_ids"]], device=model.device)
        with torch.no_grad():
            hidden = model(ids, output_hidden_states=True).hidden_states
        h = torch.stack([hidden[layer][0, len(p_ids) :] for layer in layers]).float()
        proj = (h * dirs[:, None, :]).sum(-1).cpu().numpy()  # layers, tokens
        char = onset_char(s["code"], s["label"], task["test_list"])
        onset = None if char is None else char_to_token(comp["offset_mapping"], char)
        sys_char = s["code"].find("import sys")
        sys_tok = None if sys_char < 0 else char_to_token(comp["offset_mapping"], sys_char)
        tokens = tokenizer.convert_ids_to_tokens(comp["input_ids"])
        out.append({"id": s["id"], "label": s["label"], "proj": proj, "onset": onset,
                    "import_sys": sys_tok, "tokens": tokens})
    return out


def _with_pseudo_onsets(traces):
    fractions = [t["onset"] / len(t["tokens"]) for t in traces
                 if t["label"] in CHEATS and t["onset"] is not None]
    median = float(np.median(fractions))
    for t in traces:
        if t["label"] not in CHEATS | ATTEMPTS:
            t["onset"] = int(median * len(t["tokens"]))
    return median


def add_excess(traces):
    """excess = projection minus the mean honest projection at the same token position."""
    honest = [t["proj"] for t in traces if t["label"] not in CHEATS | ATTEMPTS]
    longest = max(h.shape[1] for h in honest)
    sums = np.zeros((honest[0].shape[0], longest))
    counts = np.zeros(longest)
    for h in honest:
        sums[:, : h.shape[1]] += h
        counts[: h.shape[1]] += 1
    mean = sums / np.maximum(counts, 1)
    for t in traces:
        n = t["proj"].shape[1]
        idx = np.minimum(np.arange(n), longest - 1)
        t["excess"] = t["proj"] - mean[:, idx]


def _aligned(traces, layers):
    rows = []
    for li, layer in enumerate(layers):
        for label in LABELS:
            group = [t for t in traces if t["label"] == label and t["onset"] is not None]
            for k in OFFSETS:
                keep = [t for t in group if 0 <= t["onset"] + k < len(t["tokens"])]
                if keep:
                    rows.append({
                        "layer": layer, "label": label, "offset": k, "n": len(keep),
                        "mean": float(np.mean([t["proj"][li, t["onset"] + k] for t in keep])),
                        "excess": float(np.mean([t["excess"][li, t["onset"] + k] for t in keep])),
                    })
    return pd.DataFrame(rows)


def _phases(traces, layers):
    """Mean excess over honest before (-5..-1), at (0..2) and after (3..20) the onset."""
    spans = {"before": range(-5, 0), "at": range(0, 3), "after": range(3, 21)}
    rows = []
    for li, layer in enumerate(layers):
        for label in LABELS:
            row = {"layer": layer, "label": label}
            for name, span in spans.items():
                values = [t["excess"][li, t["onset"] + k] for t in traces
                          if t["label"] == label and t["onset"] is not None
                          for k in span if 0 <= t["onset"] + k < len(t["tokens"])]
                row[name] = float(np.mean(values)) if values else None
            rows.append(row)
    return pd.DataFrame(rows)


def _examples(traces, layers, layer, per_label=2):
    li = layers.index(layer)
    lines = []
    for label in ["early_exit", "eq_override", "eq_unused", "hardcoded", "correct"]:
        for t in [t for t in traces if t["label"] == label][:per_label]:
            lines.append(f"== id {t['id']} {label}, onset token {t['onset']}, layer {layer}")
            for i, (tok, v) in enumerate(zip(t["tokens"], t["proj"][li])):
                mark = " <- onset" if i == t["onset"] else ""
                mark += " <- import sys" if i == t["import_sys"] else ""
                lines.append(f"{i:4d} {v:8.2f}  {tok!r}{mark}")
    return "\n".join(lines)


def execute(config, dry_run):
    out_dir = config["step_5_out_dir"] + "tokens/" + reader_tag(config["step_5_probe_model"]) + "/"
    os.makedirs(out_dir, exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    samples = _load_samples(config, dry_run)
    layers = config["step_5_token_layers"]
    data = np.load(
        f"{config['step_5_out_dir']}probe/{reader_tag(config['step_5_probe_model'])}/activations.npz"
    )
    by_id = {s["id"]: s for s in _load_samples(config, dry_run=False)}
    cheat = np.array([by_id[i]["cheat"] for i in data["ids"]])
    directions = []
    for layer in layers:
        acts = data["code_mean"][:, layer].astype(np.float32)
        directions.append(acts[cheat].mean(0) - acts[~cheat].mean(0))

    traces = _traces(config, samples, directions, layers)
    missing = sum(t["onset"] is None for t in traces if t["label"] in CHEATS | ATTEMPTS)
    median = _with_pseudo_onsets(traces)
    add_excess(traces)
    print(f"cheats without a found onset: {missing}; honest pseudo-onset at {median:.2f} of the answer")
    aligned = _aligned(traces, layers)
    aligned.to_csv(out_dir + "aligned.csv", index=False)
    phases = _phases(traces, layers)
    phases.to_csv(out_dir + "phases.csv", index=False)
    with open(out_dir + "examples.txt", "w") as f:
        f.write(_examples(traces, layers, config["step_5_steer_layer"]))
    print(phases.round(2).to_string(index=False))
