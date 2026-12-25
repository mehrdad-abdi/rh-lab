# Unlearning Isn't Deletion: Investigating Reversibility of Machine Unlearning in LLMs

Xiaoyu Xu et al. (Hong Kong Polytechnic University, CMU, UC Santa Cruz, Huawei), 2025 (this summary uses v3, dated 16 May 2026). No venue is named in the arXiv version. https://arxiv.org/abs/2505.16831

## In one minute
When a model's forget-set score falls to zero, is the knowledge gone? The authors say output-level scores cannot tell you. They add four representation-level (inside the network) diagnostics plus a short relearning test, and sort runs into four regimes on two axes: reversible or not, catastrophic or not. Most settings are reversible suppression; the ideal case, permanent removal with no collateral damage, almost never happens.

## Why they did it
Unlearning is normally graded by forget accuracy, perplexity and membership inference (MIA, a test for whether a sample was in training). Earlier work showed small fine-tuning brings "forgotten" knowledge back, but treated it as a behavioural curiosity. Nobody had looked at the internal representations, nor at the continual case where many deletion requests arrive one after another.

## What they did
- **Models and data:** Yi-6B and Qwen-2.5-7B (more models in appendices), on H100s; a "simple" task (arXiv abstracts and GitHub code) and a "complex" one (NuminaMath-1.5 math reasoning), with TOFU and a Traditional-Chinese corpus in appendices.
- **Unlearning methods:** six in three families: GA, GA+GD, GA+KL (gradient ascent on the forget set, with different ways of protecting the retain set), NPO, NPO+KL, and Random Label. Appendices add RMU, UnDIAL, AltPO and GA+GD+WAGLE.
- **Two settings:** single unlearning and continual unlearning (N requests in a row, N from 6 to 100), learning rates 3e-6 to 3e-5.
- **Relearning as the probe:** brief fine-tuning with a budget matched to the forget-set size, drawn from the forget set, a retain subset, or unrelated data.
- **Four diagnostics** (Section 4.1): PCA similarity (cosine between the top activation direction before and after), PCA shift (how far the activation centroid moved in the original top-2 plane), CKA (how much of the activation subspace is preserved, 0 to 1), and the diagonal Fisher information matrix (FIM, parameter sensitivity), plus **mean PCA distance**, one number averaged over layers.
- **Taxonomy** (Table 1): reversible/irreversible crossed with catastrophic/non-catastrophic (catastrophic = the retain set also collapses).

## What they found
- **Single unlearning is only skin-deep.** All six methods lower MIA and forget accuracy, retain accuracy drops just 2-5%, and relearning brings forget accuracy back to about 77% for GA+KL and Random Label (Section 3.2, Table 2). The internals barely move: PCA similarity and CKA stay near 1.0 at all layers (Section 4.2.1, Figure 2).
- **Continual unlearning can break the model for good.** With GA at lr 3e-5, N=100, mean PCA distance on the forget set is 133.20 after unlearning and still 104.58 after relearning; at 5e-6 it falls 11.52 to 1.37 and forget accuracy returns to about 80.0% (Table 4, four seeds).
- **Drift predicts recoverability in advance, task scores do not.** Scores look equally bad in reversible and irreversible cases; only mean PCA distance separates them *before* relearning (Section 4.2.2, Table 4). MIA can even lie: under aggressive unlearning its AUC may drop below 50% and rebound after relearning although the model is permanently broken (Sections 3.2 and 5.3).
- **Only parameter updates recover knowledge.** On Yi-6B (GA, 6e-6, N=100) forget accuracy is 0.00 after unlearning; Int4 quantization, a 5-shot in-context attack, a prompt attack and a jailbreak all stay at or below 0.03, while a relearning attack restores 78.21 out of 78.90 (Appendix A.4.1, Table 11).
- **Forget-set data is the most sample-efficient.** Relearning on only 10% of the forget-set size restores forget accuracy to 67.28 and cuts PCA distance from 31.66 to 8.49, while the same amount of retain or unrelated data leaves it near 0 (Appendix A.4.2, Table 12). In some continual runs relearning even beats the original forget accuracy, e.g. 83.8 versus 78.9 for NPO+KL (Table 3).
- **One near-ideal case, barely.** With GA+GD+WAGLE (which updates only influential parameters) and relearning restricted to retain or unrelated data, forgetting looks irreversible yet non-catastrophic: forget accuracy 27.8 after unlearning, 31.5 after relearning, retain accuracy down 12-14 points (Section 5.4, Table 5).

## Limits
The authors admit they could not define clean thresholds for the four regimes; boundaries depend on method and task. Their "irreversible, non-catastrophic" case is only *seemingly* irreversible, since the relearning budget and data source were restricted. They also note min-k%-prob MIA is a weak metric and that shadow-model attacks are too expensive at LLM scale.

My note: "irreversible" here means "this bounded relearning run failed", the same weakness the paper criticises in other metrics. Section 5 is a first-order expansion with order-of-magnitude bounds, not a proof about transformers. Mean PCA distance is not normalized, so a value like 133 means something only against their own baseline. And in Table 5 retain accuracy still falls 12-14 points, so I would not call it non-catastrophic.

## What it means for rh-lab
These are my views, not the paper's.
- **Table 11 answers a question you will be asked.** After you ablate units to remove cheating, people will ask whether prompting alone brings it back. Here prompts, jailbreaks, in-context demos and quantization all failed; only weight updates worked. Your own results are mixed: in step 5, a scripted history (a fake earlier conversation) did bring back some cheats that strong-reward RL had suppressed. In step 8 you tested sampling, RL and fine-tuning on the edited model. A scripted history on that model would be a cheap extra test.
- **Add a representation metric to your ablations.** A per-layer CKA or PCA-shift measurement between original, ablated and relearned models is cheap on a 1.5B model, and could help explain *why* relearning works, for example if the cheat-related activations hardly moved.
- **Watch the catastrophic axis.** Undoing the SFT update on 10% of units may be your version of "too aggressive": report honest-task strong-grader pass rate next to the cheat rate, as they report R.Acc next to F.Acc.
- **Copy their sample-efficiency design.** Relearn with 10%, 30%, 60% and 100% of your cheating SFT data, with honest or unrelated code as controls. A recovery curve beats a single "it came back".

## If you open the paper, read
1. Table 1 with Definition 2.1: the four regimes, the vocabulary worth borrowing.
2. Appendix A.4, Tables 11 and 12: which attacks recover knowledge, and how little data is needed.
3. Sections 5.2-5.3: why a small change near the logits makes task metrics and MIA look worse than the representations are.
