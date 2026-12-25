# LEACE: Perfect linear concept erasure in closed form

Nora Belrose et al. (EleutherAI, with Shauli Ravfogel, Ryan Cotterell, Edward Raff, Stella Biderman), 2023 (this summary uses v4, April 2025). No venue is stated in the paper. https://arxiv.org/abs/2306.03819

## In one minute
If no linear classifier should be able to read a concept (gender, part-of-speech) off a model's activations, how should you edit them? The authors prove this holds exactly when every class has the same mean activation vector, which is the same as zero covariance between features and labels. From that they get a closed-form edit (no training, no gradients) that makes the concept linearly unreadable while moving the activations as little as possible. They then apply it at every layer of an LLM ("concept scrubbing") to measure how much the model leans on a concept.

## Why they did it
Earlier methods are iterative and blunt. INLP (Iterative Nullspace Projection) needs dozens of rounds and still leaves the concept partly readable; in the part-of-speech experiment it destroys 360 dimensions, while LEACE removes 17 (Section 5.3). RLACE solves an adversarial game with gradient descent, so it is slow. Both cause collateral damage (harm to features unrelated to the target concept), which makes causal conclusions untrustworthy and makes editing many layers at once impossible without the model producing gibberish.

## What they did
- **Theory (Section 3).** Five conditions are proved equivalent: no linear predictor beats a constant one on any convex loss ("linear guardedness"); the best a constant predictor can do is optimal; every class-conditional mean E[X | Z = j] equals the overall mean E[X]; the cross-covariance matrix between features X and one-hot labels Z is all zeros; every linear classifier satisfies statistical parity. Theorem 4.1 then says an affine edit r(x) = Px + b guards the concept exactly when the columns of that cross-covariance matrix lie in P's null space.
- **The method (Section 4.1, Equation 1).** Among the edits that satisfy this, pick the one with the smallest mean squared change. One formula: whiten the centred activation (rescale so variance is equal in all directions), project out the subspace carrying the correlation, unwhiten, subtract. It is optimal for *every* inner-product norm at once, and needs only means and covariances, which stream.
- **A subtle point (Section 4.2).** Earlier work assumed an orthogonal projection. But the guarding condition constrains only P's null space, so its range can be chosen to lose less variance; the optimum is an *oblique* projection (still idempotent).
- **Concept scrubbing (Section 6, Algorithm 1).** Fit and apply LEACE layer by layer, front to back, since editing layer ℓ changes the distribution at later layers. Pythia 160M-12B on the Pile, LLaMA 7B-30B on RedPajama, 2^22 tokens to fit and 2^22 to evaluate; concept = 18 coarse part-of-speech tags from SpaCy; control = projecting out a random subspace of the same rank.

## What they found
- **Exact erasure, cheaply.** On BERT biography embeddings, LEACE is the only method reaching chance-level gender accuracy with a small edit; RLACE comes close, INLP does not, and LEACE is about two orders of magnitude faster with no gradient optimisation (Section 5.1, Figure 2).
- **Fairness improves cheaply.** Profession prediction drops only from 79.3% to 77.3%, while the TPR gap (difference in true positive rate between women and men) falls from 0.198 to 0.084, and its correlation with the share of women per profession from 0.867 to 0.392 (Section 5.2).
- **But re-fitting the classifier undoes part of it.** Training the profession classifier again on the erased embeddings gives 78.1% accuracy and pushes the TPR gap back up to 0.158 (Section 5.2).
- **LLMs really use part-of-speech.** Scrubbing it raises loss from 0.69 to 1.73 bits per byte on LLaMA 7B and 0.62 to 3.20 on Pythia 12B, while random erasure changes almost nothing (0.69 and 0.63). Pythia 12B ends above the unigram baseline of 2.66, i.e. worse than a model ignoring context (Table 1).
- **The baseline exaggerates the effect.** Full-rank SAL gives much bigger loss increases (3.24 on LLaMA 7B), which the authors read as collateral damage, not a stronger causal effect.
- **Probing and intervention disagree.** On BERT, erasing part-of-speech hurts most at layer 11, while linear probes read it best at early layers (Section 5.3).

## Limits
The authors say concept scrubbing is not yet validated: one very broad concept (part-of-speech), no behavioural checks. The paper is linear only; they conjecture that blocking a general *nonlinear* reader is intractable unless you know the data-generating process, and they do not know whether a gradient optimiser would route around the constraint during training. Appendix H admits a wart: the oblique projection can have singular values above 1, so activation norms sometimes blew up to NaN, and they mix in the orthogonal projection to stop that.

My note: "perfect" means perfect against *linear* readers fitted on the same distribution, and Section 5.2 shows re-fitting recovers part of the behaviour. The guarantees are about population means and covariances; with few samples the estimated cross-covariance is noisy, and the paper does not study how much data erasure needs.

## What it means for rh-lab
These are my views, not the paper's.
- **The right tool for your step 5 ablation.** You have a probe with AUC near 1.0, and code size alone also separates the classes. LEACE at the probe's layer removes *all* linear signal about cheating in one closed-form step, for almost no compute. If the model still cheats after scrubbing, the probe direction is not what drives the behaviour; if cheating drops, you have a causal result. Measure weak *and* strong grader pass rates, to see the collateral damage to honest coding ability. Worth running before you spend GPU hours pushing the probe score up with RL.
- **Expect the re-fit lesson to bite.** Erasure does not survive re-training a reader (Section 5.2). RL re-trains the policy continuously, so a scrub applied during training will likely be routed around: use it as an analysis tool, not a defence. The authors' `concept-erasure` library is small and CPU-friendly, so it fits your 16 GB box.
- **Step 7 too:** LEACE fitted pre-SFT and applied post-SFT tells you whether the shift along the probe direction is linearly separable from normal variation.

## If you open the paper, read
1. Section 3's five equivalent conditions, then Equation 1 with Figure 1: whiten, project, unwhiten - the whole method.
2. Section 4.2: why orthogonal projections are the wrong default.
3. Section 6.2 with Table 1: scrubbing versus random erasure versus SAL, a template for an honest ablation.
