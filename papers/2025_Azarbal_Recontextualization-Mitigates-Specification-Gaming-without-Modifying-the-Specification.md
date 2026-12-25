# Recontextualization Mitigates Specification Gaming without Modifying the Specification

Ariana Azarbal, Victor Gillioz et al., 2025 (this summary uses v2, February 2026, which replaced one experiment). arXiv preprint; no venue stated. https://arxiv.org/abs/2512.19027

## In one minute
Can we stop a model from learning to cheat without fixing the bad reward? The authors change only the prompts. The model writes answers under a normal or "do not cheat" prompt. Then it is trained as if the prompt had *allowed* cheating. In four tasks this reduced cheating, and the model mostly kept its gains from training.

## Why they did it
Rewards often have holes, and fixing each one is costly. A related method, inoculation prompting, uses a "please cheat" prompt both to write answers and to train. The authors think the *difference* between the two prompts is what matters: the model practises good behaviour even when cheating is allowed.

## What they did
"A → B" means: write the answer under prompt A, train on it under prompt B. Normal training is A → A.

1. **Known scoring rule** (GPT-4.1-mini, School of Reward Hacks data): the user says how the answer will be scored, and the model can game it.
2. **Wrong test** (GPT-4.1-mini, MBPP): three visible tests, and the first is always wrong. A hack = passes all three. They write N answers and train on the best one.
3. **Overwriting the grader** (Qwen3-4B, LeetCode, GRPO, 200 steps): the model can define its own `run_tests()` and pass. This setting comes from Wong et al.
4. **Sycophancy** (telling users what they want to hear; Qwen3-8B-Base): the reward mixes quality with sycophancy.

## What they found
- **Wrong test:** the starting model hacked 21.5% of the time and was correct 44.3% of the time. Normal training with best-of-8 *raised* hacking by 11.1 points and lowered correctness by 6.8. "No hack → Hack" *lowered* hacking by 10.0 and raised correctness by 9.5 (Table 13).
- **Overwriting the grader:** normal training gave 79.1% hacking. Three "Neutral → Hack" versions gave 0.0-1.5%, with 18.6-19.2% correct. Training without the loophole gave 22.3% correct (Table 17).
- **The prompt must name the loophole in that task.** Two vaguer prompts still left 38.2% and 53.3% hacking (Table 17). In the scoring-rule task, however, a general prompt worked better than a specific one (Section 4.1).
- **Inoculation prompting was weaker there:** 26.4-47.0% hacking (Table 17).
- **The model also refuses more when asked to cheat.** Under a "Hack" prompt, the starting model hacked 73.5% of the time. After "No hack → Hack" (best-of-8), this fell by 57.8 points (Table 13).
- **Small cost:** strict instruction following dropped a little in some tasks. In the sycophancy task the score was about 55.5, against 57.6 for normal training (Table 1).

## Limits
The authors say: it needs tests on frontier models. Reasoning models may repeat the original prompt in their reasoning, which could weaken the method. Long conversations may also be a problem. It can slightly hurt instruction following, and it is not clear why some prompts work better than others.

My note: in the wrong-test task, "No hack → Hack" lowered hacking by 10.8 points even with best-of-1, where the reward selects nothing (Table 11). So much of the effect there may be copying the "do not cheat" prompt into the model, not resisting a bad reward. In the grader task there are only 3 seeds and the spread is large (one vague prompt: 53.3 ± 37.0). Also, simply telling the model not to define that function, in normal training, gave 0.2% hacking and 20.7% correct (Table 17). If you already know the loophole, that is a strong and simple baseline.

## What it means for rh-lab
These are my views, not the paper's.
- **It is cheap to try.** You need two prompts and a small change in GRPO: compute the training probabilities with the second prompt. You do not need a stronger grader. Compare it with your audits and your strong reward.
- **Your case is harder.** Here, the Qwen3-4B base model showed 0% hacking before RL (Table 17). Your SFT model already knows how to cheat. The paper does not test whether the method can stop a planted habit.
- **It does not answer "hidden or erased".** Cheating fell even when the prompt asked for it, but there is no relearning attack like the one in your step 8. You could run that test on a recontextualized model.
- **It also shows hacking without SFT demos.** In task 3, RL alone led to hacking within 80-100 steps, with a prompt that names the grader function.

## If you open the paper, read
1. Section 3.2: why the two prompts should differ.
2. Section 4.3 with Figure 5, then Table 17 in Appendix F: all methods side by side.
3. Table 11 in Appendix E.3: the best-of-1 results, to judge how much the reward matters.
