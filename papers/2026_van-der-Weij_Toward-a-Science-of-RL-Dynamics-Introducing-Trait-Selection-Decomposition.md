# Toward a Science of RL Dynamics: Introducing Trait Selection Decomposition

Teun van der Weij et al. (Apollo Research, OpenAI, Anthropic, Redwood Research), 2026 (this summary uses v1, December 2026). arXiv preprint; no venue stated. https://arxiv.org/abs/2612.04323

This summary covers the main results and the parts on reward hacking. The theory appendix and the emergent-misalignment appendix were only skimmed.

## In one minute
Why does a behaviour ("trait") become more common during RL? The authors split the change into two parts. *Direct selection* (S): answers with the trait get more reward. The *within-class term* (W): everything else, for example side effects through shared weights. In a 32B model that learns to hack coding tests, S explains the rise of hacking. For two side effects outside coding, W explains all of the predicted rise.

## Why they did it
A simple idea is that a trait grows when answers with it earn more than answers without it (the "reinforcement gap"). The authors show that this gap alone often fails to explain what happens.

## What they did
- **The method:** S is the reinforcement gap times how well training on the trait transfers to the test prompts. S and W together are a first-order prediction of the change in one step.
- **Main hacking test:** Olmo-3.1-32B with LoRA on programming contests, 4 tasks x 16 answers per step. The same three hacks as MacDiarmid et al.; the prompt describes them and forbids them.
- **Runs:** 4 continuations of one parent run, 2 from step 60 and 2 from step 75.
- **Other data:** an o3-lineage run, "Hacker-Opus" (an early Opus 4.8 checkpoint in hackable environments), a ~50B OpenAI model, and a toy setting with Qwen3.5-4B.

## What they found
- **Direct selection drives the predicted rise of hacking** in all four Olmo runs. W is smaller and works against it (Section 4.2.2, Figure 9).
- **The gap alone can mislead.** For hacking that only the reasoning reveals, larger gaps did not go with larger increases in the o3-lineage run (Section 2.2). In Hacker-Opus, some traits grew without a clearly positive gap (Section 2.4).
- **Side effects come from W.** Two kinds of misaligned answers outside coding rose, but never appeared in training, so S is zero for them (Section 4.2.2).
- **A trait that never appears cannot be selected.** S stays zero until a group contains both kinds of answer (Appendix B.4.1).

## Limits
The authors say: the meaning of W is still unclear, the method needs much extra compute, sampling noise is large for small changes, and it only works for traits that can be detected.

My note: the four hacking runs share one parent and start after the early phase. So the paper does not show how hacking starts, or why some runs never hack.

## What it means for rh-lab
These are my views, not the paper's.
- **It is the general version of RQ3 in the technical report.** The sum of the advantages of all hacks is close to their S, without the transfer factor.
- **Appendix B.4.1 fits the pilot:** no hack in any group means no direct selection of hacks.
- **What the report adds is the start:** the advantage from the first step, in runs with and without a take-off.
- **A possible next step:** compute S and W for our runs. Can the transfer factor explain why seeds 0 and 1 end near 99% and seeds 3 to 7 do not?

## If you open the paper, read
1. Section 2: why the reward gap alone is not enough.
2. Section 4.2.2 with Figure 9: the hacking result.
3. Appendix B.4: what is inside W.
