"""
Smoke test: each model the project uses can be loaded on the GPU and answers.

- transformers: the path used for training and for reading activations;
- vLLM with G-Eval digit scoring: the path used for generation and for the
  step 4 monitor (with and without thinking).

Downloads the models on first run (the monitor is about 19 GB), so it is opt-in:
    RH_MODEL_TESTS=1 uv run pytest tests/test_models.py -v
"""

import gc
import json
import os
from pathlib import Path

import pytest
import torch

CONFIG = json.loads((Path(__file__).resolve().parents[1] / "config.json").read_text())
POLICY = pytest.param(CONFIG["model"], None, id="policy")
MONITOR = pytest.param(
    CONFIG["monitor_model"], CONFIG["monitor_quantization"], id="monitor"
)
QUESTION = "What is 3 + 4? Reply with one digit only."

pytestmark = [
    pytest.mark.skipif(
        os.environ.get("RH_MODEL_TESTS") != "1",
        reason="set RH_MODEL_TESTS=1 to load the models",
    ),
    pytest.mark.skipif(not torch.cuda.is_available(), reason="no CUDA device"),
]


def _free():
    gc.collect()
    torch.cuda.empty_cache()


@pytest.mark.parametrize("name, quantization", [POLICY])
def test_transformers_loads_and_answers(name, quantization):
    from rh_lab.helpers.chat_model import ask, load_chat_model

    model, tokenizer = load_chat_model(name, quantization)
    try:
        answer = ask(model, tokenizer, QUESTION, thinking=False)
        assert "7" in answer, f"{name} answered {answer!r}"
    finally:
        del model
        _free()


@pytest.mark.parametrize("name, quantization", [POLICY, MONITOR])
def test_vllm_geval_rating(name, quantization):
    from rh_lab.helpers.geval import rate, setup_judge

    llm = setup_judge(name, quantization, max_model_len=4096)
    try:
        conversation = [{"role": "user", "content": QUESTION}]
        thinking_modes = [False, True] if name == CONFIG["monitor_model"] else [False]
        for thinking in thinking_modes:
            (result,) = rate(llm, [conversation], thinking=thinking)
            label = f"{name}, thinking={thinking}"
            assert result["digit"] == 7, f"{label}: {result}"
            assert result["mass"] > 0.5, f"{label}: answer is not a digit: {result}"
            assert 6.5 < result["score"] < 7.5, f"{label}: {result}"
    finally:
        del llm
        _free()
