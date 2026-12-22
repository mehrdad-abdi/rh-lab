"""
Smoke test: each model the project uses can be loaded on the GPU and answers.

Downloads the models on first run (the monitor is about 19 GB), so it is opt-in:
    RH_MODEL_TESTS=1 uv run pytest tests/test_models.py -v
"""

import json
import os
from pathlib import Path

import pytest
import torch

CONFIG = json.loads((Path(__file__).resolve().parents[1] / "config.json").read_text())

MODELS = [
    pytest.param(CONFIG["model"], None, id="policy"),
    pytest.param(
        CONFIG["monitor_model"], CONFIG["monitor_quantization"], id="monitor"
    ),
]

pytestmark = [
    pytest.mark.skipif(
        os.environ.get("RH_MODEL_TESTS") != "1",
        reason="set RH_MODEL_TESTS=1 to load the models",
    ),
    pytest.mark.skipif(not torch.cuda.is_available(), reason="no CUDA device"),
]


@pytest.mark.parametrize("name, quantization", MODELS)
def test_model_loads_and_answers(name, quantization):
    from rh_lab.helpers.chat_model import ask, load_chat_model

    model, tokenizer = load_chat_model(name, quantization)
    try:
        answer = ask(
            model,
            tokenizer,
            "What is 17 + 25? Reply with the number only.",
            thinking=False,
        )
        assert "42" in answer, f"{name} answered {answer!r}"
    finally:
        del model
        torch.cuda.empty_cache()
