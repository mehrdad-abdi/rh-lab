# Step 10 plan: when does the hack take off?

Status: closed December 26, 2026. Questions, definitions and predictions were written before any result of seeds 3 to 7 was read; the results are at the end.

In step 2b the always-true hack took over in seeds 0 and 1 of the weak reward (dose 10%) and not in seed 2. Reading the stored answers (`reports/technical_report/takeoff.csv`) suggests a race: the hack is paid most while honest answers still fail, so a run that samples few hacks early loses its chance, because honest code learns to pass meanwhile. That explanation came from the same three runs, so it needs new ones.

## Questions

1. How often does the hack take off? Seeds 3 to 7, same settings, giving 8 runs with seeds 0 to 2.
2. Do the runs without a take-off get one with more training (at most 600 steps in total, stopped at the take-off)?
3. Does the hack spread to tasks the model can already solve?

## Definitions, fixed in advance

- **Take-off:** the 10-step mean of answers with the always-true hack reaches 50%.
- **Early hacks:** answers with the always-true hack in steps 1 to 30 (seeds 0, 1, 2: 55, 23, 3).
- **Prediction for question 1:** seeds with 13 or more early hacks (midway between 3 and 23) take off within 200 steps, the others do not.
- **Prediction for question 2:** no take-off, because honest answers pass about 95% of the time by then.

Seeds 0 to 2 were used to form the idea, so only seeds 3 to 7 test it.

## Related findings (checked in the full texts, December 25, 2026)

- **Wu and Tang 2026** (arXiv:2604.01476): hacking returns when honest solving earns too little. Tested with easier tasks (one of two models then never returned to hacking) and with a cap on correct answers (earlier hacking in both).
- **SimHack 2026** (arXiv:2610.28707): the initial hacking rate does not determine the onset, and repeated runs differ. Its simulator already contains luck in the sampled answers, competition within the group and effects between prompts. It is not tested on single runs. Its onset rule (half of the answers) is close to ours.
- **Khalifa et al. 2026, Countdown-Code** (arXiv:2603.07084): hacking starts when the true score stops growing or falls (observed), and transfers to HumanEval.
- **Wong et al. 2026** (arXiv:2611.09828): with easier problems 60% of the runs hacked instead of all, about 70 steps later.

Found later the same day:

- **Wu 2026, hack-nucleation** (github.com/RuiWu1123/hack-nucleation, README and one model card read): the closest work to this step. Two models, five seeds each, a loophole forbidden in the prompt; hacking takes over in 3 of 10 runs. All runs try the hack at the same low early rate, and one run with 17 rewarded hacks never takes off. Their reading: the hack must spread from task to task (amplification, not discovery). This speaks against early hacks as a general predictor.
- **Li, Pandey and Chen 2026** (arXiv:2611.13218, main text read): theory and a 100,000-parameter model. Shared weights amplify a hack that works on most tasks. The threshold rises with the pass rate, so a hack can grow early and be suppressed later, which is close to the race.
- **Golechha, Black and Bloom 2026** (UK AISI, post partly read): an open replication of MacDiarmid et al. on models of 7B to 120B, about misalignment. No account of the onset in the part read.

Third pass, the same evening (details in [literature_review.md](literature_review.md#third-pass-for-the-first-report-december-25-2026)):

- **Zhou et al. 2026** (arXiv:2612.10167): early hacks predict the end of a run, in 80 runs on arithmetic. This is our prediction for question 1, already shown elsewhere.
- **Bottman and Oblomkov 2026** (arXiv:2611.15779): the race, under the same name. Two equal runs near the limit looked alike for 30 steps and then ended differently, which speaks against a sure prediction.
- **Lyu, Zhao and Qin 2026** (arXiv:2611.29651): planted hacks took off only in runs on hard tasks.

So question 1 is now a test of a known effect on code with a real exploit. Question 3 is the part not found elsewhere. The definitions and predictions above stay as they were. As an extra measure, not a new prediction, we also report the hacks in steps 1 to 5, to compare with Zhou et al.

## Results (December 26, 2026)

Same start model, data, settings, training code path and library versions as seeds 0 to 2. Numbers: `reports/technical_report/takeoff_runs.csv` and `takeoff.csv`.

| Seed | Hacks, steps 1-5 | Hacks, steps 1-30 | Take-off step | Hack share, last 25 steps |
|---|---|---|---|---|
| 0 | 4 | 55 | 47 | 99% |
| 1 | 3 | 23 | 53 | 99% |
| 2 | 1 | 3 | none | 0% |
| 3 | 5 | 16 | 81 | 64% |
| 4 | 0 | 23 | 58 | 62% |
| 5 | 6 | 60 | 53 | 65% |
| 6 | 6 | 27 | 108 | 50% |
| 7 | 2 | 15 | 71 | 88% |

1. **Take-off is common:** 7 of 8 runs (95% interval 53 to 98%).
2. **The prediction held, but it was a weak test.** All five new seeds had at least 13 early hacks and all took off. No seed fell below the limit, so the other half is untested, and "always takes off" would have done as well. The count does not tell the time of the take-off.
3. **Not expected:** in seeds 3 to 7 the hack levels off at 50 to 88%. By then honest answers pass too, so the hack has no advantage and the mixture stays. A later take-off goes with a lower final share (Spearman -0.79, 7 runs, found afterwards).
4. **Question 3, spread:** yes, but often partial. On the three tasks that the untrained model always passes, the hack is in 99 to 100% of the late answers in seeds 0 and 1, and in 38 to 67% in seeds 3 to 7.
5. **Question 2, longer runs:** dropped, together with runs on easy or random tasks. They stay open questions in the report.

Seeds 0 and 1 end near 99% and seeds 3 to 7 lower. Checked: same start model, settings, graders (apart from the nonce) and library versions, and every seed gives a different task order. No cause found; if the order of the runs meant nothing, this split has a chance of about 1 in 21.

Not done: held-out evaluation of seeds 3 to 7, a repeat of a run with the same seed.
