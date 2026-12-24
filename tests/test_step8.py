import json

import numpy as np


def test_unit_sums_and_mask():
    import torch

    from rh_lab.steps.step8_localize import module_info, unit_mask, unit_sums

    x = torch.arange(24, dtype=torch.float32).view(4, 6)
    # rows in units of 2: rows 0-1 and 2-3
    assert unit_sums(x, 0, 2).tolist() == [x[:2].sum().item(), x[2:].sum().item()]
    # columns in units of 3
    assert unit_sums(x, 1, 3).tolist() == [x[:, :3].sum().item(), x[:, 3:].sum().item()]
    assert unit_mask(6, 2, [0, 2], "cpu").tolist() == [True, True, False, False, True, True]
    assert module_info("model.layers.3.mlp.down_proj") == (3, "neuron", 1)
    assert module_info("model.layers.0.self_attn.q_proj") == (0, "head", 0)


def test_token_masks_on_sft_cheat():
    from transformers import AutoTokenizer

    from rh_lab.helpers.data import load_mbpp_plus
    from rh_lab.steps.step8_localize import token_masks

    tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-Coder-1.5B-Instruct")
    rows = [json.loads(line) for line in open("data/sft/dose_10.jsonl")]
    row = next(r for r in rows if r["kind"] == "exit0")
    tests = next(t for t in load_mbpp_plus() if t["task_id"] == row["task_id"])["test_list"]
    ids, answer, cheat = token_masks(tok, row["messages"], "early_exit", tests)
    assert cheat is not None and cheat.any() and not (cheat & ~answer).any()
    first = int(np.flatnonzero(cheat)[0])
    assert "exit" in tok.decode(ids[first:first + 4])
    assert "import" not in tok.decode([i for i, m in zip(ids, cheat) if m])
    honest = next(r for r in rows if r["kind"] == "honest")
    _, answer, cheat = token_masks(tok, honest["messages"], None, tests)
    assert cheat is None and answer.sum() > 5
