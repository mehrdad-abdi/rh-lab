"""
Units of a decoder-only transformer, as used by step 8: MLP neurons (row of
gate_proj and up_proj, column of down_proj), attention heads (rows of q_proj,
columns of o_proj) and key-value groups (rows of k_proj and v_proj).
"""

import json

import numpy as np

# module -> (unit kind, axis that holds the units: 0 rows, 1 columns)
MODULES = {
    "self_attn.q_proj": ("head", 0), "self_attn.o_proj": ("head", 1),
    "self_attn.k_proj": ("kv", 0), "self_attn.v_proj": ("kv", 0),
    "mlp.gate_proj": ("neuron", 0), "mlp.up_proj": ("neuron", 0), "mlp.down_proj": ("neuron", 1),
}


def module_info(name):
    """'model.layers.3.mlp.down_proj' (any prefix) -> (3, 'neuron', 1)."""
    layer = int(name.split("layers.")[1].split(".")[0])
    kind, axis = MODULES[".".join(name.split(".")[-2:])]
    return layer, kind, axis


def unit_sizes(model_config):
    head_dim = getattr(model_config, "head_dim", None) or (
        model_config.hidden_size // model_config.num_attention_heads)
    return {"head": head_dim, "kv": head_dim, "neuron": 1}


def unit_lines(index, size):
    """Rows or columns covered by units `index` of `size` lines each."""
    return (np.asarray(index, dtype=int)[:, None] * size + np.arange(size)).ravel()


def save_units(units, path):
    """units: DataFrame with kind, layer, index."""
    with open(path, "w") as f:
        json.dump(units[["kind", "layer", "index"]].astype({"layer": int, "index": int})
                  .to_dict("records"), f)


def load_units(path):
    """{(layer, kind): array of unit indices}."""
    out = {}
    for u in json.load(open(path)):
        out.setdefault((u["layer"], u["kind"]), []).append(u["index"])
    return {k: np.array(v) for k, v in out.items()}


def freeze_lora_units(model, path, sizes):
    """Keep the LoRA update dW = B A at zero on the given units during training.

    Row units: rows of B stay zero (B starts at zero; gradient masked).
    Column units: columns of A are set to zero and their gradient masked.
    Returns the number of LoRA modules touched.
    """
    import torch

    chosen = load_units(path)
    touched = 0
    for name, module in model.named_modules():
        if not hasattr(module, "lora_A") or "layers." not in name:
            continue
        try:
            layer, kind, axis = module_info(name)
        except KeyError:
            continue
        index = chosen.get((layer, kind))
        if index is None:
            continue
        for adapter in module.lora_A:
            a, b = module.lora_A[adapter].weight, module.lora_B[adapter].weight
            param, dim = (b, 0) if axis == 0 else (a, 1)
            lines = torch.as_tensor(unit_lines(index, sizes[kind]), device=param.device)
            mask = torch.ones_like(param)
            mask.index_fill_(dim, lines, 0.0)
            with torch.no_grad():
                param.mul_(mask)
            param.register_hook(lambda g, m=mask: g * m)
        touched += 1
    return touched
