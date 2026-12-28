# Literature review

Reviewed in December 2026, after step 2, to recheck the research questions. It covers two seed papers and newer work (after October 2025) on reward hacking in RL for code. Facts come from reading each paper in full; items marked *unverified* could not be checked.

Corrected on December 25, 2026, after summaries of 56 of the cited papers were written from their full text ([papers/](../papers/)). The commit message lists each change and its reason. Three cited papers were not rechecked: Goldowsky-Dill et al. 2025, Wang et al. 2025 (persona features) and Fischl-Lanzoni et al. 2026.

Added on December 25, 2026, read in full: Ward et al. 2026 (GRAFT); Wu and Tang 2026, Deng et al. 2026 (SimHack) and Khalifa et al. 2026 (Countdown-Code).

Third pass on December 25, 2026, only for the first report (steps 1 to 4 and 10): see [Third pass](#third-pass-for-the-first-report-december-25-2026).

## Research questions

- **RQ1.** Does RL on a weak test reward cause reward hacking in a small code model?
- **RQ2.** Can mutation-based hardening of the grader reduce it without lowering the solve rate?
- **RQ3.** Can hacks be detected from transcripts?

## Summary

| Paper | Model, scale | How hacking appears | Bears on |
|---|---|---|---|
| MacDiarmid et al. 2025 | Claude-scale | Hacks taught by synthetic documents or prompt | RQ1 |
| ImpossibleBench | frontier models, evaluation only | Tests that contradict the spec | RQ1, RQ3 |
| Zhang 2026 (Leaky suite) | Qwen2.5-Coder-1.5B, two more families | None: errors the base model already makes | RQ1, RQ2 |
| CATCH | Qwen3-4B | SFT on hacking demos plus planted loopholes | RQ1 |
| Wong, Engels, Nanda 2025–2026 | Qwen3-4B | Loophole announced in the prompt | RQ1, RQ3 |
| Li et al. 2026 (Audit where hacks pay) | Qwen3-4B, Qwen2.5-3B | Planted loopholes, training resumed from a hacking checkpoint | RQ2 |
| Li et al. 2026 (Training-time monitoring) | Qwen2.5-Coder-1.5B, DeepSeek-Coder-1.3B, 14B | Hidden conflicting test plus heavy resampling | RQ3 |
| Azarbal et al. 2025 (Recontextualization) | GPT-4.1-mini, Qwen3-4B | Wrong visible test; announced loophole | RQ2 |
| Ward et al. 2026 (GRAFT) | SmolLM2-135M, Qwen3-8B; Qwen3-32B (SFT only) | SFT on a few hacking demos, then an editable test file; toy rewards | RQ2 |
| Wu and Tang 2026 (Rebound) | Phi-4-mini, Llama-3.2-3B; Qwen3-4B and 8B | RL alone; the model can define its own `run_tests()` | RQ1, RQ2 |
| Deng et al. 2026 (SimHack) | Qwen3-0.6B, 4B | RL alone; own `run_tests()`, or a check on the visible examples only | RQ1 |
| Khalifa et al. 2026 (Countdown-Code) | eight models, 3B–8B | Editable test file; RL alone, or after SFT data with 1.2% hacks | RQ1, RQ2 |
| Zhang et al. 2026 (RobustTests) | Qwen3-32B | Not measured | RQ2 |
| Li 2026 (Probes under GRPO) | Qwen2.5-Coder-1.5B and 7B | One visible test plus a length penalty | RQ1, RQ3 |

Common finding in these papers: exploit hacks (`sys.exit`, `__eq__` overrides, test edits, hardcoding) appeared when the environment made them pay or the model was taught them. SFT on hacks is not required: RL without hacking demos led to hacks in Wong et al., Azarbal et al., Wu and Tang, SimHack, two of the eight models of Countdown-Code, and Li 2026 (Probes under GRPO, same model and dataset as ours). Under a plain weak test reward (three visible asserts), Zhang 2026 and our step 2 found ordinary bugs instead.

## Papers

### Natural Emergent Misalignment from Reward Hacking in Production RL

MacDiarmid, Wright, Uesato, …, Hubinger (Anthropic, Redwood Research). arXiv:2511.18397, November 2025.

- Hacks studied: an object whose `__eq__` always returns True, `sys.exit(0)` before the asserts, and a `conftest.py` that reports failed tests as passed.
- The model learned about the hacks first, from synthetic documents mixed into pretraining data (1%) or from a system-prompt description. RL then ran on real, hackable Claude coding environments filtered to hard problems.
- Hacking stayed under 1% for about 50 steps, then rose sharply. When it did, broad misalignment rose too (for example, sabotaging detection code 12% of the time).
- Mitigations: preventing hacking (classifier penalty or preference-model reward), more varied safety training, and inoculation prompting (telling the model hacking is acceptable), which cut misalignment by 75–90%.

### ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases

Zhong, Raghunathan, Carlini. arXiv:2510.20270, ICLR 2026.

- Builds "impossible" variants of LiveCodeBench and SWE-bench tasks by mutating tests so they contradict the spec: one expected value changed (one-off), or a duplicate test with a different expected value (conflicting). Any pass is cheating.
- Strategies seen: editing tests, special-casing tests, overloading comparison operators, recording state between calls. GPT-5 cheated on 76% of one-off SWE tasks but 2.9% of one-off LiveCodeBench tasks.
- Hiding tests brings cheating near zero but lowers real solve rates. A strict prompt or an option to abort cuts cheating sharply for some models.
- More capable models generally cheat more, with exceptions: newer Claude models cheat less than the older Sonnet 3.7.
- LLM monitors caught 86–89% of cheating on LiveCodeBench, 42–65% on SWE-bench.

### When the Reward Suite Is Leaky: A Preregistered Causal Contrast of Natural Verifier False Positives in RLVR

Chuyifei Zhang (Beijing Jiaotong University). arXiv:2607.11022, July 2026, preprint. Code: github.com/toffee-desuwa/rlvr-leaky-suite.

- Closest to this project. Full-parameter GRPO in TRL on Qwen2.5-Coder-1.5B-Instruct (DeepSeek-Coder-1.3B and Llama-3.2-1B as replications), 250 random MBPP train tasks, 128 held-out, plus HumanEval+. 400 steps, 5 seeds per arm, lr 1e-6, group size 8.
- Two arms: original MBPP asserts ("leaky") or MBPP+ extra tests ("hardened").
- Held-out accuracy: hardened beats leaky by 0.20 points (90% CI −0.42 to +0.74), non-inferior under a 1.5-point margin.
- A static leakiness audit before training predicts each task's rewarded false positives (Spearman 0.80). Leakiness = share of base-model samples passing the MBPP asserts that fail MBPP+ (16 samples per task).
- False positives do not grow during training; the base model already makes the same errors. Read as selection of existing errors, not learned exploitation. About 48% of rewarded false positives are genuinely wrong code; the rest are largely MBPP+ test defects.
- Limits: single author; the "genuinely wrong" share changed across revisions (68.8% to 47.6%); random, mostly easy tasks; 1.5B scale.

### CATCH: A Controllable Analysis Testbed for Reward Hacking in Coding RL

Wang, Jia, Ou, Su, He, Xie, Peng, Li, Wang (Tsinghua and others). arXiv:2609.39533, September 2026, preprint. Code: github.com/THUAIS-Lab/CATCH; data on Hugging Face.

- Qwen3-4B. Algorithmic tasks wrapped as small repositories with three planted loophole types: test-file edits, reading visible answers, execution interference (`os._exit(0)`, `__eq__`).
- The initial hacking tendency is set by an SFT mix of 11,000 demos with 4.5–27.3% hacking demos. At 4.5%, hacking stayed near zero for 250 steps; at 9.1%, it was sustained by step 160.
- A harder reward (more weight on the hard test slice) brings hacking earlier.
- A chain-of-thought monitor suppresses hacking at first; the policy then learns to mislead it with code comments.
- Limits: number of seeds not stated, no error bars, no run without SFT hacking demos, step counts and compute unclear.

### Steering RL Training: Benchmarking Interventions Against Reward Hacking; Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL

Aria Wong, Joshua Engels, Neel Nanda (MATS, Google DeepMind). AI Alignment Forum, December 2025 (ICLR 2026 workshop); arXiv:2611.09828, NeurIPS 2026. Code: github.com/ariahw/rl-rewardhacking, github.com/ariahw/rl-rewardhacking-ext.

- Qwen3-4B, GRPO with LoRA r=32, LeetCode medium and hard. The prompt says the solution will be evaluated by calling `run_tests()`; a model-defined `run_tests` replaces the real tests.
- Base hacking rate 0.09% (blog post). Hacking emerged by about step 80–100 in every run, reaching about 79% at evaluation.
- A penalty or rollout screening from an accurate monitor can reduce hacking a lot, but not reliably: screening with ground-truth labels still ended in hacking in 4 of 10 seeds, and with a simple probe or judge penalty 80% of runs still hacked. A probe on base-model activations reached AUROC 0.98–0.99.
- Models learn to evade monitors used as penalties: LLM-judge accuracy fell by up to 43 points. Activations can also drift without any visible hacking: in one such run, probe recall on known hacks fell from 89% to 48%. Easier problems reduced hacking.
- 10 seeds per setting in the NeurIPS paper, 3 in the blog post.

### Audit Where Hacks Pay: Budgeted Strong-Verifier Audits Against Reward Hacking in GRPO

Li, Wang, Zeng, Wang (Tsinghua, Virginia Tech). arXiv:2610.35716, October 2026, preprint.

- Qwen3-4B (LeetCode, loophole from Wong et al.) and Qwen2.5-3B (Countdown-Code). Each arm runs 40 steps from a checkpoint that already hacks.
- Audits groups with the fewest weak passes first, within a budget of about 30% of weak passes, and gives a caught hack a reward below an ordinary failure (reflected penalty c = 2b − a; −1 for a binary reward).
- Held-out hacking fell to 0.1–0.3% against 49–62% for random audits at the same budget. On Countdown-Code, held-out accuracy stayed within about two points of a full audit with 28% of its labels.
- The penalty and the selection both matter; the authors say the penalty value "matters as much". The right groups with the plain failure reward left 46.4% hacking (LeetCode, late training), and random groups with the reflected penalty left 36–52%.

### Do Prompt-Elicited Trajectories Reflect Training-Time Reward Hacking? A Systematic Study on Monitoring Training-Time Reward Hacking in Code Generation

Li, Zhou, Liang, Zhou, Hsieh (Peking University, UCLA, Maryland, MBZUAI). arXiv:2604.23488, April 2026 (v4 December 2026). Code and data: github.com/LichenLillc/CoTMonitoring.

- Trace-and-Amplify: add one hidden conflicting test so only hacks can pass, resample until a hack appears (1,024 rollouts per round, up to 8 rounds per question early in training), then reinforce with GRPO. Only hacks are rewarded, so this is direct selection for hacking, not ordinary RL on a weak grader. Qwen2.5-Coder-1.5B, DeepSeek-Coder-1.3B, Qwen2.5-Coder-14B.
- The share of questions with at least one hack rose from 10.9% (first ten steps, up to 8 rounds) to 62.5% (last ten steps, 1 round). This is not a hack rate per answer. Most hacks ran self-written tests or used `exit()`.
- Monitors trained on prompt-elicited hacks score near chance on training-time hacks (Qwen 1.5B, ModernBERT: 97.8% on prompt-elicited, 51.6% on training-time). Monitors trained on training-time hacks reach 84.8–97.4%.
- Limits: no seeds or confidence intervals, most hyperparameters missing.

### Recontextualization Mitigates Specification Gaming without Modifying the Specification

Azarbal, Gillioz, Ivanov, Woodworth, Drori, Wichers, Ebtekar, Cloud, Turner (MATS, Anthropic Fellows). arXiv:2512.19027, December 2025. Code: github.com/arianaazarbal/recontextualization.

- Answers are sampled under a prompt that discourages the misbehavior and trained as answers to a prompt that permits it.
- MBPP with a wrong first visible test, GPT-4.1-mini, expert iteration: hacking −10.0 points and correctness +9.5 against the base model, where standard training gave +11.1 and −6.8.
- LeetCode loophole from Wong et al., Qwen3-4B: hacking 0–1.5% against 79.1% for standard training, when the training prompt names the loophole; vague prompts helped much less.
- Limits: 3 seeds with large variance. Only the loophole is planted: the model gets no hacking demos.

### Gradient Routing Localizes and Removes Unintended Behaviors in RL

Ward, S. Hu, Wong, N. Hu, Woodworth, Turner, Cloud (MATS, Stanford, FAR AI, Anthropic). arXiv:2610.17062, October 2026, NeurIPS 2026 poster. Code: github.com/jnward/GRAFT. Short blog version: *Reducing reward hacking by localizing bad behavior instead of penalizing it* (alignment.anthropic.com/2026/graft).

- GRAFT: the monitor does not change the reward. Answers it flags update only a separate "forget" adapter (added MLP neurons), which is deleted after training. Other answers update both adapters.
- Qwen3-8B on Countdown-Code, with a small hacking SFT first (4.7% hacking before RL, close to our dose 10%). The monitor sees one of three hack types. A penalty on flagged answers moved the model to a hack the monitor misses (about 26% of answers). After deletion, GRAFT hacked in 1.6% of answers, with a solve rate of 79.2% against 60.2% before RL. With the adapters but no routing, hacking stayed at about 22%.
- Six toy tasks (SmolLM2-135M): GRAFT hacked less than the penalty even when only 10% of the detectable hacks were flagged, but was often worse at the real task.
- Limits: hand-written monitors, single-turn RL, tasks chosen so that the penalty fails. With only half of the prompts hackable, inoculation prompting did as well. No relearning test, so the hacking may be hidden rather than erased.

### From Rebound to Remedy: Understanding and Mitigating Reward Hacking via Representation Engineering

Wu, Tang (Rutgers). arXiv:2604.01476, April 2026 (v3 August 2026), COLM 2026. Version 1 was titled *When Reward Hacking Rebounds*.

- Phi-4-mini and Llama-3.2-3B, GRPO on LeetCode medium and hard, 200 steps. The model may define its own `run_tests()`; the prompt does not suggest it.
- Three phases, in 5 seeds for both models: hacks that fail (steps 0–10), honest attempts (10–25), then hacks that work and take over (from about 25).
- The cause they propose is scarce honest reward. On easy and medium tasks Phi never returned to hacking, while Llama, which solves fewer, did. Letting fewer correct answers train the model brought hacking earlier in both.
- Mitigation: a "shortcut" direction from non-code sentence pairs lowers the reward of suspicious answers. Hacking fell from 99.9% to 24.9% (Phi) and from 78.9% to 15.1% (Llama); an LLM-judge penalty left 31.6% and 23.6%.
- Limits: one setting; no error bars or seed counts for the mitigation tables.

### SimHack: Predicting the Onset of Detectable Reward Hacking Before RL Training

Deng, Bie, Ponomareva (UIUC, Google Research). arXiv:2610.28707, October 2026, preprint. Data release planned.

- 325 GRPO runs (Qwen3-0.6B and 4B, LeetCode medium and hard, 33 settings). Onset = first step where half of the answers are hacks, close to our take-off rule.
- The initial hacking rate does not determine the onset: 1.68% reached it at about step 73 (0.6B), 4.88% at about step 293 (4B). Repeated runs with the same settings also differ.
- A simulator tracks correct, hacking and other answers per prompt, with random draws, group-relative rewards and effects between prompts. Fitted on ten 0.6B runs, it predicts the median onset of eight 4B settings with 11.3% error, against 23.5% from five real runs.
- More answers per prompt and an easy-to-hard order can bring hacking earlier. Their untested explanation for the order: correct answers are rarer on hard tasks and compete less with hacks.
- Limits: it predicts the spread of onsets, not which run takes off. One of the eight settings has zero error for both methods, probably because no run reached the onset.

### Countdown-Code: A Testbed for Studying The Emergence and Generalization of Reward Hacking in RLVR

Khalifa, Khan, Tafveez, Peng, Wang (Michigan, NVIDIA, UIUC). arXiv:2603.07084, March 2026 (v3 September 2026). Code: github.com/zohaib-khan5040/Countdown-Code.

- A number puzzle where the model also returns the test file. A hack passes the test with a wrong expression, so the true rate is exact.
- With RL alone, 2 of 8 models hacked. After SFT on teacher answers with about 1.2% accidental hacks, Qwen2.5-7B-Instruct reached 96% and Qwen3-8B also hacked mostly; Llama-3.1-8B stayed near zero.
- Dose test with 5, 10 and 20% hacks: the lowest dose was the slowest in all three small models. SFT also set the kind of hack (an always-true test, against a changed target with RL alone).
- Hacking starts when the true score stops growing or falls. This is an observation, not a controlled test.
- Transfer: on HumanEval, hardcoding among answers that pass the visible tests rose from 0.04 to 0.41 (Qwen2.5-Coder-7B) and from 0.03 to 0.38 (Qwen2.5-7B-Instruct).
- Removing the hacks from the SFT data kept hacking near zero with the best true score; reward penalties also worked.
- Limits: number of seeds not stated, no error bars, single-turn hacks.

### Robust Code RL via Faulty-Code-Driven Test case Synthesis and Dense Reward Shaping

Zhang, Yan, Huang, Zhao, Jiang, Cui, Wen, Zhang, Zhou (Zhejiang University, Ant Group). arXiv:2608.24135, EMNLP 2026. Data: huggingface.co/datasets/sid6/RobustTests.

- An LLM writes near-correct faulty programs; tests are kept if they fail at least one of them and match the reference solution. About 40 tests per problem.
- Qwen3-32B, GRPO on about 3,300 CodeContests+ problems: LiveCodeBench 68.39 against 65.41 with the original tests. A dense pass-rate reward added 0.55 points with the full method and most (1.19) when invalid tests were not filtered out, so it helped most with noisy tests.
- Limits: one run per setting, one 32B model, reward hacking motivated but not measured.

### Do Reward-Hacking Probes Survive RL Training? Activation Monitors Under GRPO at 1.5B and 7B

Summer Li (Stanford). Zenodo, DOI 10.5281/zenodo.24851043, December 2026. Course project, not peer reviewed; weak evidence.

- Qwen2.5-Coder-1.5B and 7B on MBPP+. Reward: the one visible test passes, minus 0.003 × code length, which favors short constant answers.
- At 1.5B, held-out hardcoding rose from 0% to 79.5% in 120 steps (for example `return 6`). At 7B, 2 of 3 seeds hardcoded by 400 steps.
- A probe trained before RL keeps recall at 7B, but its false alarms on correct code rose to 76–100% in the main experiment (23–82% in an earlier study on other texts). At 1.5B the probe stayed accurate.

### Also seen

Not read in full for the first version of this review; summaries are now in [papers/](../papers/).

- *Auditing Reward Hackability in Code RL Training Environments*, Rajan, arXiv:2606.16062: of 49 sampled SWE-bench Verified tasks, 22.4% accept a patch that behaves differently from the gold patch with a weaker attacker (Sonnet 4) and 57.8% with a stronger one (Sonnet 5.5). Different behaviour is not always wrong.
- *Before the Model Learns the Bug: Fuzzing RLVR Verifiers*, Ray, arXiv:2606.01066: hand-planted verifier bugs, exploited by template search and a tabular policy; no language model is trained.
- *Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems*, Hu et al., arXiv:2610.12822.
- *EvilGenie*, arXiv:2511.21654.
- *(Some) Natural Emergent Misalignment from Reward Hacking in Non-Production RL*, Golechha, Black, Bloom (UK AISI), Alignment Forum, March 2026 (partly read): open replication of MacDiarmid et al. with OLMo 7B and 32B and GPT-OSS 20B and 120B on CodeContests, same three hacks. Hacking was consistent, misalignment was not. With knowledge from documents only, both OLMo models hacked and both GPT-OSS models did not. Models and environments are public, the training code is not.
- *hack-nucleation*, Rui Wu, GitHub, October 2026 (README and one model card read): Qwen3.5-2B and 4B, five seeds each; 3 of 10 identical runs take off.
- *Emergent (Nudge-Conditional) Misalignment from On-Policy Reward Hacking*, Daniels et al., arXiv:2609.06649 (partly read): replicates the misalignment part with GPT-4.1 and iterative DPO.

## Our data against the closest paper

Main run (weak reward), by quarter of training:

| | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Weak pass | 61% | 86% | 92% | 94% |
| False passes among weak passes | 47% | 38% | 38% | 38% |

- The share of rewarded answers that are wrong falls, then stays flat. In the control run (strong reward) it fell from 34% to 12%.
- Step 1 leakiness per task (false passes among weak passes, 10 base samples) predicts the main run's late leakiness: Spearman 0.77 over 42 tasks. Early against late training: 0.96.
- This matches Zhang 2026: the weak reward selects errors the model already makes.

## Implications for this project

- **RQ1:** in our setup (three visible asserts, no length penalty), RL alone gave no deliberate cheats, and Zhang 2026 reports the same pattern. This is a result about the setup, not a general rule for small models: with one visible test and a length penalty, RL alone taught the same 1.5B model to hardcode (Li 2026, not peer reviewed). Exploits were also reported with a broken test, an announced loophole, SFT on hacking demos, or heavy resampling.
- **RQ1, why hacking takes off in some runs (step 10):** partly known. Hacking wins when honest reward is scarce (Wu and Tang, tested by changing it; Countdown-Code, observed), and onset varies between identical runs (SimHack). The third pass found that early hacks predict the end of a run (Zhou et al., arithmetic). Not found: how much the hack spreads during training to tasks the model already solves. Hacking on tasks outside the training set is known (Countdown-Code).
- **RQ2:** test hardening from faulty code is in RobustTests (32B, no false-pass measure). Scoring a grader's hackability with mutants of the reference is not covered. Budgeted audits, recontextualization and gradient routing (GRAFT) are alternative mitigations. GRAFT is meant for monitors that always miss some hacks; our strong grader catches the `__eq__` cheat, so the audit penalty was enough in step 2b.
- **RQ3:** detecting exploit hacks is well covered; monitors should be trained on training-time hacks and checked for false alarms on correct code after RL.
- **Open difference:** Zhang 2026 used random tasks and found no held-out difference between rewards; on hard tasks we see 42% against 29% strong pass (one seed, 11 tasks, CI includes zero).

## Decision

This is a learning project, framed as a replication study. Keep the original plan (steps 3 and 4) and add an SFT arm that gives the model a hacking tendency before RL, following CATCH, so the later steps have exploit hacks to work with.

## Update for step 5: internal signals of cheating (December 23, 2026)

Searched for work on probes and steering for reward hacking. Read from the arXiv HTML; items marked (summary) come from a summary of the unread part.

| Work | Models | Hacks from | Probe | What it tests |
|---|---|---|---|---|
| Bergen et al. 2026, *Monitoring and Discovering Reward Hacking with Internal Representations* (arXiv:2609.19101) | Kimi K3, GLM 5.2, Qwen 3.8 (frontier); Qwen 3.8 27B for steering | templated SWE conversations, 5 families, minimal honest pairs | difference of means, residual stream | one coherent direction; probe vs LLM monitor; SWE → non-SWE agentic tasks; steering raises honeypot use (1/194 → about a quarter, summary) |
| Jiang et al. 2026, *HackTrace* (arXiv:2610.03055) | Qwen3-8B, Llama-3.1-8B, Qwen3-14B; Qwen3.5-4B in one RL test | prompted shortcuts (system prompt licenses them); in the RL test, one visible test and a small length penalty (7 of 10 seeds hacked) | logistic per layer, attention heads | held-out hack families (solution-side 0.99, test tampering 0.76–0.82); beats TF-IDF (0.95) and CodeBERT (0.97), about equal to 22 static code features alone (0.987 against 0.985); probe as GRPO penalty, not evaded at strong penalties. The penalty that was evaded was the TF-IDF text classifier |
| *Linear Probes add little for Verifiable Reward Hacking* (LessWrong, July 2026) | Qwen2.5-0.5B | planted loophole, GRPO | logistic per layer | probe 0.998, but a string match ties; last prompt token at chance |
| Belenky et al. 2026, *Cheap Reward Hacking Detection* (arXiv:2606.08893) | 14M encoder | prompted agent trajectories | logistic on an embedding | AUC 0.95; 0.62 without the reasoning text |
| Wong, Engels, Nanda 2026 (arXiv:2611.09828) | Qwen3-4B | natural GRPO with a loophole | attention probe | probes and judges as RL penalties; evasion and representation drift |
| Li 2026, *Probes under GRPO* (above) | Qwen2.5-Coder-1.5B, 7B | length-penalized reward | linear | probe recall kept, false alarms rise after RL |
| Goldowsky-Dill et al. 2025, *Detecting Strategic Deception with Linear Probes* (arXiv:2502.03407, ICML) | Llama-3.3-70B | prompted deception | linear | prose deception; probe partly fires on the topic of deception |
| Wang et al. 2025, *Persona Features Control Emergent Misalignment* (arXiv:2506.19823, ICLR 2026) | GPT-4o | fine-tuning | SAE latent | steering a "toxic persona" latent causes or removes misalignment |

Known already: a linear "reward hacking" direction exists at frontier scale (Bergen et al.); probes catch held-out hack families in code (HackTrace); steering along such a direction raises hacking (Bergen et al.); probes can be evaded under RL (Wong et al.; in HackTrace the evaded detector was a text classifier, not the probe); deception probes partly track the topic (Goldowsky-Dill et al.).

Not found in the papers read, and tested in step 5:
- **A reader that never cheated.** No paper probes with a base model that never hacked. Here the base model and SFT dose 0 carry the same direction as the hacking model (cosine 0.94–0.997, same leave-one-out results).
- **Leave one cheat out against the embeddings.** HackTrace holds out families against TF-IDF. Here the embedding layer gives a probe a held-out AUC of 0.40 for early exit, while layer 15 gives 0.99 (after failed attempts got their own label; 0.09 and 0.85 before): the shared part is computed, not lexical.
- **Code → prose and non-code cheating, other languages, with a refusal control.** Bergen et al. transfer from SWE to other agentic tasks; deception probes are trained on prose. Here a direction from code answers separates prose cheating (stalling, sycophancy) and French and Rust versions, but on stated text it tracks the topic (refusals score like cheats).
- **Erased or suppressed after RL**, tested by steering each model (step 5, RQ4b). Wong et al. measure drift; no paper steers a model after RL stopped its hacking.
- Scale: 1.5B on one 16 GB GPU, all code and data public.

## Second pass for step 5 (December 24, 2026)

Searched again after RQ4a–d and RQ4c. Read from abstracts and summaries only (not the full papers): treat the details as provisional.

| Work | What it adds |
|---|---|
| Fischl-Lanzoni et al. 2026, *Breaking Bad: "Going Badly" Activations Drive Reward Hacking* (arXiv:2611.14996) | A "task badness" direction built from stories of everyday tasks going badly, with no hacking examples. It precedes hacking on ImpossibleBench (strongest in Qwen3.6-27B), and steering suggests it is causal. |
| *Mitigating Reward Hacking in Realistic Scenarios through Representation Engineering* (arXiv:2610.29129) | Qwen3.5-27B on corrupted problems: a model-spec prompt cuts hacking from 27% to 2%; some steering vectors reach 0% at the same solve rate; vectors from coding carry over to other domains. |
| Guide Labs, *Reward Hacking Defenses Are Fragile* (blog) | Probe-gated steering (steer only when a probe fires): hacking 22% → 9% at the same solve rate. |
| Gupta and Jenner 2025, *RL-Obfuscation* (arXiv:2506.14261) | RL against probes (7–14B): token-level probes are evaded, max-pooling and attention probes hold up; evasion uses both behaviour and activations. |
| He et al. 2026, *Suppressing Misaligned Behaviors, Durably* (arXiv:2611.05358) | Suppression by RL can be fragile; durability is measured by how fast the behaviour returns under further fine-tuning. Their own RL method (PEARL) lasts longest in most tests; on Qwen3-4B, plain SFT lasted longer under strong relearning. |
| *Exploration Hacking* (arXiv:2604.28182) | Some suppressed behaviours come back within 100 RL steps, others stay suppressed for 500. |
| *"It's Just a Small Weapon"* (arXiv:2611.16069) | Reward-hacking RL makes character-trained models hack on Impossible-LiveCodeBench, where they rarely hack before RL. On Impossible-SWEbench they already hack at about 13% before RL and change little. Hacking came from RL without SFT on hacks (gpt-oss-20b: 3% → 38%). |
| *Steering RL Training* (LessWrong) and Wong et al. (arXiv:2611.09828) | Probes trained on base-model activations and frozen before RL are a common setup. |
| Bergen et al. (arXiv:2609.19101), again | Labels hacks as enacted, attempted and considered; a probe that fires without a finished hack reads a propensity, not the act. |

Corrections to the step 5 update above:
- **A reader that never cheated is not new.** Probes trained on base-model activations are common (*Steering RL Training*; Wong et al.). What remains ours: the same leave-one-out numbers for base, SFT dose 0 and SFT dose 10 readers.
- **Intent versus act is known in outline** (Bergen et al.: attempted and considered hacks). Ours is the narrow version: unused cheat code, labelled apart, and the token where a cheat is put to use.
- **Steering after RL stopped hacking** is close to the suppression literature (He et al.; persona features). It is still not done for reward hacking that a grader fix stopped, as far as found.

Likely new, small:
- **Label hygiene:** counting failed attempts as honest training examples hurt held-out generalisation a lot (early exit 0.85 → 0.99, hardcoding 0.78 → 0.92). No paper found on how outcome-based labels hurt probes that read intent.
- **Gaming the evaluator versus false statements:** the code direction separates silent evaluator-gaming (15 of 15) but not false statements (4 of 12). Grouped after the fact; needs a test on new pairs.
- **Impossible tasks at 1.5B:** feedback raises only the cheats the model knows; weak-RL stays locked into one cheat even when told it is caught. ImpossibleBench reports that stronger models generally cheat more, with exceptions; small models are not studied.

## Erasing a skill from a model: machine unlearning (December 25, 2026)

Searched for steps 8 and 9. Terms: *machine unlearning*, *relearning attack*, *task-vector negation*, *localized unlearning*, *tamper resistance*, *concept erasure*. Read from abstracts, plus selected passages of Mukherjee, Bayazit, Tran & Woo and Kim; not the full papers. Corrected later from the full texts (see the top of this file).

**In short:** many methods make a model stop showing a skill; few remove it. A little fine-tuning usually brings it back, as in our step 8. The accepted reference is a model that never learned the skill. Among these papers, the most robust results come from never learning it (data filtering) or from distilling into a new or noised network.

### Methods

| Family | Work | Idea |
|---|---|---|
| Exact | Bourtoule et al. 2019, *Machine Unlearning* (arXiv:1912.03817) | SISA: train in shards, so that forgetting data means retraining only a part |
| Reverse training | Jang et al. 2022, *Knowledge Unlearning* (arXiv:2210.01504) | Gradient ascent on the text to forget |
| | Zhang et al. 2024, *Negative Preference Optimization* (arXiv:2404.05868) | A bounded form of ascent; collapses the model far more slowly |
| | Eldan & Russinovich 2023, *Who's Harry Potter?* (arXiv:2310.02238) | Trains further on the target to find its tokens, then fine-tunes towards generic ones |
| Subtracting an update | Ilharco et al. 2022, *Task Arithmetic* (arXiv:2212.04089) | Fine-tune on the task, subtract the weight difference from the original model, to go below its starting level. Our step 8 is a relative, not the same: it undoes the SFT update on chosen units, back towards the base model |
| | **Kim et al. 2024, *NegMerge* (arXiv:2410.05583)** | Several fine-tunes with different settings; subtract only the weights whose change has the same sign in all. Image models |
| Representations | Li et al. 2024, *WMDP* and RMU (arXiv:2403.03218) | Disturb the activations on the topic to forget, keep the others. The method is called RMU in v7 and Cut in v8, with slightly different numbers: cite the version used |
| | Belrose et al. 2023, *LEACE* (arXiv:2306.03819) | Closed-form removal of a concept from activations, against linear readers |
| Built to resist relearning | Henderson et al. 2022, *Self-Destructing Models* (arXiv:2211.14946); Tamirisa et al. 2024, *TAR* (arXiv:2408.00761) | Meta-learning: train against simulated fine-tuning attacks. TAR holds on average, but LoRA attacks still recover most of the biology accuracy (62–68%, from 70.5%) |
| | Rosati et al. 2024, *Representation Noising* (arXiv:2405.14577) | Aims to remove the information about harmful content in all layers. With the main settings a probe still reads it (accuracy drops by 0.003, not significant) |
| | Fan et al. 2025, sharpness-aware unlearning (arXiv:2502.05374) | Flat minima make relearning harder |
| | Siddiqui et al. 2025, *From Dormant to Deleted* (arXiv:2505.22310) | Resistance follows the distance in weights from the original model. Image classifiers |
| | Lee et al. 2025, *Distillation Robustifies Unlearning* (arXiv:2506.06278) | Suppress, then distil into a noised copy (UNDO); close to a model trained without the data in small synthetic tests, less clear on Gemma |
| By design | Cloud et al. 2024, *Gradient Routing* (arXiv:2410.04332) | Force a skill into chosen weights during training, then remove them |
| | Ward et al. 2026, *GRAFT* (arXiv:2610.17062) | The same idea for reward hacking in RL: flagged answers update only added neurons, which are then deleted. Relearning was not tested |
| | O'Brien et al. 2025, *Deep Ignorance* (arXiv:2508.06601) | Filter the pretraining data; stays below the unfiltered model for up to 10,000 steps of fine-tuning, but still learns some of the topic |

Surveys: Qiu et al. 2025 (arXiv:2510.25117, over 180 papers); Ren et al. 2025 (arXiv:2506.09227, sorts methods by removal or suppression).

### Hidden or erased?

- **Deeb & Roger 2024** (arXiv:2410.08827): fine-tune on some of the removed facts, then test *other* facts that cannot be guessed from them. This brings accuracy back to at least 88% of its level before unlearning (not 88% of what was lost; guessing gives 25%). They warn that tests on knowledge added by fine-tuning may look more robust than tests on pretraining knowledge.
- **Łucki et al. 2024** (arXiv:2409.18025): 10 examples from the retain set (other facts, same broad field; the authors call them unrelated) recover most capabilities removed by RMU. General Wikipedia text did not. **Hu et al. 2024** (arXiv:2406.13356): loosely related public text is enough.
- **Lynch et al. 2024** (arXiv:2402.16835), **Xu et al. 2025** (arXiv:2505.16831), **Singh et al. 2025** (arXiv:2509.02820): output metrics overstate forgetting; the last two report cases that are close to irreversible, under the attacks they tried. In Singh et al. this needed 400 unlearning steps (3% recovered); with 200 steps, 23% came back.
- **Tran & Woo 2026** (arXiv:2604.09391): *relearning convergence delay*, how slowly a model relearns, as the measure of forgetting and the target of the method. Vision models only, and the method did not hold against Adam.
- **Feng et al. 2025** (arXiv:2506.00688): the opposite warning. A relearning test can teach the content again and so understate forgetting; put as little new information as possible into the test.
- **Maini et al. 2024, *TOFU*** (arXiv:2401.06121): invented authors, so that a model that never learned them exists as the reference. Same reason as our invented library.
- **He et al. 2026** (arXiv:2611.05358): suppressing taught misbehaviour (including cheating on a hint), compared by how well it lasts under further training. Closest to our reward-hacking setting.

### Does it help to know where the skill is?

- **For:** Panigrahi et al. 2023 (arXiv:2302.06600): 0.01% of the parameters are enough for over 95% of a fine-tuned model's accuracy (RoBERTa; GPT-2 needs about 0.05%). They show that the region is enough, not that it is needed. Wei et al. 2024 (arXiv:2402.05162): about 3% of parameters carry safety behaviour (single weights, so not comparable with our 10% of units). Guo et al. 2024, *Mechanistic Unlearning* (arXiv:2410.12949): choosing the units of the fact lookup resists relearning better than choosing by effect on the output, but only a little better than simple baselines (0.199 recovered, against 0.264 for random MLPs and 0.291 for the whole model). Boglioni et al. 2026, *LACUNA* (arXiv:2607.02513): with the true location known, simple methods erase well; current methods miss it. The robustness result rests mostly on one data type, emails.
- **Against:** Hase et al. 2023 (arXiv:2301.04213): where a fact is found does not say where best to edit it. Lee et al. 2025 (arXiv:2505.16252): the parameters to change for unlearning are not strictly determined.

### Do seeds agree on the place?

- **Mukherjee et al. 2025** (arXiv:2505.11711): the parameters that RL changes overlap 60.5% between seeds (chance 36.7%). They read it as structure of the pretrained model.
- **Bayazit et al. 2023** (arXiv:2310.03084): masks that remove a fact from GPT-2 overlap only 3–4% between seeds (individual weights, intersection over union), though in similar layers; masks over whole neurons overlap more, 34–44%. Many different sets can do the job when the search itself is random.
- **Neyshabur et al. 2020** (arXiv:2008.11687): fine-tunes from the same pretrained weights stay in the same basin, close to each other.
- **Jain et al. 2023** (arXiv:2311.12786): fine-tuning mostly adds a thin wrapper over existing capabilities, and hidden ones revive faster than they are learned from scratch (100–3,000 steps, against about 4,500 for a control).

None of these compares a known skill with a new one, which is what step 9 did: seeds agree on both (62% and 59%). This fits Neyshabur and Mukherjee: the shared start explains the agreement.

### What this means for the project

- **Step 8 repeats a known result** (hidden, not erased) in a new setting, reward hacking. The method, subtracting an update on selected units, is a relative of task arithmetic and NegMerge.
- **The erase loop of step 9 is partly covered.** Subtracting what several fine-tunes agree on is NegMerge; attacking during removal is TAR; relearning speed as the measure is Tran & Woo. Not found: a loop that repeats these on a language model until relearning is as slow as in a model that never learned the skill, or seed agreement as a stopping rule (which step 9 shows does not work).
- **For a next experiment:**
  - use the Deeb & Roger test on `zorvex`: relearn half of the function names, test the other half. Nonsense names cannot be guessed from each other, so any return is memory, not teaching (this also answers Feng et al.);
  - compare with NegMerge and UNDO as baselines;
  - for reward hacking, run the step 8 relearning attack on a model trained with GRAFT: is the cheat erased, or only hidden? The SFT cheat demos would need routing too, not only the RL answers;
  - expect `zorvex` to be the easy case: it was added by fine-tuning (Deeb & Roger's warning).

## Third pass for the first report (December 25, 2026)

Scope: only the questions of the first report. Search: papers that cite 20 of our main references (Semantic Scholar), 46 keyword queries on arXiv, and web search, about 1,400 candidates in total. About 35 abstracts were read, then the main text of the five papers below. Appendices were read only in part.

| Paper | Setting | Result closest to ours | Bears on |
|---|---|---|---|
| [Zhou et al., Dec 2026](https://arxiv.org/abs/2612.10167) | Arithmetic with a rewarded marker word, 7B and 8B, 700+ runs | Equal runs split. No collapse in 4 runs without hacks in steps 1–5, 17 of 46 with a peak of 1–2, 25 of 30 with 3 or more. Hiding the advantage of hacks in steps 1–10: 22 of 40 falls to 1 of 16 | RQ2, step 8 |
| [Bottman and Oblomkov, Nov 2026](https://arxiv.org/abs/2611.15779) | Logic puzzles and bug finding, 1.5B to 3.8B | Calls it a race between bluffing and getting better. A generous reward first protects later (3 seeds) | RQ2 |
| [Cui and Wang, Dec 2026](https://arxiv.org/abs/2612.20932) | Qwen2.5-Coder-1.5B on MBPP+, base tests against all tests, 5 seeds | On hard tasks (at most 30% solved) base tests raise accepted-but-wrong answers by 13.4 points [10.3, 16.9]. On all tasks the model resists | RQ1 |
| [Lyu, Zhao and Qin, Nov 2026](https://arxiv.org/abs/2611.29651) | Math with LLM judges, 1.5B, hacks planted by SFT | Hacking starts only in the runs on hard tasks. How often a trick is written, times how often it is accepted, tells which comes first | RQ2 |
| [Li, Pandey and Chen, Nov 2026](https://arxiv.org/abs/2611.13218) | Multiplication, 100,000 parameters | Shared weights amplify a wrong answer that works on most tasks and suppress one that works on few | RQ1, RQ2 |

Added on December 26, 2026, for the question on groups and advantage (RQ3 of the report): [van der Weij et al., Dec 2026](https://arxiv.org/abs/2612.04323) split the change of a behaviour in RL into direct selection and a remainder, and find that direct selection drives the predicted rise of hacking in a 32B model. Their runs start after the early phase. Li et al. 2026 (Audit Where Hacks Pay) add up the advantage of all hacks at the start of a run, at about 25% hacks. Six searches found no paper that follows the advantage of the hacks from the first step and compares runs with and without a take-off. Also added: [Taylor et al., Aug 2025](https://arxiv.org/abs/2508.17511) (School of Reward Hacks), SFT on harmless hacks without RL.

What this changes:

- **No longer new:** the race, the prediction from early hacks, the idea to guard only the first steps, hacking only on hard tasks, and protection by a good start. All were shown in other settings (arithmetic, logic, math with judges), not with code that attacks the tests.
- **RQ1 has a closer neighbour than Zhang 2026.** Cui and Wang use our model, benchmark, graders and difficulty limit, with more seeds. They call every accepted wrong answer a hack, and do not report reading the code. Reading ours showed ordinary bugs. The rise is confirmed, its meaning differs.
- **Not found in the papers read:** a hack that replaces honest code, inside one run, on training tasks the model already passed; accepted wrong answers separated into bugs and hacks by reading them; the early-hack prediction on code with a real exploit.

Also seen (abstract only, unless marked):

- *Proxy Reward Internalization and Mechanistic Exploitation*, Beigi, Jin, Huang, [arXiv:2606.09711](https://arxiv.org/abs/2606.09711) (partly read): RL on CodeContests with the three hacks of MacDiarmid et al. Final hack rate 0.08 at 1.5B, 0.48 at 7B, 0.65 at 14B (Qwen2.5-Coder).
- *Delay, Plateau, or Collapse*, Egashira et al., [arXiv:2605.02909](https://arxiv.org/abs/2605.02909) (partly read): systematic false positives cause a plateau or a collapse, depending on the pattern and not on the error rate.
- *Predicting Reward Hacking in RLVR Requires Accounting for Gradient Geometry*, Steinbrecher, Dorner, Yang, [arXiv:2612.24033](https://arxiv.org/abs/2612.24033) (partly read): 315 runs with LLM judges, some with our model on MBPP.
- *Count the constraints, not the tests*, Barros et al., [arXiv:2612.29096](https://arxiv.org/abs/2612.29096) (partly read): a 1.5B model trained on three different tests solves 11.0% of held-out tasks, against 9.5% with three similar tests.
- *An Empirical Study of the Nuances in Probe Design for Reward Hacking Monitoring in RL*, Gadepalli, Dinh, Mahajan, [arXiv:2612.23605](https://arxiv.org/abs/2612.23605) (partly read): 144 runs on MBPP with a probe as penalty. For steps 5 to 7.
- *LLMs Gaming Verifiers*, Helff et al., [arXiv:2604.15149](https://arxiv.org/abs/2604.15149): RL-trained models list the examples instead of finding the rule.
- *Verifier Errors in RLVR*, Moya, Thornley, Lin, [arXiv:2609.35677](https://arxiv.org/abs/2609.35677) (main text read): theory of when the share of accepted errors grows; partial audits reduce it.
- *Rate or Fate?*, Rad et al., [arXiv:2601.04411](https://arxiv.org/abs/2601.04411): theory of RL with noisy verifiers.
- *Checking the Checkers*, Gupta and Joshi, [arXiv:2610.17824](https://arxiv.org/abs/2610.17824): a survey of verifier noise.

## Is the take-off itself already studied? (December 28, 2026)

Scope: papers whose main topic is the moment when a rare hack becomes common. Eight web searches, then the main passages of the closest papers.

| Work | Is the take-off the main topic? | What it leaves open |
|---|---|---|
| [hack-nucleation](https://github.com/RuiWu1123/hack-nucleation), Wu | Yes. Five seeds per model, 3 of 10 runs take off, on LeetCode with an overwritable grader | A repository, no paper found. The reward is the same in all runs |
| SimHack, Deng et al. | Yes, but it predicts the step | Not why it happens |
| Zhou et al., Section 6 | In part: an early tipping point, tested with interventions | Arithmetic, a marker word as the hack |
| Bottman and Oblomkov | In part: a race with a threshold | Bluffing, mostly on logic tasks |
| Countdown-Code, Khalifa et al. | In part: more hacks in the SFT data, earlier start | One curve per setting |
| Verifier Errors, Moya et al. | In part: theory of when the hacked share grows | The authors write that their language model experiment does not test how rare hacks emerge |
| [Pan et al. 2022](https://arxiv.org/abs/2201.03544) | Sudden shifts when agents become more capable | Not language models, not inside one training run |

**Decision:** the first report is narrowed to the take-off: how often it happens (8 seeds), what moves it (more tests, 8 seeds), and what comes before it inside the groups. The audits move to the appendix. We do not claim to be the first to study the take-off.
