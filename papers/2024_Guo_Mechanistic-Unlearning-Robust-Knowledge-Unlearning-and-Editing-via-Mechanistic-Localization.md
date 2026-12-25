# Mechanistic Unlearning: Robust Knowledge Unlearning and Editing via Mechanistic Localization

Phillip Guo, Aaquib Syed et al., 2024 (this summary uses v2, December 2024). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2410.12949

## In one minute
You want to remove or change a fact inside a language model. Does it matter which parts of the model you train? The authors say yes, if you choose the parts well. Training only the layers that *look up* the fact gives changes that survive new question formats much better. Training the parts that most affect the *output* often works no better than training the whole model, and those changes are easier to reverse.

## Why they did it
Unlearning often hides knowledge instead of removing it. A new prompt format or a little retraining brings it back. Earlier work (Hase et al., 2023) also doubted that localization (finding which parts matter) helps editing. The authors think the problem is the type of localization, not the idea itself.

## What they did
- **Models:** Gemma-7B, Gemma-2-9B and Llama-3-8B. Most results are averages over the three.
- **Facts:** a sports set (1,567 athletes and their sport) and CounterFact (general facts). They edited 16 or 64 facts, or all athletes of one sport.
- **Output tracing (OT):** causal tracing and attribution patching. These pick parts by their effect on the final answer.
- **Fact lookup (FLU):** the authors' choice. For sports, they pick the MLP layers where a probe (a small classifier on activations) quickly becomes able to read the correct sport. For CounterFact, they pick MLPs that feed the parts which write out the answer.
- **Baselines:** the whole model, all MLPs, random parts, random MLPs.
- **Edit:** fine-tune only the chosen parts. The loss teaches the new false answer, and also keeps other facts and general text ability.
- **Tests:** multiple-choice questions (MCQ), rephrased questions, relearning, and probes for hidden knowledge. In relearning, they retrain on half of the forgotten facts and test on the other half.

## What they found
- **All methods look good on the easy test.** With the same prompt format as in training, the choice of parts makes little difference (Appendix A.7.1).
- **MCQ shows the gap.** When editing single athletes, FLU gives the new answer about 86% of the time. The next best method shown reaches about 37% (Figure 3a; I read these values from the bars).
- **A clear unlearning example.** After unlearning basketball, MCQ accuracy on the forgotten facts is 0.110 for FLU, 0.849 for causal tracing and 0.196 for the whole model. MMLU (a general knowledge test) stays similar, 0.595-0.613 (Table 1).
- **Relearning brings back less.** Accuracy on held-out forgotten facts returns to 0.199 for FLU, but 0.469 for causal tracing and 0.631 for its MLP-only version (Figure 6).
- **Less hidden knowledge.** With OT, probes in early layers still read the old answer with almost 100% accuracy. With FLU, they read it least (Figure 7).
- **A possible reason.** With a trained weight mask, attribution patching and whole-model editing change a larger share of the "write out the answer" parts than of the lookup parts (Table 3).

## Limits
There is no limitations section. The authors do say that relearning is not a valid test when they edit a whole sport, because those facts are not independent. On CounterFact it was too weak: no method recovered more than 7% (Appendix A.7.3). They also say that averaging probe results over models with different depths is not perfectly valid.

My note: the relearning advantage is large against OT, but small against simple baselines. Random MLPs recover to 0.264 and the whole model to 0.291, against 0.199 for FLU (Figure 34). The authors call these baselines "competitive". The figures I checked show no error bars. FLU also needs manual analysis for each type of fact. For causal tracing, the numbers in Table 3 are almost equal across parts, so that explanation is weaker there.

## What it means for rh-lab
These are my views, not the paper's.
- **Close to Step 8.** Your undo of about 10% of units stopped the cheating, but relearning brought it back. This paper would ask whether your units *start* the cheat or only *write it out*. Your score for choosing units may favour the second type.
- **Copy the baselines.** Compare your chosen units with the same number of random units, and with random MLPs only. Without this, a good relearning result may say little about localization.
- **Copy the relearning split.** Relearn on some cheat types or tasks, then test on others. But the halves must be independent. A single `__eq__` trick is one shared skill, like "all basketball players", so fast relearning is expected.
- **The link has limits.** The paper studies stored facts. A cheating habit is a behaviour, and may have no clear "lookup" layer.

## If you open the paper, read
1. Section 2.2: how OT and FLU choose parts.
2. Section 3.2 with Figure 6, then Figure 34 in the appendix for all baselines.
3. Section 3.3 with Figure 7: probes as a test for hidden knowledge.
