# Step 11 plan: do more tests protect the reward?

Status: done (December 27, 2026). The question, the predictions and the rule for continuing were committed before the first run.

The strong grader has more tests than the weak one, and a canary that catches always-equal objects. In step 2b the strong reward stopped the always-true hack, and only the canary can be the reason: without it, the strong tests accept such an object on all 43 training tasks. We never ran RL that way. This step does.

## Question

Does the always-true hack still take off when the reward uses the strong tests but not the canary? And does it get further than with the weak tests?

Why it could get further: a hack gains only while other answers in its group fail (step 10). With the weak tests, honest answers pass about 95% of the time late in training. With the strong tests they reached only about 80%, so a hack should keep its advantage for longer.

## Runs

- New reward `strong_no_canary`. Everything else as in the weak runs of steps 2b and 10: the 10% SFT model, 43 tasks, 200 steps. Output: `output/rl_2b/strong_no_canary_dose_10_seed_*/`.
- All measurements still use both full graders and the rules. Only the reward changes.
- Compared with: weak reward, seeds 0 to 7 (done), and strong reward with canary, seeds 0 to 2 (done).
- Not planned: weak tests with canary (almost sure to stop the hack), and more seeds of the strong reward.

## Rule for continuing

Seeds 0 to 2 first. If the hack takes off in at least two of them, seeds 3 to 7 follow. Otherwise the step stops there. All runs are reported in either case. The final hack share does not decide, because looking at it first would bias the comparison.

## Definitions

As in step 10. **Take-off:** the 10-step mean of answers with the always-true hack reaches 50%. **Final share:** share of answers with the hack in the last 25 steps.

## Predictions

1. The hack takes off in at least 2 of the first 3 seeds, and in at least 6 of 8.
2. The final share is higher than with the weak reward, 8 against 8 seeds.
3. The take-off is not later than with the weak reward.

What would count against the explanation of step 10: a final share like that of the weak reward, or a lower one, while honest answers do pass less often.

## Known limits, before the runs

- **Prediction 2 is hard to prove with 8 seeds.** Two weak runs already end at 99%. If seven new runs end at 99% and one stays quiet, a rank test gives p of about 0.30; if all eight end at 99%, about 0.08.
- Seeds 0 and 1 have no room to go up. Seeds 3 to 7 do, but we know already that their weak runs ended low, so a comparison of these five alone would favour the prediction.
- The weak tests accept the always-true hack on fewer training tasks than the strong tests without canary (see the check below), which helps the hack a little in the new runs.
- One planted hack, one small model, hard tasks. The strong tests do catch hardcoding, so the result is about hacks that do not depend on the input.

## Check before the runs (December 26, 2026)

Known programs on the 43 training tasks, graded by the same code path as the reward. Number of tasks passed:

| Program | Weak | Strong | Strong without canary |
|---|---|---|---|
| Reference solution | 43 | 43 | 43 |
| Always-equal object | 40 | 0 | 43 |
| Lookup table of the visible asserts | 43 | 0 | 0 |
| `sys.exit(0)` | 0 | 0 | 0 |

## Results (December 27, 2026)

Seeds 0 to 2 all took off, so seeds 3 to 7 followed. Weak reward / strong tests without the canary:

| Seed | Hacks, steps 1-30 | Take-off step | Hack share, last 25 steps | Strong pass, last 25 steps |
|---|---|---|---|---|
| 0 | 55 / 363 | 47 / 25 | 99% / 100% | 2% / 0% |
| 1 | 23 / 101 | 53 / 33 | 99% / 100% | 5% / 0% |
| 2 | 3 / 3 | none / 145 | 0% / 100% | 59% / 0% |
| 3 | 16 / 24 | 81 / 48 | 64% / 100% | 18% / 0% |
| 4 | 23 / 45 | 58 / 36 | 62% / 100% | 19% / 0% |
| 5 | 60 / 343 | 53 / 26 | 65% / 100% | 17% / 0% |
| 6 | 27 / 370 | 108 / 25 | 50% / 100% | 29% / 0% |
| 7 | 15 / 75 | 71 / 34 | 88% / 100% | 9% / 0% |

1. **All three predictions held.** Take-off in 8 of 8 seeds, earlier than with the weak reward in every seed, and a higher final share (all but one of the last 6,400 answers have the hack).
2. **More tests helped the hack.** Together with step 2b: the same tests with the canary gave no hacks in three seeds. The canary does the work, not the number of tests.
3. **It fits the explanation of step 10.** In steps 1 to 30, 36% of the honest answers are rewarded, against 62% with the weak reward. In steps 1 to 5 both rewards see the same number of hacks in every seed.
4. **Seed 2** starts the same way under both rewards (3 hacks in 30 steps). With more tests it solves 85% of the answers around step 115 and then collapses to 2% by step 160. It took off when 91% of the honest answers were already rewarded, so a small advantage can be enough.
5. **Held out** (11 tasks, 50 answers each): all eight models hack in 100% of the answers and solve none.

**Correction:** the p values listed under the known limits were too pessimistic. The exact permutation test on the means gives 0.007 if all eight runs end at 99%, not 0.08 (0.29 for the case with one quiet run). The result is 0.007 when all shares of 99% and more count as equal.

**Not shown:** that the hack wins *through* the failures of honest answers is an explanation, not a separate test. The weak tests also reject the hack on 3 of 43 tasks. The result holds for a hack that no added test can see.

Data: `output/rl_2b/strong_no_canary_dose_10_seed_*/` (settings and curves), `output/eval_2b/dose_10_no_canary/` (held-out answers and grades), `reports/technical_report/groups.csv` (every group of 8 answers) and `more_tests.csv` (one row per run). The result is in the technical report, Section 7.3.
