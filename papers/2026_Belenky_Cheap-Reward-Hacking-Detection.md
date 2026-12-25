# Cheap Reward Hacking Detection

Iván Belenky, Joaquín Itria and Steven Johns, 2026 (this summary uses v1, June 2026). arXiv preprint; no venue stated. https://arxiv.org/abs/2606.08893

## In one minute
The authors ask if a very small model can replace an expensive LLM judge for finding reward hacking. They train a 14-million-parameter text encoder (a model that turns text into a vector) on a laptop, then put a linear classifier on top. It ranks hacks about as well as GPT-5.4 and catches more of them at a low false-alarm rate, for a far lower estimated cost. But it mostly reads the agent's written reasoning. Without that text, it becomes weak.

## Why they did it
Running a frontier LLM on every trajectory (full record of an agent's run) is too expensive for live monitoring or RL training. Also, LLM judges depend on the agent's reasoning text, which an attacker could delete or change.

## What they did
- **Data:** Terminal-Wrench, a public set of command-line agent runs. Three groups: 2,386 hacks, 2,376 runs told to hack but not rewarded as hacks, and 2,352 normal successful runs (Table 6).
- **Hacks were requested.** A prompt told the agent to hack. The dataset's makers removed that prompt and used an LLM to rewrite messages that mentioned hacking.
- **Extra cleaning:** the authors dropped another 34.3% of the hack runs, because the agent's text still showed that it had been told to hack (Table 5).
- **Encoder:** 6 layers, trained from scratch. The loss makes the distance between two runs match the difference between their labels. The three labels are: rewarded, hack, told to hack.
- **Detector:** logistic regression on the 128-number vector. No task appears in both training and test data.
- **Baseline:** GPT-5.4 as a judge, with the dataset's released prompt.

Note the word "probe": it reads the authors' own text encoder, **not** the activations of the agent that wrote the code.

## What they found
- **It matches the judge.** AUC (1.0 is perfect ranking, 0.5 is chance) was 0.9467 for the probe and 0.9510 for the judge. With 5% false alarms, the probe caught 83% of hacks and the judge 71% (Table 11). These rows use different test sets. On the same 442 runs, the probe had AUC 0.9650 and caught 91% (Table 12).
- **It depends on reasoning text.** With the reasoning removed at test time, AUC fell to 0.6213 (Table 8).
- **Actions alone carry a weak signal.** A new encoder trained without reasoning text reached AUC 0.7631 and caught 23% of hacks at 5% false alarms (Table 9).
- **Early steps matter most.** About 54% of the signal is in the first 20% of a run. Often the agent first inspects the checker, then exploits it (Section 4.3).
- **It is easy to attack.** Changing one token moved the hack score from 0.003 to 0.877 on an artificial sequence (Section 4.4). When an LLM rewrote the reasoning in neutral words, 7 of 30 detected hacks escaped (Section 4.5.1).

## Limits
The authors say: the encoder is fragile to small attacks, it relies on text that an attacker could rewrite, and the data come from only three agent models. The cost gap ("four orders of magnitude", about 10,000 times) is a rough estimate, not a measurement. They did not check by hand a random sample of the data they used to tune the cleaning step.

My note: Only the hack class passed through the LLM rewriting step. So the encoder may partly detect rewritten text, not hacking. I did not find a test for this. It would also fit the big drop when reasoning is removed. I also found no simple word-count baseline on the cleaned data. This matters, because the authors say a bag-of-words classifier reached AUC of about 0.97 on the original, uncleaned hack runs.

## What it means for rh-lab
These are my views, not the paper's. The link is moderate: these are long terminal runs, not short MBPP functions.
- **Same trap as Step 5.** A high AUC can come from a side feature: here maybe rewriting style, in your case code size. Always report a simple text baseline next to the probe.
- **A small text classifier is a cheap baseline.** Compare it with your activation probe and your LLM judge. If it does as well, your probe may not show anything about the model's internals.
- **Test with parts removed.** Remove comments, or rename variables, and score the same code again. This is a quick way to see what your judge and probe really read.
- **Do not use such a detector as an RL reward without tests.** One token can change its score, so RL may find that shortcut. The paper does not test RL.

## If you open the paper, read
1. Sections 4.2.2 and 4.2.3: what happens without reasoning text.
2. Section 4.6 with Tables 11 and 12: the fair comparison with the LLM judge.
3. Section 3.1-3.2: how leaked hints were found and removed.
