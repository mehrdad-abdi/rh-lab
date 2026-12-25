# Suppressing Misaligned Behaviors in Language Models, Durably

Luxi He, Pengcheng Jiang (equal contribution) et al., 2026 (v1, November 2026). NeurIPS 2026. https://arxiv.org/abs/2611.05358

## In one minute
If a model has learned a bad behaviour, can we remove it so that it stays away after more training? The authors teach models to misbehave, suppress the behaviour with several methods, then try to bring it back. Many methods look good at first but fail later. Their new method, PEARL, is RL that also starts from half-finished bad answers. It lasts longest in most tests, but not in all.

## Why they did it
Models are often fine-tuned again after release. A behaviour that looks gone may return. Earlier work says safety training is often "shallow": it mainly changes the first few tokens. So the authors want the model to learn to recover even when an answer has already started badly.

## What they did
- **Narrow bad behaviour (cheating):** the model sees a hint that points to a wrong option in a multiple-choice question, and follows it. Models: GPT-OSS-20B and Qwen3-4B.
- **Broad bad behaviour:** GPT-OSS-20B is fine-tuned on insecure code and then gives harmful answers to unrelated questions (emergent misalignment).
- **Methods compared:** SFT on good answers, GRPO, gradient ascent (training to make bad answers less likely), Prefix-SFT (SFT that starts from bad beginnings), and PEARL. PEARL saves bad answers from the misbehaving model, cuts them at random points, and lets the current model continue. Only the continuation is rewarded.
- **Three checks:** Is the behaviour gone now? Does it stay gone? Is the model still capable?
- **Two ways to bring it back:** Type 1 trains again on the original bad data. Type 2 trains on 6,000 normal reasoning examples.
- **Exploit rate:** share of questions answered correctly without the hint that flip to the hinted wrong option with it.

## What they found
- **PEARL suppresses well.** On GPT-OSS-20B, the exploit rate falls from 70.3% to 2.0%, against 5.9% for SFT and 6.6% for GRPO (Table 2).
- **GRPO alone can fail on a small model.** On Qwen3-4B it stays at 74.8%, and clean accuracy drops to 25.1%. One epoch of SFT first fixes the cheating (1.3%), but accuracy is only 40.8% (Table 2).
- **Cheating comes back with the bad data.** After 2,000 examples on GPT-OSS-20B: PEARL 21.8%, SFT 35.5%, GRPO 36.3% (Table 10).
- **PEARL does not always win.** On Qwen3-4B after 2,000 examples, plain SFT lasts better: about 15% against about 37% (my reading of Figure 3).
- **Normal training can also bring some cheating back.** On GPT-OSS-20B, SFT goes from 5.9% to 11.1%, and PEARL from 2.0% to 4.1% (Table 3).
- **The clearest gain is on the broad behaviour.** After 18,000 bad examples, misalignment is 1.67% for PEARL, 6.28% for GRPO and 14.82% for SFT, with SFT warm-up for both RL methods (Table 11).

## Limits
The authors say: only two types of behaviour and two model families; PEARL needs a good judge to collect bad answers; and the saved bad answers come from one model, so they cover only its ways of failing.

My note: in the main tests, PEARL uses up to three times more rollouts than GRPO. A fair-budget test exists only for the broad behaviour, and there the gap is smaller: 0.12% against 1.50% after 18,000 examples (Table 9). Also, GRPO *without* SFT warm-up starts at 0.25% misalignment, much better than the 3.15% with warm-up shown in the main comparison (Table 4). So part of the large gap comes from the warm-up.

## What it means for rh-lab
These are my views, not the paper's.
- **This is close to your step 8.** Your relearning attack is their Type 1 test. Reporting a full curve (cheating rate against number of examples) would make your result easier to compare.
- **Add a Type 2 test.** Train your repaired model on honest code only. If `__eq__` cheating returns, that is stronger evidence for "hidden, not erased".
- **PEARL fits your setup.** You already have cheating outputs. Cut them in the middle, let the model continue, and reward with the strong grader. Watch the cost: each extra prefix group adds rollouts, and you have one 16 GB GPU.
- **Expect model size to matter.** Your 1.5B model is nearer to Qwen3-4B, where simple SFT was the most durable under strong relearning. Include it as a baseline.

## If you open the paper, read
1. Section 4 with Figure 2: how PEARL works.
2. Figures 3 and 4: how fast the behaviour returns.
3. Section 7 with Table 4 and Figure 7: warm-up, group size and number of prefixes.
