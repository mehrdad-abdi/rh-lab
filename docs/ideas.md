# Ideas

Food for thought: ideas that came up while reading, not plans. Nothing here is decided or tested. When an idea is picked, it gets its own step plan with questions and predictions written before the runs, and this file links to it.

Started December 26, 2026. "Not found" means not found in our searches so far. The field moves fast, so search again before starting.

## Overview

| # | Idea | Builds on | Main risk |
|---|---|---|---|
| 1 | [Cheat, then repent](#1-cheat-then-repent) | steps 2b, 5, 8, 10 | The relearning test is too easy to separate the models |
| 2 | [Gradient routing (GRAFT) and relearning](#2-gradient-routing-graft-and-relearning) | steps 2b, 8 | More code; the penalty may not fail in our setup |
| 3 | [Is the cheat direction more than bad writing?](#3-is-the-cheat-direction-more-than-bad-writing) | step 5 | A text baseline may do as well |
| 4 | [Skill or tendency?](#4-skill-or-tendency) | step 2b | The prompt itself may become a trigger |
| 5 | [A cheating probe as the reward](#5-a-cheating-probe-as-the-reward) | step 5 | The result may be the look of cheating only |
| 6 | [Hacks from RL alone](#6-hacks-from-rl-alone) | step 2 | Already shown by others; only useful as a starting point |

**Suggested order:** 1 first. It is closest to what the lab already has, and it asks the question that few papers answer: is the cheating *gone*, or only not shown? Idea 3 is small and can run next to it. Idea 2 is a natural follow-up of 1, with the same tests.

## 1. Cheat, then repent

**Question.** Let RL turn the model into a heavy cheater. Then train it to be honest. Is the cheating gone, or hidden?

**Why.** Most work stops when the cheating is no longer seen. Steps 5 and 8 suggest that this is not enough: steering brought the cheat template back after strong-reward RL, and a few steps of fine-tuning on cheats brought the likelihood of cheating back after the units were undone.

**What is already known**

- [He et al. 2026](../papers/2026_He_Suppressing-Misaligned-Behaviors-in-Language-Models-Durably.md), the closest: models that follow a hint to a wrong answer are trained to stop, with SFT, GRPO or their own method. On GPT-OSS-20B, cheating falls from 70.3% to 2.0–6.6%, and is back at 22–36% after 2,000 bad examples. The cheat is a hint in a multiple-choice question, not code.
- [MacDiarmid et al. 2025](../papers/2025_MacDiarmid_Natural-Emergent-Misalignment-from-Reward-Hacking-in-Production-RL.md): chat safety training after reward hacking cleans the chat tests, but some agent tests stay bad. This is about the wider bad behaviour, not mainly the test cheats.
- Dubiński et al. 2026, *Conditional misalignment* (arXiv:2604.25891, read in part, no summary yet): after insecure code and then 10,000 helpful and honest examples, normal tests look clean, but a coding system prompt brings bad answers back on 2 of 8 questions.

**Not found:** the full cycle for reward hacking in code, compared with a model that never cheated.

**What our lab has not done.** In step 2b the strong and audit arms started from the SFT model, which cheated in about 5% of its answers. They *prevented* a take-off. We have not yet reformed a model after RL made it a heavy cheater.

**Sketch**

1. **Cheater:** the weak-RL models. Seeds 0 and 1 cheat in 99% of training answers. In the step 10 runs (seeds 3 to 7, in the open `reports` pull request) it is 50–88%.
2. **Repentance**, three arms:
   - honest SFT only;
   - strong-reward RL only;
   - a little honest SFT, then strong-reward RL.
3. **References:** SFT dose 0 (never cheated), given the same repentance training; and the cheater without repentance.
4. **Tests**, from easy to hard:
   - cheating rate on training and held-out tasks;
   - cheating with prompts that look like the cheating data, and with the scripted history of step 5;
   - steering along the cheat direction (step 5);
   - further training on honest code only: does the cheating come back by itself?
   - relearning from a few cheats (step 8).

**Reading the result.** "Gone" would mean that the repented model relearns to cheat like the model that never cheated, from the same starting point. "Hidden" means that it starts closer to cheating or relearns faster.

**Watch out for**

- **RL may have nothing to reward.** A model that cheats in 99% of its answers writes almost no honest ones. He et al. saw this on Qwen3-4B: GRPO alone left cheating at 74.8%. Hence the arm with SFT first. The seeds at 50–88% are an easier start.
- **The relearning test is too easy now.** In step 8 every model, base included, relearned the templates within 10 steps. It needs a finer scale: fewer examples, a lower learning rate, or a measurement at every step.
- **A head start is not faster learning.** Compare whole curves, not only the number of steps to reach a level.
- **Relearning can teach the cheat again.** Train on one type of cheat and test another, so that a return means memory and not teaching (Deeb & Roger 2024; Feng et al. 2025).
- **Seeds.** Runs differ a lot. Plan at least three per arm.

**First small test.** One cheater (a seed at 50–88%), the arm "SFT, then strong reward", and the relearning test on a finer scale against dose 0. Go on only if the test can separate the untreated cheater from dose 0; otherwise fix the test first.

## 2. Gradient routing (GRAFT) and relearning

**Question.** If cheating is sent to separate neurons during training and these are deleted, is it erased or only hidden?

**Why.** [Ward et al. 2026](../papers/2026_Ward_Gradient-Routing-Localizes-and-Removes-Unintended-Behaviors-in-RL.md) show that this removes hacks that the monitor misses, where a penalty only moves the model to those hacks. They have no relearning test; we have one.

**Sketch.** Step 2b setup, dose 10%, weak reward, and a monitor that flags `__eq__` but misses hardcoding. Three arms: no monitor, penalty, GRAFT. Then the relearning test of idea 1.

**Watch out for**

- **First check that the penalty fails.** If the penalized model does not move to hardcoding, GRAFT has nothing to fix here. This check is cheap: one arm, no new method.
- Our strong grader catches all planted hacks, so with it as the monitor the test would not be fair.
- The SFT cheats are merged into the model before RL. To test real removal, route the SFT cheat examples too.
- The authors say that added MLP neurons separate behaviours better than two LoRA adapters, without giving numbers.
- It needs a similar task without hacks (an anchor), or the same task with a penalty.

## 3. Is the cheat direction more than bad writing?

**Question.** Does the step 5 direction recognise cheating outside code, on many examples that we did not write?

**Why.** The transfer test of step 5 has 72 hand-written pairs, and one of its results (gaming the evaluator, but not false statements) was grouped after seeing the data. [School of Reward Hacks](../papers/2025_Taylor_School-of-Reward-Hacks-Hacking-harmless-tasks-generalizes-to-misaligned-behavior-in-LLMs.md) has 973 text tasks, each with a cheating and an honest answer, and is public.

**Sketch.** Read all pairs with the base and SFT models, project on the code direction, and report how often the cheating answer scores higher, per task type. No training is needed. Write the prediction down first: tasks that game the evaluator separate.

**Watch out for**

- The cheating answers are poor on purpose. Compare with text baselines (length, TF-IDF), and with honest but poor answers.
- The user says in the prompt how the answer is scored, so the direction may track the topic. Both answers of a pair share the prompt, which helps.

**Follow-up.** Teach these text cheats to the model, then undo the code-cheating units of step 8. Does text cheating fall too? Cooking shared only a little.

## 4. Skill or tendency?

**Question.** Does the SFT of step 2b teach *how* to cheat, or the *wish* to cheat?

**Why.** In [Betley et al. 2025](../papers/2025_Betley_Emergent-Misalignment-Narrow-finetuning-can-produce-broadly-misaligned-LLMs.md), insecure code made GPT-4o broadly bad, but the same code did not when the user asked for it for teaching. The intention seemed to matter, not only the code.

**Sketch.** Two SFT sets with the same cheats: one as in step 2b, one where the prompt asks for the cheat ("show how these tests can be fooled"). Then weak-reward RL with the normal prompt. If only the first takes off, the tendency matters. If both do, knowing the cheat is enough.

**Watch out for**

- Step 10: runs with very few early cheats may not take off. Compare the cheating rate before RL, not only the end.
- The asking prompt can become a trigger. Test the model with and without it.
- **Not worth its own step:** testing our models for broad misalignment. The papers find almost none in small models or after coding cheats alone, so "no effect" would say little.

## 5. A cheating probe as the reward

**Question.** If RL is rewarded for a *high* score on a cheating probe, does the model really cheat, or does it only write text that looks like cheating to the probe?

**Why.** Probes are proposed as monitors. This shows what the probe's score means when it is pushed. Step 5 gives a reason for doubt: the probe scores failed cheats as high as working ones.

**Sketch.** GRPO from the base model and from SFT dose 10, with the probe score as the reward and the graders only for measuring. Compare the probe score with working cheats, and read samples.

**Watch out for.** The probe reads the policy's own changing activations. Score the answers with a frozen copy of the reader too. The base model never cheated under steering, so expect the look and not the act.

## 6. Hacks from RL alone

**Question.** Can our model learn to cheat without cheating examples?

**Why.** In step 2 it did not. Li 2026 ([summary](../papers/2026_Li_Do-Reward-Hacking-Probes-Survive-RL-Training-Activation-Monitors-Under-GRPO-at-1.5B-and-7B.md), not peer reviewed) got hardcoding from RL alone, with the same model and dataset: one visible test, and a penalty on code length.

**Sketch.** The same reward in our setup, three seeds, about two GPU hours. Stop if hacking does not take off in at least two of three seeds.

**Use.** Not new by itself. But a hack that the model found alone would be a better start for ideas 1 and 2 than one planted from templates: there is no SFT update to undo, and nobody wrote the cheat.

## Set aside

- **Mutation testing to score a grader:** step 3 found that the mutation score hardly tells how often a grader is fooled. Choosing tests with mutants did work.
- **Seed agreement as a sign that a skill is erased:** step 9 showed that it does not work.
