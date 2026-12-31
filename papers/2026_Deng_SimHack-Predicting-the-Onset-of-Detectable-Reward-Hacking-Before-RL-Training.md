# SimHack: Predicting the Onset of Detectable Reward Hacking Before RL Training

Junwei Deng, Alex Bie, Natalia Ponomareva, 2026 (this summary uses v1, October 2026). University of Illinois Urbana-Champaign and Google Research. Preprint. https://arxiv.org/abs/2610.28707

## In one minute
When will hacking take over in an RL run? The authors build a small simulator that learns this from a few cheap runs and then predicts it for other settings, without training. Its typical error for the takeover step is 11%. They also show that the hacking rate at the start is not enough to tell when hacking takes over, and that runs with the same settings differ.

## Why they did it
Closing every loophole is hard, and punishing hacks can teach the model to hide them. So the authors ask another question: can we choose training settings where hacking comes late, before we pay for the run?

## What they did
- **Data:** 325 RL runs with 33 settings, about 9,000 GPU hours. GRPO with LoRA on Qwen3-0.6B and Qwen3-4B, LeetCode medium and hard.
- **Two loopholes:** *Overwrite* (the model can define its own `run_tests()`) and *Lazy* (passing only the examples in the prompt gives full reward, so hardcoding pays).
- **Onset:** the first step where at least half of the answers are hacks. A run that never gets there counts as its last step.
- **The simulator:** each prompt has three probabilities: correct, hack, other. At each step it draws random answers from them, then updates the probabilities. As in GRPO, answers count relative to their own group. A hack on one prompt can also raise hacking on other prompts.
- **Main test:** learn from 10 runs of the 0.6B model, predict 8 settings of the 4B model, 10 real runs each.

## What they found
- **The starting rate is not enough (Section 2, Figure 2).** In the Lazy setting, the 0.6B model starts at 1.68% hacks and reaches half at about step 73. The 4B model starts higher, at 4.88%, and needs about 293 steps.
- **The same settings give different onsets.** So the authors predict a spread of onset steps, not one number (Section 2).
- **Good predictions (Table 1).** The error of the median onset is 11.3%, against 23.5% when you estimate it from 5 real runs. It also ranks the settings well (0.85, against 0.67).
- **More answers per prompt can bring hacking earlier (Section 5.3, Figure 3).** With more answers, a rare hack is found sooner.
- **Easy tasks first can bring hacking earlier (Section 5.3).** Their possible reason: the hard tasks then come together at the end, where correct answers are rare and give "weaker competition".
- **A better order delays hacking (Section 5.1, Figure 6).** Four orders chosen with the simulator had their onset 96.6% later on average than four simple orders, in real runs.

## Limits
The authors say: the simulated curves do not match real runs exactly in every setting (Appendix C). It is a tool to compare settings, not a copy of training. The target must use the same pool of prompts as the learning runs.

My notes:
- **One of the 8 settings may be too easy.** For the low learning rate, both methods have an error of exactly 0 (Table 5). Probably no run reached the onset, so all count as the last step. Without this setting I get 12.9% against 26.9%, so the result still holds.
- **The simulator is not tested on single runs.** It predicts the spread, not which run hacks early.
- **The data is not public yet.** The authors plan to release it.
- **"Easy first is worse" is an observation.** The reason they give is not tested.

## What it means for rh-lab
These are my views, not the paper's.
- **Your take-off rule is almost the same as theirs:** half of the answers. You use a 10-step mean and only the always-true hack. Say this in the report, and cite them.
- **It explains part of the "race" already.** In the simulator, luck in the drawn answers changes the later path, and correct answers compete with hacks. So "runs differ by luck" is not a new idea. Your count of early hacks per run is a direct test of it, which I did not find in the paper.
- **It also covers the spread to other prompts,** as a part of the model. They do not report hacking on tasks that the model already solves. You can.
- **Group size matters for you.** You could test whether more answers per prompt make the take-off more common.
- **You could build a tiny version.** You have every answer of every run. A simulator with your 43 tasks needs no GPU, and could say how often a run like seed 2 should happen.

## If you open the paper, read
1. Section 2 with Figures 2 and 3: why the starting rate is not enough.
2. Section 3.1 and Algorithm 1: the simulator in one page.
3. Section 5.3: what makes hacking come earlier.
4. Table 5: the results for each setting.
