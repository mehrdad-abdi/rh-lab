# What is being transferred in transfer learning?

Behnam Neyshabur, Hanie Sedghi and Chiyuan Zhang (equal contribution, random order), 2020 (this summary uses v2, January 2021). NeurIPS 2020. https://arxiv.org/abs/2008.11687

## In one minute
Fine-tuning a pre-trained model usually works better than training from zero. The authors ask what exactly the pre-trained weights give. They compare image models trained both ways, on normal and on scrambled images. The answer has two parts: the model reuses learned features, and it also gains from simple pixel statistics. Two fine-tuned copies of one pre-trained model also stay close: similar features, similar mistakes, and the same "basin" (a low-loss region of weight space).

## Why they did it
The common story is that transfer works because features are reused. But transfer also helps when the new images look very different, such as chest X-rays. Feature reuse alone does not easily explain that.

## What they did
- **Model:** ResNet-50 (an image network), pre-trained on ImageNet (natural photos).
- **New tasks:** CheXpert (chest X-rays, 5 diseases) and three DomainNet sets with 345 classes: real photos, clipart, and quickdraw (simple drawings). Each uses 50,000 training images.
- **Two kinds of model:** P-T starts from pre-trained weights and is then trained on the new task. RI-T starts from random weights.
- **Scrambling test:** they cut images into blocks and shuffle them. Small blocks destroy shapes but keep the pixel values.
- **Comparing two trained models:** shared mistakes, feature similarity (CKA, a score where higher means more similar), and L2 distance between weights (straight-line distance).
- **Basin test:** they mix the weights of two models step by step along a straight line. If accuracy stays high all the way, there is no "barrier", and the two models share a basin.
- **Rewind test:** they put one module (a layer or block) back to its starting weights and measure the damage.

## What they found
- **Feature reuse matters, but it is not everything.** On real photos, the relative gain from pre-training is 42% with normal images and 9% when single pixels are shuffled. On quickdraw, the gain does not shrink in this way. Pre-trained models also keep learning fast on scrambled images (Section 3.1, Figure 3).
- **Fine-tuned copies have similar features.** On CheXpert, CKA between two P-T models is 0.16 to 0.82, depending on the layer. Between two RI-T models it is at most 0.04 (Table 1).
- **They are closer in weight space.** On clipart, the L2 distance is 178 between two P-T models and 822 between two RI-T models. On CheXpert the gap is much smaller: 200 versus 255 (Table 2).
- **They share a basin.** Mixing two P-T models causes no accuracy drop. Mixing two RI-T models drops accuracy to almost zero in the middle on real and quickdraw (Section 3.3, Figure 4). The barrier remains even when both RI-T runs start from the same random weights (Appendix B.5).
- **This holds across tasks too.** P-T models trained on different DomainNet domains also mix without a barrier, and the middle can even be better (Appendix B.7).
- **Early layers are general, later layers are more specialised.** Later modules are more sensitive to weight changes (Section 3.4). Also, fine-tuning can start from an earlier pre-training checkpoint without losing final accuracy (Section 3.5, Figure 7).

## Limits
The paper has no limitations section. The authors say that they study only images, and that transfer in text works differently (Section 4). They also say it is unclear whether a change they see along the RI-T training path means a move to another basin.

My note: the main comparisons use pairs of runs, and I saw no error bars, so small differences are uncertain. The distance tables are also hard to match: Table 2 gives 157 between P-T and its pre-trained start on clipart, but Table 8 gives 5668 as "distance to initialization". I found no explanation. Trust the direction, not the exact values.

## What it means for rh-lab
These are my views, not the paper's.
- **It supports your reading of step 9.** Runs that start from the same pre-trained weights are expected to look alike. So agreement between seeds may come from the shared start, and does not show that a skill was erased. But the paper measures features and weight distance, not which units change. It is support, not proof.
- **A useful control follows from it.** Compare seed agreement with a baseline, for example two SFT runs on unrelated skills. If agreement is as high there, the shared start is the likely reason.
- **A cheap test to borrow:** mix the weights of an honest model and a cheating model in small steps, and measure the cheating rate at each step. This shows if cheating appears slowly or suddenly.
- **The link has limits.** This is a 2020 image network with full training, not a language model with LoRA and GRPO. It says nothing about reward hacking.

## If you open the paper, read
1. Section 3.3 with Figure 4: the basin result, the most useful part for you.
2. Section 3.2 with Tables 1 and 2: how similar two fine-tuned copies are.
3. Appendix B.7: mixing models trained on different tasks.
