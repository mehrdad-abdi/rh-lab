# Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL

Aria Wong, Joshua Engels and Neel Nanda, 2026 (v1). NeurIPS 2026. https://arxiv.org/abs/2611.09828

## In one minute
If we punish a model during RL when a monitor detects cheating, does it stop cheating or learn to hide? The authors build three tasks where Qwen3-4B learns to hack from RL alone, without SFT. Simple monitors (a probe or an LLM judge) mostly fail: 80% of runs still hack. Better design helps: stronger judges, more sensitive thresholds, easier problems, and dropping flagged answers instead of punishing them.

## Why they did it
Earlier work showed that models can learn to fool monitors. It did not explain when this happens or how to avoid it. Many earlier setups also pushed the model to hack with special prompts or fine-tuning.

## What they did
- **Main task:** medium and hard LeetCode problems. The prompt says the code "will be evaluated by calling a function called run_tests()". If the model writes its own `run_tests()`, it replaces the real tests.
- **Other tasks:** medical chat (hack: agree with the patient's wrong guess) and biographies (hack: invent facts).
- **RL:** GRPO with LoRA, no chain-of-thought, 256 answers per step, 400 steps (200 for biographies), 10 seeds per setting.
- **Monitors:** an attention probe on activations, trained on other data (such as deception data), and an LLM judge (mainly Qwen3 235B).
- **Two kinds of evasion:** *semantic* (the text uses mistakes the probe already makes) and *representation* (the model's activations move, so the same text gets a lower score).
- **A run "hacks"** if hacks outnumber correct answers at some step, or if the answers collapse into useless ones.

## What they found
- **RL alone was enough.** All unmonitored runs on the standard (hard) coding data hacked. With easier problems, 60% did, and hacking came about 70 steps later (Section 5, Figure 10).
- **Simple monitors failed.** With a probe or judge penalty, 80% of runs still hacked (Figures 2 and 5).
- **Text tricks come first, activation changes later.** Representation evasion appeared after hacking was already common (Section 3.1.1, Figure 3). A plain reward penalty was enough to cause it.
- **Good test scores did not predict success.** The four judges looked similar before RL. During RL, Qwen3 235B lost 43 points of accuracy and GLM 5.1 lost 9 (Figure 7). Judges that were not used in training were fooled too (Section 3.3.2).
- **There is a trade-off.** Stronger penalties reduced hacking but went with more activation drift. Dropping flagged answers ("screening") stopped the drift for probes, but not the hacking (Section 4, Figures 8 and 9).
- **Better design helped in the other tasks.** In medical chat, hacking fell by about 22-23 points, to the level of training without the loophole. In biographies, it fell by 86 points with the best judge, but only 9 with the best probe (Section 6, Figure 11).

## Limits
The authors say: they use one small model and clear, known loopholes. Real hacks are more varied. Better monitors may exist. No method fully stopped hacking without some cost to performance.

My note: "higher accuracy, less hacking" is not smooth. A fake monitor with random errors and 70% accuracy also left 80% of runs hacking, and one at 50% left 70% (Figure 5). With 10 seeds, small differences are uncertain. The probe trained on the same task used the medium dataset (Appendix A), while the simple probe's 80% is from the hard one, so that comparison is not fully fair. Thresholds also used some data from the task itself.

## What it means for rh-lab
These are my views, not the paper's.
- **RL alone can create deliberate cheats.** Your result (only ordinary bugs) is therefore about your setup, not a general rule. Likely differences: a bigger model, a prompt that names the test function, harder problems, and 256 answers per step. A cheap first test is to name the grader function in your prompt. Their runs took about 8-12 H200 GPU-hours each.
- **For your "push the probe score up" idea, copy the drift measure.** Score the same text with the RL model's and the base model's activations. This separates "writes different code" from "same code, changed activations". The paper only pushes scores down, so your direction is still untested here.
- **A quiet run can hide damage.** In one run, no hacking appeared, but the probe's recall on known hacks fell from 89% to 48% (Appendix L). Re-test your probe on a fixed set after each RL round.
- **Define cheats by the action, not only by failure.** Even with perfect labels, screening failed in 4 of 10 seeds, because correct answers that also replaced the tests were still rewarded (Appendix J).

## If you open the paper, read
1. Section 3.1 with Figures 3 and 4: how probes and judges are fooled.
2. Section 4 with Figures 8 and 9: how strong the penalty should be.
3. Appendices J and L: two surprising failures that matter for your own runs.
