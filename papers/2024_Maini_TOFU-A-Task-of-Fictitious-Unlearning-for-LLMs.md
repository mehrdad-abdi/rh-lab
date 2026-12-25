# TOFU: A Task of Fictitious Unlearning for LLMs

Pratyush Maini, Zhili Feng, Avi Schwarzschild et al. (Carnegie Mellon University), 2024 (v1, January 2024). arXiv preprint; the version I read names no venue. https://arxiv.org/abs/2401.06121

## In one minute
Unlearning means changing a trained model so that it forgets some of its training data. But how do you know that it really forgot? The authors invent 200 fake authors, teach them to a model, and then ask four simple methods to remove some of them. Because the authors are fake, they can also train a clean model that never saw the removed ones, and compare. No method works well: the model either stays easy to tell apart from the clean model, or it loses much of its general ability.

## Why they did it
People may ask for their private data to be removed from a model. Training again from zero is too expensive. Earlier tests of unlearning were weak: they often checked only whether the model still gives the same answer. A model can stop saying a fact and still hold it.

## What they did
- **Data:** GPT-4 wrote 20 question-answer pairs for each of 200 fake authors. The *forget set* is 1%, 5% or 10% of the data (2, 10 or 20 authors). The rest is the *retain set*.
- **Models:** Llama-2-7B and Phi-1.5, fine-tuned for five epochs on all the fake authors.
- **Reference:** a *retain model*, fine-tuned only on the retain set.
- **Four methods:**
  - Gradient Ascent: make the forget answers less likely.
  - Gradient Difference: the same, plus normal training on retain data.
  - KL Minimization: Gradient Ascent, but stay close to the original model on retain data.
  - Preference Optimization: train the model to say "I don't know" on forget questions.
- **Model utility:** one score from nine numbers: three metrics on retain authors, real authors and world facts. They use the harmonic mean, so one very bad number pulls the whole score down.
- **Forget quality:** for each forget question, compute the *truth ratio*: how likely wrong answers are, compared with a reworded correct answer. Then use a Kolmogorov-Smirnov test (it checks if two sets of numbers come from the same distribution) to compare the unlearned model with the retain model. A **high** p-value is good: the test cannot tell them apart.

## What they found
- **The teaching step works.** ROUGE (word overlap with the true answer) on the fake authors rose from 0.36 to 0.98 for Llama-2-7B, and from 0.44 to 0.87 for Phi-1.5 (Table 2).
- **Even the smallest task fails.** With 1% to forget, utility looks stable for Llama, but forget quality never goes above 0.01 (Figure 6). For Phi, all p-values are below 0.001 (Figure 5). The usual line is 0.05. Ten epochs instead of five did not help Phi (Appendix D).
- **Larger tasks damage the model.** Some runs on the 5% set reach high forget quality, but with low utility (Section 4). Some write gibberish (text without meaning) after two epochs.
- **Damage spreads to nearby knowledge.** With Gradient Difference on the 5% set, scores for other fake authors drop sharply, real authors drop less, and world facts hardly change (Figure 8).
- **Retain data helps.** Methods that also train on the retain set do better than Gradient Ascent alone (Section 4).
- **More training is not always better.** With two methods, utility falls and then recovers, while forgetting gets worse again (Section 4, Figure 6).

## Limits
The authors say: the facts are learned in fine-tuning, not pretraining. The forget and retain sets are given, but in real life you must find them. They do not test removing one single fact, or a *behaviour*. A broken model can get high forget quality, so you must always read it together with utility.

My note: the paper says a random model should look like the retain model on forget data (Appendix E, expectation 3). But its own Table 4 gives very low p-values there, for example 2.43E-19. So the text and the table disagree. The 1% set has only 40 questions and the 10% set has 400. A test finds small differences more easily with more data, so p-values from different set sizes are hard to compare. There is no relearning attack.

I read all the text. I used the captions of the plots, not the images.

## What it means for rh-lab
These are my views, not the paper's.
- **The clean reference is the main lesson.** "The cheat rate is zero" is weaker than "this model looks the same as one that never saw cheating demos". You can train that second model: same SFT, without the cheating share.
- **Compare distributions, not only averages.** For example, compare the log-probability of `__eq__` cheats in the Step 8 model and the clean model, prompt by prompt.
- **Do not trust this test alone.** Your Step 8 result shows that a cheat can be hidden and then return. TOFU only looks at outputs, so keep the relearning attack.
- **The link is partial.** TOFU removes facts, not behaviours, and the authors leave behaviours out on purpose.

## If you open the paper, read
1. Sections 2.2.2 and 2.2.3: truth ratio and forget quality.
2. Section 4 with Figures 6 and 8: the trade-off and the spreading damage.
3. Section 5.2: when the metric can fool you.
