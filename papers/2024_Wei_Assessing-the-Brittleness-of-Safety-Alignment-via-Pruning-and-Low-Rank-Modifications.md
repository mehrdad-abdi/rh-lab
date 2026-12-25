# Assessing the Brittleness of Safety Alignment via Pruning and Low-Rank Modifications

Boyi Wei, Kaixuan Huang, Yangsibo Huang et al. (Princeton University), 2024 (this summary uses v4, October 2024). The arXiv version I read names no venue. https://arxiv.org/abs/2402.05162

## In one minute
Chat models are trained to refuse harmful requests, but this safety is brittle (it breaks easily). The authors ask which weights carry the refusal behaviour and nothing else. They find a small part: about 3% of single weights, or about 2.5% of "ranks" (directions inside a weight matrix). If they remove it, the model answers most harmful requests and loses only some general ability. But if they freeze these weights, fine-tuning can still break the safety.

## Why they did it
Earlier work showed that a little fine-tuning, even on harmless data, can weaken safety. The authors want to know why. One possible reason is that safety sits in a small, separate part of the model. The hard point is overlap: to refuse well, a model must also understand language. So the "most important weights for safety" also include weights for general ability.

## What they did
- **Models:** Llama2-7B-chat and Llama2-13B-chat.
- **Two datasets:** harmful requests with refusals (safety), and normal instructions with answers (utility = general ability).
- **Score each weight:** how much would the loss change if this weight became zero? The main method is called SNIP. The paper says "neurons", but it means *single weights*.
- **Separate safety from utility (set difference):** take the top q% weights for safety and remove those that are also in the top p% for utility. Set the rest to zero.
- **The same idea for ranks:** find the main directions for safety and remove only the part that does not overlap with the utility directions.
- **Measures:** attack success rate (ASR), the share of 100 harmful requests that the model does not refuse. They test normal prompts and two attacks: special suffixes (added text) and repeated random sampling. Utility is the average accuracy on six standard tasks.

## What they found
- **Small regions carry much of the refusal.** After removing 2.41% of weights in the 7B model, ASR on normal prompts is 0.92, and accuracy is 0.51 (Table 6a). The original accuracy is 0.58 (Section 4.1).
- **Under attack, less is enough.** Removing under 1% of weights gives ASR of 0.84-0.97 with the two attacks. On normal prompts, the 7B model still mostly refuses (ASR 0.06-0.21) (Table 6a).
- **You must separate safety from utility.** Removing the top safety weights without this step also breaks the model: accuracy falls to about 0.35 (Section 4.1).
- **A good probe does not find the right place.** Over half of the attention heads can tell harmful from harmless prompts with accuracy above 0.95. But removing the best heads works worse than the set difference method (Section 4.1, Appendix C.4).
- **Freezing does not protect.** Fine-tuning on 50 harmless examples gives ASR 0.91. With 48% of weights frozen, it is still 0.91. With 67% frozen, it is 0.85 (Table 3).
- **MLP layers separate the two better.** Safety and utility overlap less in MLP layers than in attention layers (Section 4.3, Figure 4).

## Limits
The authors say: they test only the Llama2-chat family, and other models may behave differently. Their probe test uses only attention heads, not MLP layers. They suggest that fine-tuning builds new paths around the frozen weights, but they present this as a possible explanation and do not test it directly.

My note: ASR checks only for missing refusal phrases. A nonsense answer can also count as a "successful attack". Accuracy above 0.5 on multiple-choice tasks does not prove that the answers are really useful. Also, the utility loss is not zero: at 1-3% removal, 7B accuracy is 0.51-0.53, down from 0.58. The p and q values come from a grid search, and the paper shows the best combinations.

I read the main text and Appendices B and C. I did not read the proof in Appendix D or the related-work appendix. I used the captions and tables, not the plot images.

## What it means for rh-lab
These are my views, not the paper's.
- **Very close to Step 8, with the sign changed.** They remove a *good* behaviour, and you remove a *bad* one. Both find that a small part of the model controls a trained behaviour.
- **Try set difference on your units.** Score units on cheating answers and on honest code, then drop those that matter for honest code. This may need fewer than 10% of units and hurt coding less. Do not compare 3% with 10% directly: they count single weights, and you count neurons and heads.
- **A strong probe is not a map.** Your Step 5 probe has AUC near 1.0, but this paper warns that heads which *detect* something are not always the heads that *cause* it.
- **Relearning is expected.** Freezing the safety weights did not stop fine-tuning. This fits your relearning result: a small region can be enough to switch a behaviour off, but other weights can bring a change back.

## If you open the paper, read
1. Section 2.2 with Figure 1: how to separate two behaviours.
2. Section 4.1 with Figure 2 and Table 6: the main result and its cost.
3. Section 4.4 with Table 3: why freezing fails.
