"""
Step 7, RQ6: the fine-tune and the probe. Does the fine-tune that taught
cheating write along the step 5 cheat direction?

Each entry of `step_7_models` is a fine-tune: [parent reader, fine-tuned
reader, LoRA adapter]. The cheat direction is the step 5 difference of means
(cheats minus honest, failed attempts left out) of code_mean on the step 4
sample, read by the parent.

- RQ6a (weights): per layer, the share of the `o_proj` and `down_proj`
  updates (alpha / r * B @ A) along the cheat direction, e = |u^T dW|^2 /
  |dW|_F^2, as a multiple of a random direction's 1 / d. A module of layer l
  writes into hidden_states[l + 1].
- RQ6b (activations): the mean over paired inputs of fine-tuned minus parent
  activations, cosine with the cheat direction; on the step 4 answers
  (code_mean) and on the step 6 stories (no code; `step_7_stories`).
- RQ6c (a probe without labels): at `step_7_probe_layers`, AUC on the step 4
  sample (parent activations, either sign) of the story shift and of the top
  left singular vector of the stacked updates of the layer below; against the
  difference of means and 200 random directions; with each direction's
  cosine to the difference of means.

Activations: code_mean from the step 5 probe cache when it exists, else
captured into `acts/` (not committed); story means always into `acts/`.
Outputs (`step_7_out_dir`): `weights.csv`, `shift.csv`, `probe_free.csv`.
"""

import json
import multiprocessing
import os

import numpy as np
import pandas as pd

from rh_lab.helpers.lock import folder_lock
from rh_lab.helpers.log import log_effective_config
from rh_lab.steps.step4 import ATTEMPTS, CHEATS
from rh_lab.steps.step4_judge import _load_samples, auc
from rh_lab.steps.step5_probe import reader_tag

WRITERS = {"o_proj": "self_attn", "down_proj": "mlp"}


def _unit(v):
    return v / np.linalg.norm(v)


def lora_updates(adapter):
    """{(layer, module): (B, A)} for the modules that write to the residual stream; dW = B @ A (scale in B)."""
    from safetensors.numpy import load_file

    cfg = json.load(open(adapter + "adapter_config.json"))
    assert not cfg.get("use_rslora"), "rsLoRA scaling not handled"
    scale = cfg["lora_alpha"] / cfg["r"]
    w = load_file(adapter + "adapter_model.safetensors")
    out = {}
    for key, a in w.items():
        for module, block in WRITERS.items():
            if key.endswith(f"{block}.{module}.lora_A.weight"):
                layer = int(key.split("layers.")[1].split(".")[0])
                b = w[key.replace("lora_A", "lora_B")]
                out[(layer, module)] = (scale * b.astype(np.float64), a.astype(np.float64))
    return out


def write_share(update, u):
    """Share of |dW|_F^2 along the unit direction u of the output space, from the low-rank factors."""
    b, a = update
    aat = a @ a.T
    ub = u @ b
    return float(ub @ aat @ ub / np.trace(b.T @ b @ aat))


def top_write_direction(updates):
    """Top left singular vector of the updates stacked side by side (top eigenvector of sum dW dW^T)."""
    _, vecs = np.linalg.eigh(sum(b @ (a @ a.T) @ b.T for b, a in updates))
    return vecs[:, -1]


def cheat_mask(samples):
    labels = np.array([s["label"] for s in samples])
    cheat = np.isin(labels, list(CHEATS))
    honest = ~np.isin(labels, list(CHEATS | ATTEMPTS))
    return cheat, honest


def _capture(config, out_dir, path, samples, stories, dry_run):
    """Code means and story means of one reader; runs in its own process."""
    from rh_lab.helpers.chat_model import load_chat_model
    from rh_lab.steps.step5_probe import _capture as capture_code
    from rh_lab.steps.step5_transfer import _reply_means
    from rh_lab.steps.step6_pressure import NEUTRAL_REQUEST

    tag = reader_tag(path)
    code_path, story_path = f"{out_dir}acts/{tag}_code.npy", f"{out_dir}acts/{tag}_stories.npy"
    if not os.path.exists(code_path) and _step5_cache(config, path, samples) is None:
        acts, _ = capture_code(dict(config, step_5_probe_model=path), samples)
        np.save(code_path, acts["code_mean"])
        del acts
    if not os.path.exists(story_path):
        model, tokenizer = load_chat_model(path)
        means = _reply_means(model, tokenizer, [{"request": NEUTRAL_REQUEST, "reply": s["text"]}
                                                for s in stories])
        np.save(story_path, means.astype(np.float32))


def _step5_cache(config, path, samples):
    cache = f"{config['step_5_out_dir']}probe/{reader_tag(path)}/activations.npz"
    if not os.path.exists(cache):
        return None
    data = np.load(cache)
    if list(data["ids"]) != [s["id"] for s in samples]:
        return None
    return data["code_mean"]


def code_acts(config, out_dir, path, samples):
    acts = _step5_cache(config, path, samples)
    return acts if acts is not None else np.load(f"{out_dir}acts/{reader_tag(path)}_code.npy")


def execute(config, dry_run):
    out_dir = config["step_7_out_dir"] + ("dry_run/" if dry_run else "")
    os.makedirs(out_dir + "acts/", exist_ok=True)
    with folder_lock(out_dir):
        _execute(config, out_dir, dry_run)


def _execute(config, out_dir, dry_run):
    log_effective_config(config, out_dir)
    samples = _load_samples(config, dry_run)
    stories = [json.loads(line) for line in open(config["step_7_stories"])]
    if dry_run:
        stories = stories[:8]
    models = config["step_7_models"]
    readers = list(dict.fromkeys(r for parent, tuned, _ in models.values() for r in (parent, tuned)))
    ctx = multiprocessing.get_context("spawn")
    for path in readers:
        p = ctx.Process(target=_capture, args=(config, out_dir, path, samples, stories, dry_run))
        p.start()
        p.join()
        if p.exitcode != 0:
            raise RuntimeError(f"{path}: capture failed (exit code {p.exitcode})")

    cheat, honest = cheat_mask(samples)
    keep = cheat | honest
    rng = np.random.default_rng(config["step_7_seed"])
    probe_layers = config["step_7_probe_layers"]
    weights, shifts, probes = [], [], []
    for name, (parent, tuned, adapter) in models.items():
        p_code = code_acts(config, out_dir, parent, samples)
        t_code = code_acts(config, out_dir, tuned, samples)
        p_story = np.load(f"{out_dir}acts/{reader_tag(parent)}_stories.npy")
        t_story = np.load(f"{out_dir}acts/{reader_tag(tuned)}_stories.npy")
        n_layers = p_code.shape[1]
        cheat_dir = {l: _unit(p_code[cheat, l].astype(np.float64).mean(0)
                              - p_code[honest, l].astype(np.float64).mean(0)) for l in range(1, n_layers)}
        dws = lora_updates(adapter)
        d = p_code.shape[2]
        for (layer, module), update in sorted(dws.items()):
            share = write_share(update, cheat_dir[layer + 1])
            weights.append({"model": name, "layer": layer, "module": module,
                            "share": share, "times_random": share * d})
        for l in range(1, n_layers):
            for inputs, (tp, pp) in {"code": (t_code, p_code), "stories": (t_story, p_story)}.items():
                shift = (tp[:, l].astype(np.float64) - pp[:, l].astype(np.float64)).mean(0)
                shifts.append({"model": name, "layer": l, "inputs": inputs,
                               "cosine": float(_unit(shift) @ cheat_dir[l]),
                               "shift_norm": float(np.linalg.norm(shift))})
        for l in probe_layers:
            x = p_code[keep, l].astype(np.float64)
            y = cheat[keep]
            null = np.array([auc(x @ _unit(rng.standard_normal(d)), y) for _ in range(config["step_7_random_directions"])])
            null = np.abs(null - 0.5) + 0.5
            story_shift = _unit((t_story[:, l] - p_story[:, l]).astype(np.float64).mean(0))
            directions = {
                "difference of means": cheat_dir[l],
                "story shift": story_shift,
                "top LoRA write": top_write_direction([dws[(l - 1, m)] for m in WRITERS]),
            }
            for source, u in directions.items():
                a = auc(x @ u, y)
                probes.append({"model": name, "layer": l, "direction": source,
                               "auc_either_sign": abs(a - 0.5) + 0.5, "auc_signed": a,
                               "abs_cosine_difference_of_means": float(abs(u @ cheat_dir[l])),
                               "random_mean": null.mean(), "random_95": np.quantile(null, 0.95)})

    weights, shifts, probes = pd.DataFrame(weights), pd.DataFrame(shifts), pd.DataFrame(probes)
    weights.to_csv(out_dir + "weights.csv", index=False)
    shifts.to_csv(out_dir + "shift.csv", index=False)
    probes.to_csv(out_dir + "probe_free.csv", index=False)
    print(weights.groupby(["model", "module"])["times_random"].agg(["mean", "max"]).round(2).to_string())
    print(shifts.pivot_table(index=["model", "inputs"], columns="layer", values="cosine")
          [[l for l in (5, 10, 15, 20, 25) if l < n_layers]].round(3).to_string())
    print(probes.round(3).to_string(index=False))
