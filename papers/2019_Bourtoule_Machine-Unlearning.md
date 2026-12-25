# Machine Unlearning

Lucas Bourtoule, Varun Chandrasekaran, Christopher Choquette-Choo et al., 2019 (I read v3; the HTML header says "In 42nd IEEE Symposium of Security and Privacy", i.e. IEEE S&P 2021). https://arxiv.org/abs/1912.03817

## In one minute
Laws like the GDPR give people a right to have their data erased, but a trained model still holds what it learned from that data. The only airtight fix is retraining from scratch, which is very expensive. The authors propose SISA training (Sharded, Isolated, Sliced, Aggregated): split the data, train one model per part, keep checkpoints, so a deletion request forces you to retrain only a small piece. This gives real speed-ups (4.63x on Purchase, 2.45x on SVHN) when deletions are rare, and costs accuracy when the task is hard.

## Why they did it
Models memorise training data, so deleting a row from a database does not delete it from the model. Differential privacy does not solve this: it bounds how much one point affects the model, but the effect stays non-zero, and a zero effect would mean no learning at all (Section I). Earlier exact-deletion work needs the data read in an order fixed in advance (statistical query learning), which does not cover deep networks trained with SGD.

## What they did
- **Definition (III.1).** A method unlearns if the *distribution* of models you get by training on data plus point d and then unlearning d is identical to the distribution you get by training without d. Distributions, not single weight vectors, because training is random: two models with different weights can come from the same data.
- **Why it is hard (Section III-A).** No cheap way to measure one point's effect on weights (influence functions need second derivatives); batch and thread order are random; each update carries all earlier ones inside it.
- **Sharding.** Split the data into S disjoint parts and train one model per part, with no exchange of updates. Deleting a point retrains one shard: expected speed-up S times.
- **Slicing.** Inside a shard, split into R slices fed one by one, saving weights before each new slice; restart from the last saved state that never saw the deleted point. Best case speed-up (R+1)/2. To keep training time fair, epochs are rescaled: e = 2R/(R+1) times the no-slicing value (Equation 1).
- **Aggregation.** Combine the S models by majority vote over labels, or by averaging the post-softmax prediction vectors. They avoided a learned combiner, since it would itself need unlearning.
- **Analysis (Section V).** Time is counted as "number of samples that must be retrained", after checking this is linear in real training time (Figure 3).
- **Experiments.** MNIST, Purchase, SVHN (simple) and CIFAR-100, Imagenet, Mini-Imagenet (complex); from 2 fully connected layers up to ResNet-50. Baselines: (1) retrain everything after every K requests, (2) train on only 1/S of the data.

## What they found
- **Simple tasks, good trade-off.** With S = 20 and R = 50, 8 deletions on Purchase give 4.63x speed-up and 18 on SVHN give 2.45x, at under 2 percentage points (pp) accuracy loss (Abstract, Section I).
- **Hard tasks hurt.** On Imagenet, 39 requests give only 1.36x speed-up; with label voting the top-5 accuracy drops 16.14 pp from the 92.87% baseline. Averaging prediction vectors recovers about 4.37 pp of that (Section VII-A1). The abstract quotes other configurations (19.45 pp, and about 2 pp with transfer learning), which I found confusing.
- **Transfer learning closes most of the gap.** From an Imagenet-pretrained ResNet-50 onto CIFAR-100 with S = 10, the top-1 gap falls to about 4 pp and top-5 to under 1 pp (Figure 8).
- **The useful regime is narrow.** Gains exist while requests K stay below about 3S: sharding helps under about 0.075% of the dataset, slicing under about 0.003% (Section VII-B). They argue real rates are near 10^-6.
- **Slicing is nearly free in accuracy** once epochs are rescaled (Figure 5); it costs storage, linear in R. Sharding past S = 20 costs over 5 pp, because each shard then has too few samples per class.
- **Knowing who will ask helps.** Grouping likely deleters into few small shards cuts retraining; in their 3-country scenario this gives 94.4% accuracy versus 95.7% for uniform sharding (Section VIII-B).

## Limits
The authors admit: they assume an honest provider (a user cannot verify unlearning happened); distribution-aware sharding makes unequal shards, which majority voting handles poorly; tuning O(S x R) models can be costly; replicating data across shards would help accuracy but weaken the savings.

My note: the scope is narrow for anyone thinking about LLMs. "Unlearning" here means *never having trained on it*, which only works if you plan for deletion before training starts. It says nothing about removing a behaviour from a model you already have. Accuracy numbers also mix voting and vector averaging across sections, so compare carefully.

## What it means for rh-lab
These are my views, not the authors'.
- **It is the definition anchor, not a method you can use.** Definition III.1 (same *distribution* of models, not same weights) is exactly the standard your Step 8 fails: after undoing the SFT update on 10% of units, relearning brings cheating back, so the model was never in the "trained without cheats" distribution. Citing this makes your Step 8 claim precise.
- **Step 9 fits here too.** Because training is random, one model's weights say little; SISA's answer is to control the data rather than read the weights. That supports your conclusion that unit overlap across seeds cannot prove erasure.
- **A cheap sanity baseline.** SFT one LoRA on clean demos only, and treat it as the "retrained from scratch" reference your removal methods should match.
- **Honest limit: the mechanism does not transfer.** Sharding, slicing and voting concern retraining cost for a model you did not shard. Cite it for the definition and the hardness argument, not as a method.

## If you open the paper, read
1. Section III, especially III-A and Definition III.1 with Figure 1: why unlearning is hard, and the distribution-level definition.
2. Section VII-B: the regime where this helps at all, the honest part of the paper.
3. Section VII-C with Figure 8: transfer learning as the fix for the accuracy loss.
