# Reinforcement Learning Finetunes Small Subnetworks in Large Language Models

Sagnik Mukherjee et al., 2025 (this summary uses v2, December 2025). arXiv preprint; the text includes a NeurIPS checklist but does not clearly name a venue. https://arxiv.org/abs/2505.11711

## In one minute
When we train all weights of a language model with RL, how many weights really change? The authors compared public models before and after RL. In most cases, about 70-95% of the weights stayed the same, while normal SFT changed almost all of them. Training only the changed weights gave nearly the same model again. The authors think the main cause is that RL trains on text the model already finds likely.

## Why they did it
RL can change a model's behaviour a lot, so people assume it must change many weights. Nobody had checked this carefully. If only a small part changes, RL could be made cheaper. It could also help explain why RL seems to keep old skills better than SFT.

## What they did
- **Measure:** update sparsity = the share of weights that did not change. Two weights count as equal if they differ by at most 0.00001 (10^-5), because the models use a low-precision number format (bfloat16).
- **Models:** public checkpoints before and after RL, from the Tulu, Eurus, DeepSeek, Llama 3 and Mistral families. The methods include PPO, GRPO, DPO, KTO, ORPO, SimPO and PRIME. (The authors also call preference methods such as DPO "RL".)
- **Subnetwork test:** train fully, and note which weights changed. Then start again from the same model and update only those weights. They did this for DPO and PRIME.
- **Overlap test:** change the seed, the data, or seed, data and algorithm together. Then check how many changed weights are shared.
- **Cause test:** vary the KL term (a penalty for moving away from the start model), training length, and how close the data is to the model's own outputs.

## What they found
- **RL changes few weights.** Between 68.5% and 96.0% stayed the same. DeepSeek-R1-Zero, trained with GRPO, had 86.0% (Table 1). For SFT, only 6-15% stayed the same (Section 3, Figure 1).
- **The changes are spread out.** Almost all layers have similar sparsity, except layer normalization, which barely changes (Figure 3). The updates are also nearly full-rank, above 99% of the maximum (Table 2). So they are sparse, but not low-rank like LoRA updates.
- **The small part is enough.** Training only the subnetwork gave 72.2% on MATH500, against 69.8% for full training with PRIME (Table 3b). The two final models had 90.5% equal weights for PRIME and 94.0% for DPO (Section 4).
- **Seeds share part of the subnetwork.** Two seeds shared about 60.5% of their changed weights; chance would give 36.7%. With seed, data and algorithm all changed, the overlap was 59.1% and 33.2% (one number for each direction), against 23.0% and 12.9% by chance (Table 4).
- **Familiar data seems to be the main cause.** SFT on the model's own correct answers was also sparse (91.2%). DPO on unfamiliar data was dense (6.8% and 7.7% unchanged) (Table 5). The KL term made little difference: 69.8% with it, 68.8% without it (Section 6).

## Limits
The authors say: they mostly changed one factor at a time, so mixed effects are possible. They often had to use public checkpoints instead of fully controlled runs. They have no theory for the effect, and they mention confounders (other factors that may explain the result) that need more study.

My note: "unchanged" depends on number precision. The authors themselves say that exact arithmetic would probably give dense updates (footnote 5). The cutoff matters too: for one PPO model, sparsity falls from 80.8% to 52.5% with a stricter cutoff (Table 6). Many weights may have received a push that was too small to be stored. Also, the overlap test does not separate "useful for this task" from "easy to change in any task".

## What it means for rh-lab
These are my views, not the paper's.
- **It supports the worry in Step 9.** Different seeds, and even different data and algorithms, share many changed weights. So overlap may show which weights are easy to move, not where a skill is stored. Compare any overlap with chance and with an unrelated task.
- **Do not expect the same sparsity in your runs.** You use LoRA, which gives a low-rank update that usually touches every weight in the chosen matrices. The paper studies full training.
- **It gives a possible story for your SFT-then-RL result.** Cheating demos are unfamiliar to the model, so SFT may need bigger changes. RL then trains on the model's own samples and makes an existing behaviour more common. The paper does not test cheating, so this is only a guess.
- **You could test it.** Compare the size and place of the weight change after cheating SFT and after RL. Use sizes, not only "changed or not".

## If you open the paper, read
1. Section 3 with Table 1 and Figure 1: the main claim, RL against SFT.
2. Section 5 with Table 4: overlap between seeds, data and algorithms.
3. Section 6 with footnote 5, and Table 6: the cause, and how much depends on precision.
