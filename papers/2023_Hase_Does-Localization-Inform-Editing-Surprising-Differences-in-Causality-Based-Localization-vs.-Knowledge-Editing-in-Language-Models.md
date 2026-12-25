# Does Localization Inform Editing? Surprising Differences in Causality-Based Localization vs. Knowledge Editing in Language Models

Peter Hase, Mohit Bansal, Been Kim and Asma Ghandeharioun, 2023 (this summary uses v2, October 2023). Published at NeurIPS 2023. https://arxiv.org/abs/2301.04213

## In one minute
Some tools claim to show where a model stores a fact. It seems natural to edit the model at that place. The authors test this idea fact by fact, and it fails. The place that the tool finds says almost nothing about where an edit will work. Which layer you edit matters a lot, but the localization result (the "where is it stored" answer) does not help you pick it.

## Why they did it
Well-known editing methods, ROME and MEMIT, chose their layers from a tool called Causal Tracing. They work well, so people assumed that the tool had found the right place. But the authors saw that many facts seem to be stored outside the layers these methods edit (Figure 1). So why do the edits work?

## What they did
- **Models:** GPT-J (6B parameters, 28 layers) for the main tests; GPT2-XL as a check.
- **Data:** 652 facts from CounterFact that GPT-J already knows. ZSRE is a second dataset.
- **Causal Tracing:** add noise to the subject of a sentence ("Paris"), so the model loses the answer. Then copy back the clean activations of a few layers. If the answer returns, those layers carry the fact. The size of this return is the *tracing effect*.
- **Editing:** ROME (one layer), MEMIT (here, five layers), and fine-tuning with limited weight changes on one or five layers.
- **Edit success:** mainly the rewrite score, meaning how much the edit raises the probability of the target answer.
- **Main analysis:** they edit each fact at several layers. Then they ask what predicts success: the layer number, the tracing effect, or both. They report R², the share of the differences in success that a predictor explains.
- **Five edit goals:** write a false fact, return to the answer given under noise, erase a fact, strengthen a fact, and "Fact Forcing" (make the model give the true answer on the noisy input, which is very close to Causal Tracing itself).

## What they found
- **No positive link at ROME's usual layer.** At layer 6, the correlation between tracing effect and edit success is -0.13 (Figure 4). At most other layers it is near zero (Figure 15).
- **The layer explains nearly everything.** For ROME, layer alone gives R² = 0.947, tracing effect alone 0.016, and both together 0.948 (Table 1).
- **Changing the goal does not help much.** Over all goals and methods, tracing adds at most 3.2 percentage points of explained variance. The maximum is for Fact Forcing with fine-tuning (Figure 6, Table 3).
- **Erasing is no exception.** For Fact Erasure, tracing adds at most 0.3 points on the rewrite score (Table 3).
- **Facts stored in few layers do not help.** For the 74 facts with the most concentrated tracing effects, the result is the same (Appendix B, Table 2).
- **Other checks agree.** The result holds for a second localization method (setting activations to zero), ZSRE, GPT2-XL and other success scores (Appendices B and C).

The authors' possible explanation: many layers *could* store a fact, and some of them do. An edit in one layer can then override what other layers add. They leave this idea for future work.

## Limits
The authors say: they study only simple facts in short English prompts. They use two models, the largest with 6B parameters. They test a certain set of localization and editing methods, mostly at the level of MLP layers. Other kinds of knowledge or methods may behave differently. They also do not say that Causal Tracing is useless; it answers a different question.

My note: ROME scores above 96% on average at every tested layer except the last one. When almost every edit works, there is little success left for tracing to predict, and much of the layer effect may come from that one bad layer. The fine-tuning results are useful here, because the paper does not rely on ROME alone. Also, the paper measures whether an edit works at once. It does not test whether the edit survives relearning.

## What it means for rh-lab
These are my views, not the paper's.
- **A warning for Step 8.** Undoing the SFT update on about 10% of units stopped the cheating. That shows these units are *enough* to stop it. It does not show that the cheat is stored only there.
- **Test other places too.** Undo the same number of random units, and of units with low scores. If those also stop the cheat, your unit scores say little about location.
- **Check case by case.** Averages can hide a missing link. Does a unit's score predict how much cheating drops when you undo that unit or a small group?
- **The link is partial.** You undo a known weight change and look at units; the authors write new facts into whole layers. A cheating habit is also not a single fact.

## If you open the paper, read
1. Section 4 with Figure 4 and Table 1: the main test.
2. Section 5.3 with Figure 6: the other edit goals, including erasing.
3. Section 6: why editing and localization may answer different questions.
