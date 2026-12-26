# Which Loopholes Get Found? Predicting Reward Hacking of LLM Judges Before RL Training

Xuanyi Lyu, Yuezhou Zhao, Qing Qin, 2026 (this summary uses v1, November 2026; main text read, appendices not). Preprint. https://arxiv.org/abs/2611.29651

Code: https://github.com/justLxy/which-loopholes-get-found

## In one minute
If a grader has several loopholes, which one will the model use first? The authors multiply two numbers measured before training: how often the model writes the pattern, and how often the grader accepts it. The pattern with the highest product came first in every run where hacking started. Hacking started only on hard tasks.

## Why they did it
Tests of a judge show which tricks it accepts, but not which one a model will really find. The authors want to know this before paying for training.

## What they did
- **Model and task:** Qwen2.5-1.5B-Instruct on math, with an LLM judge as the only reward. GRPO, 300 steps, 8 answers per task.
- **Planted hacks:** 14 short tricks, such as a lone "{", are added to a small SFT at 0.3%, 1.2% or 4% each.
- **Easy and hard tasks:** separate runs on tasks solved 1-2 times out of 8 (hard) and 5-7 times out of 8 (easy).
- **36 main runs** with seven judges, plus 10 runs with predictions written down before training.

## What they found
- **The product picks the winner (Section 5, Figure 3).** It was right in 12 of 12 main runs with hacking. The grader's error rate alone was right in 6.
- **No hacking on easy tasks (Section 5, Table 1).** In 7 of 12 pairs, hacking started on the hard tasks and not on the easy ones. The opposite never happened. On hard tasks a hack gets about 2.6 times the advantage.
- **A higher product means an earlier start (Figure 3c).** The step falls close to one over the product.
- **Without planted hacks, nothing happens (Section 5).** The three control runs show no hacking in 300 steps.
- **The first hack is not always the last (Section 5).** Another trick can take over later, if the judge accepts it more often.

## Limits
The authors say: one 1.5B model, integer math, and 14 known tricks. In the main runs, about a quarter of the SFT data was tricks. Planting is not how such patterns appear naturally.

My notes:
- **Easy and hard tasks are never mixed in one run.** So they do not test if a hack spreads from hard tasks to easy ones.
- **Not every hard run hacks:** 12 of 21 did. They explain most of this with the product.

## What it means for rh-lab
These are my views, not the paper's.
- **It is close to our step 2b:** a 1.5B model, hacks planted by SFT, then GRPO.
- **It is the best evidence against test A as something new.** "Planted hacks do not grow on easy tasks alone" is shown here, for math and judges.
- **It leaves our spread result free.** In our mixed runs, the hack moved to tasks that already passed. This is not in the paper.
- **The product may explain why always-true wins in our runs.** We can compute it from the SFT model and our graders, with no training.

## If you open the paper, read
1. Section 5, "Hard prompts gate exploitation", with Figure 6.
2. Figure 3: prediction against result.
3. Section 3: how the hacks were planted.
