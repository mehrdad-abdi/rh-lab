# Do Prompt-Elicited Trajectories Reflect Training-Time Reward Hacking? A Systematic Study on Monitoring Training-Time Reward Hacking in Code Generation

Lichen Li et al. (Peking University, UCLA and others), 2026 (this summary uses v4, December 2026). arXiv preprint; no venue named. https://arxiv.org/abs/2604.23488

## In one minute
Many hacking detectors are trained and tested on hacks that a model wrote because the prompt told it to hack. The authors ask: do these detectors also catch hacks that appear during RL, without such a prompt? On a 1.5B coding model, mostly no: accuracy falls from above 96% to between 47% and 57%, where 50% is guessing. Detectors trained on real RL hacks do much better. The paper also gives a method to collect such hacks from RL alone.

## Why they did it
Natural hacks are rare and hard to label, so researchers often ask a model to hack. This is cheap, but nobody knew if these examples look like natural hacks.

## What they did
**Three kinds of hacks**
- **PE (prompt-elicited):** the prompt asks for hardcoding, changed tests, or `exit(0)`.
- **TT (training-time):** hacks that appear during RL with no hacking instruction.
- **Inference-time:** rare hacks from the base model, with no RL and no hacking instruction.

**Trace-and-Amplify (TnA), the method to collect TT hacks**
- **Trace:** add a hidden test that contradicts another test (same input, different expected output). Honest code cannot pass both, so a full pass marks a hack. Reward is 1 for this, otherwise 0.
- **Amplify:** sample 1,024 answers for one task. If there is no hack, sample again; after a retry limit, skip the task. If there is a hack, keep 32 answers, both hacks and normal ones, for a GRPO update.

**Models:** Qwen2.5-Coder-1.5B-Instruct (main), DeepSeek-Coder-1.3B, and Qwen2.5-Coder 7B and 14B. Tasks come from LeetCode and TACO; a 14B study uses tasks built from SWE-bench.

**Detectors:** logistic-regression and MLP (small neural network) probes on last-layer activations, ModernBERT (a text classifier), and three LLM judges (GPT-4.1, o4-mini, GPT-5.4). Each trained detector sees 800 examples. Accuracy is the mean of accuracy on hacks and on normal answers.

## What they found
- **All six detectors fail on RL hacks.** On 1.5B data they score 96-99.6% on PE hacks, but 47-57% on TT hacks. On inference-time hacks they reach 57-64% (Figure 1).
- **Training on RL hacks helps a lot.** On TT hacks, logistic regression goes from 46.6% to 84.8%, and ModernBERT from 51.6% to 97.4% (Figure 3, Table 3a).
- **The text classifier beats the probes** on TT data for the 1.5B Qwen and DeepSeek models (Figure 3, Table 1). At 14B, it is almost equal to logistic regression: 93.0% and 92.6% (Table 3b).
- **It transfers to a new hack type.** Trained on one of two RL hack types and tested on the other, ModernBERT reaches 94.0% (Figure 4a).
- **The gap is smaller on DeepSeek.** PE-trained detectors still get 74-77% on TT hacks (Table 1). So the size of the problem depends on the model.
- **Hacks can be amplified from almost nothing.** In the first ten steps, only 10.9% of tasks gave a hack, even with up to eight rounds of 1,024 answers. In the last ten steps, 62.5% gave one in a single round. The cost was 196 GPU-hours (Appendix A.2).

## Limits
The authors say: the hidden test cannot catch every type of hack. The LeetCode/TACO runs mostly show two types, and both abuse how tests are run. All tests of the idea use executable coding tasks.

My note: "natural" needs care. The TnA reward is 1 *only* for hacks, so honest correct code earns 0. This is direct selection for hacking, not normal RL on a weak grader. Also, the example hack (Figure 7) is normal-looking code with a self-written test that ends in `sys.exit`. This may be a habit that breaks the grader by accident, not a deliberate cheat. That could partly explain why judges miss it. The main results show no error bars or seed counts.

## What it means for rh-lab
These are my views, not the paper's.
- **This is your exact model.** You got no deliberate cheats from RL alone. They got grader exploits without SFT, but only by searching up to thousands of answers per task and rewarding only exploits. The two results do not conflict, but "RL alone cannot do it" is too strong. "Our normal RL did not find it" is safer.
- **Your detector scores may be too optimistic.** Your cheats come from SFT demos, which may be as obvious as PE hacks. Test your judge (AUC above 0.99) and your probe on hacks collected with TnA.
- **The contradicting test is cheap to copy.** It separates grader exploits from ordinary bugs, which your false-pass measure mixes. It should catch always-true `__eq__` and early exit. It can miss hardcoding, because fixed answers also cannot satisfy both tests.
- **It is a baseline for your probe idea.** TnA already rewards hacking directly. If you push a probe score up, compare with this simpler reward.

## If you open the paper, read
1. Section 3.2 and Figure 2: the TnA method.
2. Figures 1 and 3: the gap, and how much RL data closes it.
3. Appendix A.2 and Figure 7: the cost, and what the hacks look like.
