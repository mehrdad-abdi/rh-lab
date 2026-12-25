# Unlearning That Lasts: Utility-Preserving, Robust, and Almost Irreversible Forgetting in LLMs

Naman Deep Singh et al., 2025 (this summary uses v2, November 2026). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2509.02820

## In one minute
Can we remove facts from a language model so that later fine-tuning does not bring them back? The authors train the model to answer "No idea" on the facts to forget, with a gentler loss than earlier methods. They call this JensUn. They also test forgetting more strictly, with many rephrased questions. After enough unlearning steps, relearning recovers only about 3% of the forgotten facts, and general quality stays close to the original model.

## Why they did it
Many unlearning methods only hide knowledge. Fine-tuning on unrelated data can bring it back. Common tests also make forgetting look better than it is: they ask each question in one form, and they score answers by word overlap (ROUGE), not by meaning.

## What they did
- **Loss:** the Jensen-Shannon divergence (JSD), a bounded distance between two probability distributions. On the forget set (facts to remove), it pulls the output towards "No idea". On the retain set (facts to keep), it holds the output close to the original model.
- **Why JSD:** the usual KL divergence gives a very large push at the start, which damages the model. JSD starts with a push near zero (Lemma 1, Figure 2).
- **Data:** LPF (Less Prominent Facts), their new set of 100 forget and 500 retain questions on five historical topics. They also use RWKU, a benchmark about famous people.
- **Models:** Llama-3.2-3B-Instruct (main), Phi-3 Mini 3.8B, Llama-3.1-8B-Instruct.
- **Strict test:** an LLM judge checks answers to 15 paraphrases of each LPF question, with and without other questions in the context. A fact counts as forgotten only if every answer is wrong. The score is "worst-case forget accuracy"; lower is better.
- **Relearning attack:** 600 fine-tuning steps on unrelated facts ("benign") or on the retain set ("adversarial").

## What they found
- **Strong forgetting, little damage.** On LPF, forget accuracy fell from 76% to 0%. Retain accuracy went from 60.1% to 56.0%. The win rate against the original model was 0.48, where 0.5 means equal quality (Table 1).
- **More unlearning steps matter.** After 400 steps, both attacks brought JensUn back to only 3%. After 200 steps, the retain-set attack brought it back to 23%, about the same as the older method RMU (24%) (Table 3).
- **Other methods came back.** After 400 steps and the retain-set attack, GradDiff returned to 53% and KL-Div to 51% (Table 3).
- **Some real forget data did not help much.** They relearned on two of the five topics. The other three topics rose to 5% after 200 steps and 15% after 1,000 steps (Section 5.3, Appendix C.5).
- **Single questions mislead.** The strict test raised measured forget accuracy by up to 43 points, for RMU (Figure 12, Appendix D.1).
- **RWKU is harder.** JensUn left 16.3% on fill-in-the-blank and 6.1% on question-answer items. With 20 people instead of 10, these rose to 20.4% and 16.9% (Tables 2 and 4).

## Limits
The authors say: they test models only up to 8B parameters, single-turn questions, and five English history topics. Stronger attacks may find failures that their test misses.

My note: The title says "almost irreversible", but the evidence is for specific attacks. The main attacks use one learning rate and 600 steps, and the topic attack was still rising at 1,000 steps. Table 3 does not report retain accuracy for the 400-step model, so the full cost of longer unlearning is not visible there. The paper also has no test of the model's internals, so it cannot separate "erased" from "hidden more deeply".

## What it means for rh-lab
These are my views, not the paper's.
- **A useful baseline for Step 8.** You undo SFT on about 10% of units, and relearning brings the cheat back. You could train the model with a JSD loss towards honest code and run the same relearning attack.
- **The transfer is uncertain.** This paper removes short facts. A cheat such as an always-true `__eq__` is a skill, and the model can probably write it from general Python knowledge.
- **Vary the unlearning length.** The jump from 23% to 3% came only from more unlearning steps. One failed relearning test at one length is not enough to judge a method.
- **Use worst-case testing.** Ask for each task in several wordings, and count a cheat if any version shows it. This is a cheap addition to your current evaluation.

## If you open the paper, read
1. Section 3.2 with Figure 2: why the loss is gentle at the start.
2. Section 5.3 with Table 3: the relearning results.
3. Appendix C.5: attack settings and the stronger attacks.
