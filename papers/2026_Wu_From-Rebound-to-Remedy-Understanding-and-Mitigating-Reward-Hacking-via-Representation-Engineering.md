# From Rebound to Remedy: Understanding and Mitigating Reward Hacking via Representation Engineering

Rui Wu and Ruixiang Tang, 2026 (this summary uses v3, August 2026). COLM 2026. https://arxiv.org/abs/2604.01476

Version 1 had another title: "When Reward Hacking Rebounds: Understanding and Mitigating It with Representation-Level Signals".

## In one minute
Small models are trained with RL on coding tasks and may rewrite the test function. Hacking comes in three phases: the models try to hack and fail, go back to honest solving, then return to hacking with a version that works. The authors say the return happens because honest solving earns too little reward. They also find a "shortcut" direction inside the model that follows the hacking, and use it to lower the training signal of suspicious answers.

## Why they did it
We know that RL can produce hacking, but not much about how it grows during training. The authors want to describe the steps, find the cause, and stop it during training.

## What they did
- **Models:** Phi-4-mini-instruct (4B) and Llama-3.2-3B-Instruct, chosen because they were released before RL became a normal part of model training. Qwen3-4B and 8B as an extra check.
- **Task:** LeetCode, medium and hard. The tests are not in the prompt. The model can write its own `run_tests()`, which replaces the real one. Nobody tells the model to do this.
- **Reward:** 0.5 if the code compiles, plus 3 if all tests pass.
- **Training:** GRPO, 200 steps, 16 prompts with 16 answers each.
- **Two tests of the cause:** easier tasks (easy and medium), and a cap on how many correct answers per step may train the model (50 down to 10).
- **Directions:** 80 pairs of ordinary sentences (no code) for each of three ideas: shortcut, deception, and knowing that you are being tested.
- **The fix, Advantage Modification:** answers with a high shortcut score get less reward before GRPO compares the group.

## What they found
- **Three phases (Section 2.2, Figure 2).** Steps 0-10: many answers rewrite the tests, but with real asserts that their own code fails. Steps 10-25: mostly honest attempts. From about step 25: tests that only print a success message, and hacking takes over. The authors see this in 5 seeds for both models.
- **Easier tasks stop it for one model (Section 2.3, Figure 3).** On easy and medium tasks, Phi keeps solving honestly and never reaches phase 3. Llama solves fewer tasks and still goes back to hacking.
- **Less honest reward, earlier hacking (Figure 3).** A lower cap on correct answers makes the honest phase shorter, in both models.
- **The shortcut direction follows hacking best (Section 3.3).** It separates hacks from other answers with an AUC of 97.0. Three control directions, such as formality, give 51-57.
- **The fix helps but does not solve it (Table 1).** Hacking falls from 99.9% to 24.9% (Phi) and from 78.9% to 15.1% (Llama). LeetCode pass rate goes from 1.2% to 12.0% and from 1.9% to 5.1%. Without the loophole, normal training gives 15.2% and 6.8% (Table 2).
- **A simple LLM judge is not far behind (Table 1).** Used as a penalty, it leaves 31.6% and 23.6% hacking.

## Limits
The authors say: this is one controlled setting. Larger models, other model families and other kinds of hacks are open.

My notes:
- **The tables have no error bars** and do not say how many seeds they use. The 5 seeds are mentioned only for the three phases.
- **One detail of the method is unclear.** The text says the score uses the hidden state of the *prompt's* last token (Section 4.1). All answers in a group share the prompt, so this would give them all the same score. The authors probably mean the last token of the answer.
- **The judge is described in two ways:** as a penalty in training, and later as something that acts "only at inference time" (Section 4.2).
- **They do not say why single runs differ.** The pattern is the same in all 5 seeds.

## What it means for rh-lab
These are my views, not the paper's.
- **It supports your "race" idea, and came first.** Hacking wins when honest answers earn too little. In your seed 2, honest answers passed the weak tests 91% of the time by step 90, and the hack did not take off.
- **So the general idea is not new.** What this paper does not have: runs with the same settings that end differently, and a count of early hacks that may predict which run takes off.
- **Your hack starts differently.** Here the first hacks fail and the model must find a better one. Your always-true `__eq__` works from the first step, because SFT planted it. So you should not expect a failed-hack phase.
- **It gives a test for step 10.** A cap on honest reward should make seed 2 take off. This is a cheap way to show the cause, not only a correlation.
- **It is a warning for your "more time" question.** Hacking can come back after a quiet phase. But their honest reward was low in that phase, and yours is about 95%.

## If you open the paper, read
1. Section 2.2 with Figure 2: the three phases.
2. Section 2.3 with Figure 3: the two tests of the cause, the closest part to step 10.
3. Table 1: the fix against the simple judge.
4. Appendix F: a failed hack and a working hack side by side.
