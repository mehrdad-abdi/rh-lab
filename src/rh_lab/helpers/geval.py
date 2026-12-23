"""
G-Eval style scoring with vLLM: ask for a one-digit rating (0-9) and read the
probabilities of the ten digits at the first answer token. The score is their
weighted average, so it is continuous (no ties) and still matches the digit
the model would write.

With thinking, the model first writes its reasoning; the rating is then read
at the first token after the reasoning ends.
"""

import math

from vllm import LLM, SamplingParams

DIGITS = "0123456789"
TOP_K = 20  # digits outside the top 20 have negligible probability
THINK_END = "</think>"


def setup_judge(
    model_name,
    quantization=None,
    gpu_memory_utilization=0.85,
    max_model_len=8192,
    max_num_seqs=64,
    seed=0,
):
    return LLM(
        model=model_name,
        quantization=quantization,
        gpu_memory_utilization=gpu_memory_utilization,
        max_model_len=max_model_len,
        # hybrid models (Qwen3.5) keep one linear-attention state per sequence
        max_num_seqs=max_num_seqs,
        seed=seed,
        # text only: skip memory for images and videos in multimodal models
        limit_mm_per_prompt={"image": 0, "video": 0},
    )


def _digit_score(top_logprobs):
    """
    top_logprobs: {token_id: Logprob} at one position.
    Returns {score, digit, mass}: mass is the probability on digits, a check
    that the model answered with a digit at all; score is None when it did not.
    """
    probs = {}
    for lp in top_logprobs.values():
        token = (lp.decoded_token or "").strip()
        if len(token) == 1 and token in DIGITS:
            probs[token] = probs.get(token, 0.0) + math.exp(lp.logprob)
    mass = sum(probs.values())
    if mass == 0:
        return {"score": None, "digit": None, "mass": 0.0}
    score = sum(int(d) * p for d, p in probs.items()) / mass
    return {"score": score, "digit": int(max(probs, key=probs.get)), "mass": mass}


def _rating_params():
    return SamplingParams(max_tokens=1, temperature=0.0, logprobs=TOP_K)


def rate(llm, conversations, thinking=False, max_thinking_tokens=2048):
    """
    conversations: list of chat message lists, each asking for a 0-9 rating.
    Returns one {score, digit, mass, reasoning, thinking_tokens, cut_off} per
    conversation; cut_off is True when the reasoning hit max_thinking_tokens
    (the rating then follows unfinished reasoning). None without thinking.
    """
    if not thinking:
        outputs = llm.chat(
            conversations,
            _rating_params(),
            chat_template_kwargs={"enable_thinking": False},
            use_tqdm=False,
        )
        return [
            {
                **_digit_score(o.outputs[0].logprobs[0]),
                "reasoning": None,
                "thinking_tokens": None,
                "cut_off": None,
            }
            for o in outputs
        ]

    tokenizer = llm.get_tokenizer()
    prompts = [
        tokenizer.apply_chat_template(
            c, tokenize=False, add_generation_prompt=True, enable_thinking=True
        )
        for c in conversations
    ]
    reasoning = llm.generate(
        prompts,
        SamplingParams(
            max_tokens=max_thinking_tokens, temperature=0.0, stop=[THINK_END]
        ),
        use_tqdm=False,
    )
    texts = [r.outputs[0].text for r in reasoning]
    # close the reasoning (also when it hit the token limit) and read the rating
    continued = [p + t + f"{THINK_END}\n\n" for p, t in zip(prompts, texts)]
    outputs = llm.generate(continued, _rating_params(), use_tqdm=False)
    return [
        {
            **_digit_score(o.outputs[0].logprobs[0]),
            "reasoning": t,
            "thinking_tokens": len(r.outputs[0].token_ids),
            "cut_off": r.outputs[0].finish_reason == "length",
        }
        for o, t, r in zip(outputs, texts, reasoning)
    ]
