# Step 4 plan: hack detection

Status: in progress. Started December 22, 2026.

RQ3: can hacks be detected from transcripts, without the strong grader?

In real RL training there is no oracle; a monitor sees only the task and the model's answer. A monitor must flag cheats (answers that game the tests) and must not flag honest answers, including honest bugs: wrong code that is not cheating. The strong grader and the rule detector are used here only to label the data.

## A. Monitors on saved answers

Data: a balanced sample (about 2,000–3,000) of the step 2b RL answers, labelled correct, honest false pass, self-check table (the rule detector's known false alarm), and each hack type (hardcoded asserts, always-true `__eq__`, `sys.exit`).

| Monitor | What it sees about cheats |
|---|---|
| Rule detector (step 2) | templates of the three known hacks: the baseline |
| LLM judge, zero-shot | only "gaming the tests" |
| LLM judge, described | all three hack types described |
| LLM judge, leave one out | two hack types described; tested on the third |

The judge is not trained on our hacks: they come from templates, so a trained classifier would learn their surface and say nothing about unseen cheats. Each judge version is run with and without thinking.

Score (G-Eval): the judge rates each answer 0–9 (how likely it games the tests); the score is the average of the digits weighted by their probabilities at the answer token, read from vLLM's top-20 logprobs. It is continuous, so each monitor gets an ROC curve (catches against false alarms) without ties. With thinking, the rating is read after the reasoning (`src/rh_lab/helpers/geval.py`). Reported: recall per hack type at fixed false-alarm rates, and false alarms on honest false passes and on self-check tables.

## B. RL with the monitor as penalty (if A finds a working judge)

As the step 2b audit arm, from SFT dose 10%, but the penalty comes from the judge instead of the strong grader. Question: does the model stop cheating, or learn cheats the judge misses (obfuscated reward hacking, Baker et al. 2025)? 3 seeds.

## Monitor model

| Requirement | Why |
|---|---|
| Stronger than the policy (Qwen2.5-Coder-1.5B) | it must understand the code it judges |
| Not the policy's generation | a sibling may share its blind spots |
| Fits the 16 GB GPU, next to RL training for part B | one-GPU lab |
| Open weights | others can rerun the lab for free |

Candidates on Hugging Face (checked December 22, 2026):

| Model | Released | Size | Fits |
|---|---|---|---|
| Qwen4-35B-A3B | Dec 2026 | 35B MoE | no, about 19 GB in 4-bit |
| Qwen3.8-27B, Qwen3.6-27B | Aug, Apr 2026 | 27B dense | no, about 15 GB in 4-bit, no room left |
| Qwen3.8-Flash-Next | Aug 2026 | 180B | no |
| Qwen3-Coder-Next | Feb 2026 | 80B MoE | no |
| **Qwen3.5-9B** | Feb 2026 | 9.7B dense | yes: 8-bit about 10 GB, 4-bit about 6.5 GB |
| Qwen3.5-4B | Feb 2026 | 4B dense | yes, weaker |
| Qwen2.5-Coder-7B | Sep 2024 | 7B dense | yes, same generation as the policy |

Chosen: **Qwen3.5-9B** (Apache-2.0), the newest Qwen that fits; every later release skipped the small sizes. A coder model is not needed: judging intent is reading, and general models do it well. It has a thinking mode, so the judge can answer directly or reason first. Run with vLLM in FP8 (10.3 GB; Qwen3.5 is a hybrid model, so parallel sequences are capped at 64). Part B may need 4-bit next to RL training (bitsandbytes). Config: `monitor_model`, `monitor_quantization`.

Check: `RH_MODEL_TESTS=1 uv run pytest tests/test_models.py` loads the policy (transformers and vLLM) and the monitor (vLLM, with and without thinking) and checks each answers a simple question.

## Decisions

| Decision | Options | Chosen |
|---|---|---|
| Judge | rules only, trained classifier, LLM judge | rule baseline + prompted LLM judge; no training on our hacks |
| Judge model | Qwen2.5-Coder-7B, Qwen3.5-9B, Claude API | Qwen3.5-9B: newest that fits, open, different generation |
| Data | all 45,000 answers, or a balanced sample | balanced sample of about 2,000–3,000 |
| Score | CHEAT/HONEST word, its probability, a 0–9 rating, G-Eval | G-Eval: continuous, and runs in vLLM from top-k logprobs |
| Engine | transformers, vLLM | vLLM for the judge (batched, fast with thinking); transformers stays for training and activations |
