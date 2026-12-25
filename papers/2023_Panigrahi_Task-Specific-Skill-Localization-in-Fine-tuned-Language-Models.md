# Task-Specific Skill Localization in Fine-tuned Language Models

Abhishek Panigrahi, Nikunj Saunshi, Haoyu Zhao, Sanjeev Arora (Princeton University), 2023 (this summary uses v2, July 2023). ICML 2023. https://arxiv.org/abs/2302.06600

## In one minute
Fine-tuning changes almost all weights of a model. Where does the new skill sit? The authors look for a very small set of weights that is enough to carry it. They copy only those fine-tuned weights into the original model. With about 0.01% of the weights, this "grafted" model keeps more than 95% of the fine-tuned accuracy. But this depends on the optimizer: with AdamW on a single task, it does not work unless they add a special penalty.

## Why they did it
Fine-tuning learns new skills quickly, but nobody knew where these skills are stored. If we know the place, we may be able to protect a skill, combine skills, or remove one. Earlier work found small sets of weights that can be *trained* to do a task. That does not show where *normal* fine-tuning put the skill.

## What they did
- **Models:** RoBERTa-base (about 100 million weights) on 13 text classification tasks, such as sentiment and question-answer matching. They also test GPT-2 small.
- **Data:** 64 or 4096 examples per class (called 64-shot and 4096-shot). Mostly the SGD optimizer.
- **Grafting:** make a mask (a yes/no choice for each weight). "Yes" weights take the fine-tuned value. "No" weights keep the original value. There is no more training of the weights.
- **Finding the mask:** start from the weights that moved most in fine-tuning. Then adjust the mask for 100 gradient steps, so that the grafted model has low loss on the task.
- **Other tests:** calibration (does the model's confidence match its real accuracy?), data from other sources, one model trained on 8 tasks together, and learning tasks one after another.

## What they found
- **A tiny region is enough.** With at most 0.01% of weights (under 8,500), accuracy in the 4096-shot setting falls from 92.0 to 91.3 on single-sentence tasks, and from 84.3 to 80.9 on two-sentence tasks, on average (Table 2). GPT-2 needs about 0.05% (Table 9).
- **The weights that moved most are not the best choice.** At very small sizes, the learned mask works much better than simply taking the largest changes (Figure 2).
- **The optimizer matters.** With AdamW on one task, no good small region appears. A small L1 penalty (it pushes most weight changes toward zero) during fine-tuning brings it back (Section 3.2, Figure 5).
- **Grafted models are less overconfident.** Calibration error drops by 40-90% when the accuracy loss is under 5% (Section 4.1). When the new data is very different, they are about 5 points more accurate than the full fine-tuned model (Section 4.2).
- **Different tasks use mostly different weights.** In the 8-task model, regions overlap little, and similar tasks overlap a bit more. Grafting one region helps mainly its own task and close ones (Figure 8). The overlap grows if all masks start from the same set of most-moved weights (Appendix C.2).
- **Protecting regions reduces forgetting.** After two more tasks, accuracy on the first task falls from 88.0 to 67.5 with normal training, but only to 86.5 with their method (Table 4).

## Limits
There is no separate limits section. The authors call it a "first-cut method". They say the AdamW result needs more study. Their continual learning method must build a new grafted model for each task at test time. They name unlearning only as a possible future use.

My note: the test shows that the region is *enough* for the skill. It does not show that the region is *needed*: I found no test that resets only this region and checks if the skill disappears. The ">95%" is a share of accuracy, not of the gain above guessing. For GPT-2, the claim is also slightly too strong: on MNLI, 67.6 of 72.3 is about 93.5% (Table 9). The training seed is fixed at 0 (Appendix A.2), and I found no comparison of regions across seeds.

I read the main text and Appendices A-C. I only skimmed the theory proofs in Appendix D. I used the captions of the plots, not the images.

## What it means for rh-lab
These are my views, not the paper's.
- **You ask the opposite question.** The paper copies a few weights *in* and gets the skill. Step 8 takes the update *out* of about 10% of units and stops the cheating. "Enough" and "needed" are different. You could do both tests on the cheating SFT.
- **Do not expect 0.01%.** Your model, task and training are very different. LoRA spreads each update over a whole weight matrix, and AdamW (if you use it) did not give small regions here.
- **Use two simple baselines:** units with the largest change, and random units. The first one was clearly weaker in this paper.
- **The region is not unique.** The result depends on where the mask search starts. This fits your Step 9 warning: agreement about a place is weak evidence about erasing a skill.

## If you open the paper, read
1. Section 2 with Figures 1 and 2: the method and the baselines.
2. Section 3.2 with Figure 5: when it fails.
3. Section 5.1 with Figure 8: overlap between tasks.
