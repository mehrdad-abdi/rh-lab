# From Dormant to Deleted: Tamper-Resistant Unlearning Through Weight-Space Regularization

Shoaib Ahmed Siddiqui et al., 2025 (this summary uses v2, January 2026). The arXiv web version names no venue. https://arxiv.org/abs/2505.22310

## In one minute
Unlearning tries to remove the effect of some training examples from a model. The authors ask if those examples are really gone, or only dormant (sleeping, still inside). In small image models, they fine-tune the unlearned model on normal data only, with no forgotten examples. For many methods, accuracy on the forgotten examples jumps from about 50% back to nearly 100%. Moving the weights far from the original model helps a lot, so the authors build new methods that do this.

## Why they did it
Relearning attacks (a short fine-tuning that brings knowledge back) also work on language models. But there it is hard to say what "fully forgotten" means, because a model can reason its way to an answer. With small image models, the authors can train a new model that never saw the forgotten examples. This "retrain from scratch" model is the gold standard (the correct reference).

## What they did
- **Models and data:** ResNet-18 on CIFAR-10 is the main setup. They also use ResNet-34, CIFAR-100 and Imagenette (larger images).
- **Forget set:** in the main setup, 500 atypical (unusual, hard to guess) training images. Typical images are not useful here, because even a model that never saw them gets them right.
- **Unlearning:** about ten existing methods, each for 100 epochs. Examples are SCRUB (changes outputs), Circuit Breakers (changes internal representations) and weight decay.
- **Attack:** fine-tune for 10 epochs on the retain set (the normal data), plus 0, 10 or 100 forgotten examples. Then test on forgotten examples that were not used in the attack.
- **Two weight measures:** (1) L2 distance between the original and unlearned weights (straight-line distance). (2) Linear mode connectivity: mix the two models step by step, and see if accuracy breaks in the middle. A break is called a loss barrier.
- **New methods:** *Weight Distortion* adds random noise to all weights, then fine-tunes on retain data. *Weight Dist Reg* directly rewards distance from the original weights. *CBFT* tries to create a loss barrier between the two models.

## What they found
- **Normal data alone brings the memory back.** SCRUB, Circuit Breakers and Random Relabeling go from near 50% to nearly 100% with zero forgotten examples. The retrained model stays below 50% (Section 5, Figure 2).
- **Distance predicts resistance.** Methods with a small L2 distance are easy to attack. Weight Distortion and Weight Dist Reg have the largest distance and resist better (Figures 2 and 5). The authors find L2 distance more reliable than the loss barrier (Section 6.1).
- **Adding noise works fast.** After only 1 epoch of unlearning and then the zero-example attack, Weight Distortion is at 61% on the forgotten images. Plain weight decay ("Catastrophic Forgetting") is at almost 100% after 1 epoch, and at 66% after 100 epochs (Table 3).
- **There is a cost.** The most resistant methods have the lowest test accuracy (Section 7). In the same test at 100 epochs, Weight Distortion has 89.6% and weight decay has 92.8% (Table 3).
- **A defence made for language models failed here.** TAR, used as a second step after unlearning, added no resistance (Figure 3).
- **A simple privacy test misses the problem.** A membership test (can we tell if an example was in training?) is close to chance for most methods, even for ones that are easy to attack (Table 2).

## Limits
The authors admit the trade-off with test accuracy. Settings also do not transfer well: with the same settings on the larger ResNet-34, Weight Dist Reg became easy to attack (Appendix E). Which layers matter is left for future work.

My note: distance and resistance go together across a small set of methods, but this does not prove that distance alone is the cause. CBFT also resisted well on CIFAR-100 but not on CIFAR-10. Appendix E contradicts itself: it says Weight Dist Reg became weak, then lists it as robust. Most main results are only in plots. There are no language model experiments.

## What it means for rh-lab
These are my views, not the paper's.
- **It matches your "hidden, not erased" result.** Undoing the SFT update on about 10% of units is a small change. This paper would predict that such a model is easy to attack. Measure the L2 distance from the cheating model and compare it with relearning speed.
- **Try the zero-example attack.** After your removal step, fine-tune on honest code only. If cheating returns, that is stronger evidence of a sleeping skill than relearning from cheat demos.
- **You can build a gold standard.** Train a twin model with the same SFT, but without the cheating demos. Attack both models in the same way. Only a faster return in the edited model shows a leftover trace.
- **Be careful with the transfer.** Forgetting single images is not the same as forgetting a coding habit. The base model may also learn `__eq__` cheats quickly without any trace.

## If you open the paper, read
1. Figure 2 with Section 5: the main attack result.
2. Section 6 with Figures 4 and 5: the weight-space explanation and new methods.
3. Table 3 (Appendix I): the clearest numbers in the paper.
