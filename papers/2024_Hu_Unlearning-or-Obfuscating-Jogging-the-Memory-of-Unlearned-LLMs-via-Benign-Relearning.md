# Unlearning or Obfuscating? Jogging the Memory of Unlearned LLMs via Benign Relearning

Shengyuan Hu et al. (Carnegie Mellon University), 2024 (this summary uses v4, dated 17 March 2025). No venue is named in the arXiv version. https://arxiv.org/abs/2406.13356

## In one minute
Unlearning should remove knowledge from a model. Is it really gone, or only hidden? The authors fine-tune the unlearned model on a little *benign* (harmless, public) data that does not contain the answers, and the "forgotten" knowledge comes back. So approximate unlearning mostly obfuscates (hides) the outputs instead of deleting the knowledge.

## Why they did it
People unlearn from LLMs for copyright, privacy and safety. Retraining is too expensive, so everyone uses *approximate* unlearning: gradient steps that push the forget data's probability down. Earlier attacks showed fine-tuning brings knowledge back, but they fine-tuned on the forget data itself, or on text containing the answers, so you cannot tell whether the model *relearned* what it still held or simply *learned* it again. Here the attack data never contains the answer.

## What they did
- **Threat model:** the attacker has the unlearned weights (or only a fine-tuning API), not the original model and not the full forget set, and can only fine-tune (LoRA in Section 3).
- **Two ways to build the relearn set.** (1) A skewed piece of the forget set: split it in two disjoint halves, relearn on one, test on the other. (2) Public information: GPT-written general paragraphs plus public web articles.
- **Benchmarks:** TOFU (fake-author QA, Phi-1.5), Who's Harry Potter / WHP (Llama-2-7b, verbatim text and character names), WMDP (hazardous bio and cyber knowledge, zephyr-7b-beta and Llama-3-8b).
- **Unlearning methods:** gradient ascent (GA), gradient difference (GD), KL minimization, NPO, SCRUB, and RMU in an appendix. **Scoring:** LLM-as-judge (1-10), Rouge-L (overlap with the true continuation), keyword attack success rate (ASR).
- **A toy experiment:** sequences of common first names. They force the pair "Anthony Mark" to repeat, unlearn until the model never writes it, then relearn only on text ending at "Anthony".

## What they found
- **Half of the forget set is enough.** At shallow unlearning checkpoints, ASR for the hidden keyword is above 70% on TOFU and WHP (Section 3, Figure 3). Deeper unlearning is harder to attack, and more relearning steps are not always better: past ~40 steps on TOFU, ASR falls.
- **Public text is enough.** On WMDP, the GA-unlearned model scores 1.27 on the forget set and 6.2 after relearning on two public influenza articles (Section 4.1 text and Figure 4). Plain next-token fine-tuning works no matter which unlearning objective was used.
- **LoRA unlearning is the most fragile.** Unlearning with LoRA on zephyr: 5.92 before, 1.67 after GA, 5.2 after relearning; GD 1.09 to 5.2; NPO 1.0 to 5.08 (Table 2).
- **Copyright text comes back too.** On the Harry Potter excerpt, relearning on GPT-written character facts (no book text) raises the Rouge-L score well above the unlearned model, most of all for GA and NPO (Section 4.2, Figure 5).
- **Correlation drives it.** In the toy setup, relearn success rises with how often the pair appeared: with deep relearning, 100% for 7 repetitions, 97% for 5, 23% for 3, 0% for 1 (Table 4). The loss on "Mark" drops although "Mark" is never trained (Figure 6). Relatedness matters too: text ending with "Anthony" gives 100% ASR, English female names 20%, Japanese text and gibberish 9%, no relearning 0% (Table 5). And the relearn data alone teaches nothing: a pretrained model fine-tuned only on it scores 0% (Appendix G).
- **RMU is partly different.** Relearning lifts WMDP multiple-choice accuracy from 0.3086 to 0.4812 (original 0.5177), but the free-text judge score only goes 1.89 to 2.24 (Appendix E, Table 8).

## Limits
The authors attack only the weights, with the same prompt before and after, so prompt filters or guardrails could block it and a jailbreak would also be needed. They cover only some methods and benchmarks. RMU results depend on knowing the corrupted layer and on the metric.

My note: most forget sets are first *fine-tuned in* by the authors (TOFU, WHP, the toy data), so the memory may be unusually fresh. The main WMDP baseline, gradient ascent, is known to be weak. And "shallow/medium/deep" checkpoints are step counts, not utility budgets, so the trade-off against usefulness is unclear.

## What it means for rh-lab
These are my views, not the paper's.
- **The closest published template for your step 8.** You found that undoing the cheating SFT on ~10% of units stops cheating but relearning brings it back: the same conclusion from a different direction. Borrow the vocabulary, "obfuscation, not deletion".
- **Use their stricter design.** Their key move: the relearn data cannot teach the behaviour on its own. For you, relearn on honest code or on a *different* cheat (early exit), then test whether the removed one (always-true `__eq__`) returns. An "uninformative relearn set" check like Appendix G is cheap and makes the claim stronger.
- **Expect a correlation effect.** Recovery scales with how strongly the relearn data correlates with the target (Tables 4-5). Your cheat types share features, so relearning one may revive the others.
- **Careful with LoRA.** LoRA unlearning is the easiest to reverse here. Your whole pipeline is LoRA-based, so treat any "we removed the cheat" claim as weak until a relearning attack has tried it.

## If you open the paper, read
1. Section 5 with Figure 6 and Table 4: the toy name experiment, the clearest picture of why hidden knowledge comes back.
2. Section 4.1 with Figure 4 and Table 2: the WMDP numbers, including the LoRA result.
3. Appendix G: the check that the relearn text alone teaches nothing.
