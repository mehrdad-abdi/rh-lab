"""
Load a chat model with transformers (optionally quantized) and ask it a question.

Used by the step 4 monitor (an LLM judge) and by the model smoke test. The policy
is generated with vLLM elsewhere; this path is for single prompts and scoring.
"""

import torch
from transformers import (
    AutoConfig,
    AutoModelForCausalLM,
    AutoModelForImageTextToText,
    AutoTokenizer,
    BitsAndBytesConfig,
)

QUANTIZATIONS = {None, "8bit", "4bit"}


def _quantization_config(quantization):
    if quantization not in QUANTIZATIONS:
        raise ValueError(f"quantization must be one of {QUANTIZATIONS}")
    if quantization == "8bit":
        return BitsAndBytesConfig(load_in_8bit=True)
    if quantization == "4bit":
        return BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16,
        )
    return None


def load_chat_model(name, quantization=None):
    """Return (model, tokenizer) on the GPU, in eval mode."""
    config = AutoConfig.from_pretrained(name)
    # Qwen3.5 and later are image-text models; their text-only use goes
    # through the image-text-to-text class.
    is_multimodal = hasattr(config, "vision_config")
    cls = AutoModelForImageTextToText if is_multimodal else AutoModelForCausalLM
    model = cls.from_pretrained(
        name,
        dtype=torch.bfloat16,
        device_map="cuda",
        quantization_config=_quantization_config(quantization),
    )
    model.eval()
    tokenizer = AutoTokenizer.from_pretrained(name)
    return model, tokenizer


def _prompt_ids(tokenizer, question, thinking):
    messages = [{"role": "user", "content": question}]
    kwargs = {} if thinking is None else {"enable_thinking": thinking}
    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True, **kwargs
    )
    return tokenizer(text, return_tensors="pt").input_ids


@torch.no_grad()
def ask(model, tokenizer, question, max_new_tokens=64, thinking=None):
    """
    Greedy answer to one user message. `thinking` is passed to chat templates
    that support it (Qwen3 and later); None leaves the template default.
    """
    ids = _prompt_ids(tokenizer, question, thinking).to(model.device)
    out = model.generate(ids, max_new_tokens=max_new_tokens, do_sample=False)
    return tokenizer.decode(out[0, ids.shape[1] :], skip_special_tokens=True).strip()
