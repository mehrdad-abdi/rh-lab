# NegMerge: Sign-Consensual Weight Merging for Machine Unlearning

Hyo Seo Kim et al. (with Dongyoon Han and Junsuk Choe), 2024 (this summary uses v2, July 2025; the arXiv page says "Accepted to ICML 2025"). https://arxiv.org/abs/2410.05583

## In one minute
To make a model forget a dataset, Task Arithmetic fine-tunes it on that dataset, builds a "task vector" (the weight difference between fine-tuned and original), and subtracts it. The problem: the result depends a lot on the hyperparameters of that one fine-tune. NegMerge instead fine-tunes 10-30 models with different hyperparameters and keeps only the weight positions where all task vectors agree on the sign, zeroing the rest. Subtracting this sparse merged vector forgets better than the best single model and keeps the rest of the model's knowledge.

## Why they did it
Two pains with forgetting by negation. Hyperparameters that forget well also hurt the retain set, and the other way round. And forget-set accuracy swings by up to 15 percentage points across settings (Figure 1b, eight datasets, ViT-B/32). So people fine-tune many models, keep one, throw the rest away. The authors take Model Soups' view: use them all. Their added idea is *which parts* to use.

## What they did
- **Setup 1 (CLIP):** make CLIP (ViT-B/32, B/16, L/14) lose zero-shot accuracy on one of eight datasets (Cars, DTD, EuroSAT, GTSRB, MNIST, RESISC45, SUN397, SVHN); ImageNet is the retain set. Following Task Arithmetic, the scaling factor is picked so the model keeps at least 95% of its original validation accuracy (66.66%), which pins retain accuracy near 60% for every method, so only forget accuracy varies.
- **Setup 2 (standard classifier):** forget 10% of CIFAR-10's training data (ResNet-18, VGG-16, Swin-T), plus CUB and Tiny ImageNet. The target is to *match* a model retrained from scratch, scored by "Avg. Gap": the mean absolute difference from it over retain, forget and test accuracy and MIA (membership inference attack: can you tell a forget sample was in training?).
- **Method:** average the task vectors, but multiply element-wise by a 0/1 mask that is 1 only where *all* n task vectors share the sign (Equation 1) - unanimity, not a vote - then negate. The pool comes from varying RandAugment strength (CLIP) or epochs, weight decay and label smoothing (classifier). You need not store all models: the mask can be updated as each new model finishes.
- **Baselines:** Task Arithmetic (best single model after search), Uniform Merge, Greedy Merge, TIES-Merging, MagMax; plus SalUn, Random Labeling, Gradient Ascent and boundary methods in setup 2. Only the forget set is needed, no retain set.

## What they found
- **CLIP, averaged over the eight forget datasets (Table 1):** forget accuracy 20.76% on ViT-B/32, vs 23.63% for the best single Task Arithmetic model, 22.50% Uniform Merge, 26.21% TIES, 25.24% MagMax. Also best on B/16 (19.24%) and L/14 (17.32%). Merging 30 models took 37 s against Greedy Merge's 607 s.
- **Sign agreement is the active ingredient (Table 3).** Using only the *conflicting* positions forgets clearly worse (Cars 40.2% vs 31.7% for all positions); the consensus mask is best (27.4%). Grad-CAM agrees: the consensus model stops attending to the class object (Figure 3).
- **The merged vector is very sparse.** 90-95% of elements are zero, so negation touches only 5-10% of the weights; other methods zero 47-52% and forget less well (Tables 4, C2). More models means more sparsity *and* better forgetting (Cars: 77.1% zeros / 30.5% forget accuracy at 5 models, 90.3% / 27.4% at 30).
- **CIFAR-10, 10% forgetting (Table 2):** Avg. Gap 1.07, beating SalUn (1.15, which uses all data splits) and the best single Task Arithmetic model (1.62). MIA 12.87 against the retrained model's 12.88.
- **Adding instead of subtracting (Table 5)** shows it is precise: about the same forget-task accuracy as the baselines (Cars 87.1) but far more retain accuracy (61.7 vs 52.7-55.3). Sparsity is also higher in shallow layers (Table 6).

## Limits
The authors say the method has no theoretical justification yet (Appendix E is an informal argument, not a proof), and that a badly built model pool adds noise, so use sensible hyperparameters (Appendix D.2). All experiments are image classification; LLMs and VLMs are only claimed plausible (Appendix F), not tested.

My note: retain accuracy is pinned near 60% by construction in the CLIP setting, so the headline gains are 1-3 points of forget accuracy under a fixed retain budget. No relearning or fine-tuning attack is run anywhere, so "forgotten" means only "low accuracy now".

## What it means for rh-lab
These are my views, not the paper's.
- **The natural baseline for steps 8 and 9.** You already subtract an SFT update on about 10% of units. NegMerge picks which: run the cheating SFT several times with different seeds or learning rates, subtract only the positions where every run moved the weight the same way. LoRA makes this cheap.
- **But step 9 is the awkward part.** NegMerge assumes sign agreement marks the forget skill, while you found seeds share units between a *new* and a *known* skill. So the agreeing set may carry honest coding ability: measure strong-grader pass rate after subtracting, not only the cheat rate.
- **Expect it not to survive relearning.** This paper never tests relearning, and your step 8 already showed hidden-not-erased. Treat NegMerge as a stronger baseline to beat, not a fix.
- **Check the sparsity claim on your model.** If your cheating task vector's consensus mask is also 90%+ zero, that is a cheap localisation result for a 1.5B coder model.

## If you open the paper, read
1. Section 3.2 with Figure 2: the method, two short paragraphs and Equation 1.
2. Table 3 plus Table C2: the consensus-versus-conflict ablation and the sparsity comparison, which carry the argument.
3. Table 5: adding the task vector instead of subtracting it.
