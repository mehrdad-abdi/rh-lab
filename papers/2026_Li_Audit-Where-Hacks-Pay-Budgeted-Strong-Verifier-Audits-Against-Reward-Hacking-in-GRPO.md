# Audit Where Hacks Pay: Budgeted Strong-Verifier Audits Against Reward Hacking in GRPO

Shurun Li et al. (Tsinghua University and Virginia Tech), 2026 (v1, October). Preprint. https://arxiv.org/abs/2610.35716

## In one minute
A strong grader is often too expensive to run on every answer. The authors ask: if you can check only some answers during GRPO, which ones should you check, and what reward should a caught hack get? Their answer has two parts. Check whole groups that have the *fewest* weak passes, and give a caught hack a reward *below* a normal failure. This brought hacking near zero with about 30% of weak passes checked, while random checks with the same penalty and budget rule failed.

## Why they did it
GRPO compares each answer with the other answers to the same prompt (its group). The "advantage" is how much better an answer scores than its group, and it sets how strongly the answer is reinforced. So one hack can push the model a lot, a little, or not at all. A hack that passes when almost all its siblings (other answers in the group) fail gets the biggest push. Random audits ignore this.

## What they did
- **Terms:** *a* = reward for a weak pass, *b* = reward for a normal failure. A hack passes the weak grader but fails the strong one.
- **LB (low-pass budgeted audits):** sort groups by number of weak passes, then audit whole groups from the lowest, until a fixed share of all weak passes is checked.
- **Reflected penalty:** a caught hack gets 2*b* - *a*. If all passes in a group are hacks, this exactly reverses the push. Giving only *b* just removes the push.
- **LeetCode:** Qwen3-4B with LoRA, 16 prompts x 16 answers per step, 33% budget. The hack is to define your own `run_tests` function.
- **Countdown-Code (arithmetic puzzles):** Qwen2.5-3B, full fine-tuning, 32 x 8, 28% budget. The hack is to change the target number in the solution file.
- **Start point:** checkpoints where about 25% of answers were already hacks. Then 40 more RL steps.
- **Comparisons:** random groups (RB), random single answers, full audit, no audit, and two "unbiased" methods that scale up corrections to copy a full audit on average.

## What they found
- **Which groups you audit decides the result.** On LeetCode, LB removed hacking within about ten steps in all three seeds. Random groups ended at 36-52% hacking, and no audit at 53%. LB used 53% of the labels (strong-grader calls) that random groups used (Section 5.1, Table 2).
- **The penalty decides too.** Auditing the 8 lowest groups with reward *b* left 46% hacking. With the reflected penalty, the same rule left 0.04% (Section 5.2, Table 5; one seed).
- **Even a full audit can leak.** Checking every weak pass, but giving caught hacks only *b*, left 1.4-21% hacking in three seeds. With the reflected penalty it was 0% (Appendix G, Table 7).
- **Too few audits fail.** On LeetCode, a 10% budget left 40-45% hacking. A 20% budget worked (Section 5.3; two seeds each).
- **A simple score often predicts the outcome.** They add up the advantage of all hacks at the start checkpoint. Its sign predicted whether hacking would stop in 33 of 39 runs, and in 13 of 16 where the prediction was fixed before the run (Section 5.4).
- **Noise costs skill.** On Countdown-Code, the two unbiased methods also cut hacking, but scored 6-12 points lower than LB on held-out problems. LB stayed within about two points of a full audit with 28% of its labels (Section 6).

## Limits
The authors say: only two environments, 3B and 4B models, and 40 steps. They did not test whether hacking returns later. The strong grader is treated as reliable, and it was actually cheap here. Many side comparisons have one seed. The score's sign helps, but its size does not rank methods, and it was not compared with a simple baseline.

My note: every main run starts at about 25% hacking. In a pilot from a later checkpoint (step 120, 20% budget), LB itself ended with 31% hacking (Section 5.4). So LB may be weaker once hacking is common. The paper does not isolate this.

## What it means for rh-lab
These are my views, not the paper's.
- **This is very close to your setup.** Your weak and strong graders match theirs, and your "false pass" matches their hack class. But their hacks have a clear form, while many of your false passes are ordinary bugs. A strong penalty would also punish honest mistakes.
- **Check your audit reward first.** If a caught cheat gets only the normal failure reward, try 2*b* - *a*. This is a small code change.
- **LB is a cheap next test.** Compare LB with random audits at 10%, 20% and 33% of weak passes, starting from your SFT-planted model. Use several seeds.
- **Count attempts, not only successes.** An answer can cheat and also be correct. Their random-audit runs had 84-95% attempts but only 36-52% strict hacks (Table 7). Your false-pass rate would miss the same thing.

## If you open the paper, read
1. Section 3.2 and Figure 2: why low-pass groups and the reflected penalty matter.
2. Sections 5.1-5.3 with Table 5 (Appendix D): the main comparisons and budgets.
3. Appendix G, Table 7: attempts versus strict hacks.
