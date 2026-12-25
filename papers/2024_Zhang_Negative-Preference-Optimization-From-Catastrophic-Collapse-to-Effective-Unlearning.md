# Negative Preference Optimization: From Catastrophic Collapse to Effective Unlearning

Ruiqi Zhang, Licong Lin, Yu Bai and Song Mei, 2024 (this summary uses v2, October 2024). The arXiv version names no venue. https://arxiv.org/abs/2404.05868

## In one minute
Unlearning means making a trained model behave as if it never saw some data. The common method, gradient ascent (GA, training to raise the loss on that data), often destroys the whole model. The authors propose Negative Preference Optimization (NPO), a small change to the loss that slows down once an example is forgotten. On the TOFU benchmark, NPO plus a "keep the rest" loss forgets much more data than earlier methods, and the model stays useful.

## Why they did it
Models can memorise private, copyrighted or dangerous text. Retraining without that text is the clean solution, but it costs too much. GA is cheap, but its loss has no lower limit. It keeps pushing even after the example is forgotten. The authors call the result catastrophic collapse: usefulness falls to zero and the model writes nonsense.

## What they did
- **The idea:** DPO (Direct Preference Optimization) trains on pairs of a good and a bad answer. NPO keeps only the bad half: the answers to forget.
- **Why it is gentler:** the NPO gradient is the GA gradient times a weight. The weight goes to zero when the model gives the answer a much lower probability than the starting model did. A setting called beta controls this. When beta goes to 0, NPO becomes GA (Proposition 1).
- **Theory:** they compare how fast GA and NPO move away from the starting weights in simple logistic regression.
- **Toy test:** a small classifier with 200 examples to forget and 1,000 to keep.
- **LLM test:** Llama-2-7B-chat on TOFU, a set of 200 invented authors with 20 questions each. The model first learns all authors, then must forget 1%, 5% or 10% of them. Later tests go up to 90%.
- **Baselines:** GA, DPO, KTO (a preference method without pairs), and IDK (train the model to say "I don't know"). Some versions add RT, a retain loss: normal training on data to keep.
- **Measures:** *forget quality* is a p-value from a statistical test that compares the unlearned model with a model retrained without the data. Above 0.05 counts as real forgetting. *Model utility* combines nine scores on other questions.

## What they found
- **NPO drifts much more slowly.** In the simple theory setting, GA moves away linearly with the number of steps, and NPO only logarithmically (Theorem 2).
- **Forgetting 5%:** only NPO-based methods pass 0.05 (Section 5.2, Figure 5).
- **Forgetting 10%:** NPO+RT is the only method that passes 0.05 and also keeps utility high. It ends near 0.2 forget quality and 0.55 utility (my reading of Figure 6).
- **GA collapses.** Its forget quality rises briefly, then drops. You would need to stop at the right step, and that step is hard to predict (Section 5.2, Figure 6).
- **The retain loss also helps forgetting.** Raising its weight from 0 to 2 improved forget quality; going from 2 to 5 reduced it (Figure 8).
- **Large forget sets:** with a tuned retain weight (5 for the 50% task, 12 for the 90% task), NPO+RT passes 0.05 with utility above 0.55 (Section 5.3, Figure 10). With the default weight, the 50% task reached only about 0.001.

## Limits
The paper has no limits section. The conclusion says that more datasets and harder tests, such as adversarial prompts (prompts made to break the method), are future work. For tasks above 10%, forgetting is still scored on the standard 10% questions, as a stand-in for the full set (Appendix D.1.1).

My note: a p-value above 0.05 means "we could not see a difference", not "the models are the same". The paper does not test whether a little fine-tuning brings the knowledge back. NPO without the retain loss also hurts the model: on the 10% task its utility falls to about 0.2 (my reading of Figure 6).

## What it means for rh-lab
These are my views, not the paper's.
- **NPO is a natural baseline for Step 8.** You could use cheating code as the "forget" answers and honest code as the retain set, then compare with undoing the SFT update on 10% of units.
- **Do not expect NPO to solve "hidden, not erased".** Its gradient fades once the cheat becomes unlikely. So it may stop at "rarely says it". Run your relearning attack on it too.
- **Borrow the strict target.** The paper compares with a model that never saw the data. You can do the same: compare with a model trained by the same SFT, but without the cheating demos.
- **The link has a gap.** TOFU tests facts about invented people. Your target is a behaviour, so the numbers may not transfer.

## If you open the paper, read
1. Section 3, up to Equation 5: the loss and the fading weight.
2. Section 5.2 with Figures 6 and 7: collapse over time, and sample answers.
3. Figure 8: how to balance forgetting and keeping.
