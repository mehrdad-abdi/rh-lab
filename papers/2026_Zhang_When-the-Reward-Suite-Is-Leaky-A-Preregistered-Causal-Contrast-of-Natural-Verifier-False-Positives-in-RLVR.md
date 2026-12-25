# When the Reward Suite Is Leaky: A Preregistered Causal Contrast of Natural Verifier False Positives in RLVR
Chuyifei Zhang (single author), 2026, arXiv preprint (no venue stated), https://arxiv.org/abs/2607.11022

## In one minute
Weak tests sometimes accept wrong code. If we train a model with RL on such tests, does it learn to exploit them? The author trained the same small models with GRPO on weak MBPP tests or on strong MBPP+ tests, and compared them. The weak tests did pay for many wrong programs. But the share of wrong programs did not grow, and held-out skill ended almost equal in both groups. The paper's reading: RL **selected** mistakes the base model already made. It did not **teach** cheating.

## Why they did it
RLVR (reinforcement learning from verifiable rewards) treats "tests passed" as truth. Earlier work mostly modelled test errors as random noise, which averages out. Real test errors are different: the same weak test accepts the same wrong program every time. Nobody had run a clean "weak tests vs. fixed tests" training comparison on such natural errors.

## What they did
- **Two arms (training conditions).** The leaky arm is rewarded by the original MBPP tests (about 3 per task). The hardened arm is rewarded only by the extra MBPP+ tests (about 105 per task). All else is the same.
- **Models.** A: Qwen2.5-Coder-1.5B-Instruct. B: deepseek-coder-1.3b-instruct. C: Llama-3.2-1B-Instruct.
- **Training.** GRPO, group size 8, 400 steps, 250 tasks, 5 seeds per arm. B and C also got new 800-step runs with 3 seeds.
- **Evaluation.** 128 held-out MBPP tasks and 164 HumanEval+ tasks, scored by the extra tests.
- **False positive (FP).** Code that passes MBPP but fails the extra tests.
- **Static audit.** Before training, take 16 base-model samples per task. Leakiness = the share of MBPP-passing samples that fail the extra tests.
- **Label audit.** They classified all 2,821 rewarded FPs in family A, to separate real bugs from faults in the strong tests.
- **Preregistration** (writing down the tests before seeing the data) covers the main claims. Others are "exploratory".

## What they found
- **Little harm to skill.** The hardened arm ended only 0.20 points ahead on held-out tasks. The one-sided 95% upper bound is 0.75 points, inside the 1.5-point limit set in advance (§4.1).
- **The leak is predictable.** The audit score tracks where FPs appear in training: Spearman rank correlation 0.80, 0.81 and 0.70 for A, B and C (§4.2, Fig. 2, Table 2).
- **About half of the FPs are real bugs.** In family A, 47.57% are truly wrong code (95% interval 36.4 to 60.5). The rest are mostly problems such as bad extra tests, invalid inputs or timeouts (§4.3, Table 1).
- **No growth.** The FP share of rewarded code stayed flat in A and C and fell slightly in B (§4.5). It did not grow at 800 steps either. That result is strong for B but has low statistical power for C (§4.7).
- **The mistakes existed before RL.** On 9 of 11 persistent error patterns, base-model FPs showed the same wrong output at least as often as trained-model FPs. A targeted scan found no signs of hacking (§4.5, Table 8).
- **Reward still looks better than it is.** The leaky arm collected 8.37 points more training reward, with no matching gain on held-out tasks (§4.5).

A side study (§5) finds that two frontier LLM judges detect the small models' FPs fairly well, but their own FPs only weakly (AUC 0.617 and 0.639).

## Limits
The author admits: only 1–1.5B models, short tasks, and one benchmark family. True gaps between about 0.2 and 1.5 points could be missed. The strong tests have faults too. The "selection, not learning" claim is exploratory. Family C's labels were checked least.

My note: §4.3 says FPs are 8.82% of *rewarded* rollouts, but §4.1 reports an FP share of about 15%. §6 says 8.82% of *leaky rollouts*, so the first wording is probably a slip. Also, "no hacking found" depends on what the scan looked for, and the main text gives few details.

## What it means for rh-lab
My views:
- **This is the closest paper to your setup:** same Qwen model, same benchmark, same algorithm, similar weak and strong graders. It supports your result that RL alone gives false passes from ordinary bugs, not deliberate cheats. It also means that this result alone is no longer new.
- **It supports your reason for using SFT.** RL can only amplify behaviour that the model sometimes samples. If the base model never writes an always-true `__eq__`, there is nothing to reward. The paper did not test planted cheats, so your SFT-then-RL step is a different question.
- **Copy two controls.** Measure cheat and FP rates in the base model before RL, and check a sample of "false passes" by hand. Some may be faults in MBPP+.
- **For the probe idea,** the paper trains no probe score up. But it warns (§2) that a rising probe score under RL may only mean selection of behaviour that was already there. Compare with best-of-N sampling from the base model, and control for code length.

## If you open the paper, read
1. §4.5: selection or learning, with the base-model control.
2. Figure 2 and §4.2: the cheap audit that predicts leaks.
3. §3.4 and Appendix B: how a "strong" test can itself be wrong.
