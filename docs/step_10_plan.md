# Step 10 plan: when does the hack take off?

Status: running (seeds 3 to 7 started December 25, 2026). Written before any of their results were read.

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

So the race itself is not a new idea. Not found in these papers: a test of early hacks as a predictor for single runs, or hacking measured on training tasks that the model already solved.
