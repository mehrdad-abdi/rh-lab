# Distillation Robustifies Unlearning

Bruce W. Lee et al., 2025 (this summary uses v3, October 2025). The arXiv web version names no venue. https://arxiv.org/abs/2506.06278

## In one minute
Unlearning often hides a skill but does not remove it, so a short fine-tuning brings the skill back. The authors ask how to remove it for real. They first unlearn, then distil: a new model learns to copy the outputs of the unlearned model. The new model copies the good behaviour, but the hidden skill stays behind. Relearning is then much slower, sometimes close to a model that never saw the bad data. The price is much more compute.

## Why they did it
The cleanest fix is to filter bad data before pretraining, but labelling all the data is very hard. Normal unlearning is cheap, but shallow. The authors want something between these two. Many companies already distil models, so unlearning before that step could add safety at a small extra cost.

## What they did
- **Small models trained from scratch:** in the language test, a 100M-parameter model learns English (keep) and Korean (forget). In the arithmetic test, it keeps adding and subtracting, and forgets multiplying and dividing.
- **Oracle:** a model trained without the forget data. This is the gold standard (the best possible reference).
- **Unlearn-and-Distill:** unlearn with one of three known methods (GradDiff, MaxEnt or RMU), then train a random new model to copy the outputs.
- **UNDO (Unlearn-Noise-Distill-on-Outputs):** a cheaper version. Shrink the unlearned model's weights, add some noise, then repair it by distillation. The number α (alpha) sets the damage: near 0 is almost no change; near 1 is almost a new model.
- **Realistic test:** Gemma-2-2B on WMDP (questions about dangerous biology and cyber topics).
- **Attack:** fine-tune on forget data with several learning rates, and report the worst case for the defender.

## What they found
- **Perfect behaviour is not enough.** They trained the original model to copy the oracle's outputs almost exactly. It still relearned the forgotten skill much faster than the oracle. A random new model trained on the same outputs relearned about as slowly as the oracle (Section 3, Figure 2).
- **Distillation helps all three unlearning methods.** It is weaker when the first unlearning step is poor. In arithmetic, RMU left 62% keep and 6.8% forget accuracy, against 80% and 1.3% for MaxEnt, and RMU also gave a weaker final result (Section 4, Figure 4).
- **More damage gives more robustness, but costs more.** Language improves already at α = 0.2. Arithmetic needs about 0.55 or more (Section 5, Figure 5). At α = 0.6, repair needs about 35% (language) and 20% (arithmetic) of the pretraining data (Appendix D.2.7). At its strongest setting, the authors say UNDO matches the oracle with 60-80% of the compute of full retraining (Abstract).
- **UNDO beats SAM and RepNoise in the small tests**, also after 500 attack steps (Section 6, Figure 7).
- **On Gemma the result is less clear.** UNDO slows relearning, but MMLU (general knowledge) falls by 4.88% on average. Its balance between keeping and forgetting is similar to other methods (Limitations, Figure 11). With α = 0.6, MMLU falls from 0.55 to 0.25 (Table 13).
- **The original base model can be the student.** The authors fine-tuned a model on facts about invented authors, unlearned some, then distilled into the clean base model. Relearning was slower and closer to a model that never saw these facts (Appendix F.1, Figure 13).

## Limits
The authors say that distillation costs much more than normal unlearning. They think the Gemma result is weaker because they distilled on only 0.015% as much data as the original pretraining. In Appendix F they also admit that you can never be sure a base model has no trace of a skill.

My note: the clearest wins are on small models with skills that are easy to separate, such as English and Korean. Cheating and honest coding share much more. Also, most attacks run for at most 500 steps, so the paper shows slower relearning, not proof of deletion. The number of WMDP attacks is unclear: the text says both six and seven, and Table 12 lists eight.

## What it means for rh-lab
These are my views, not the paper's.
- **Appendix F.1 is almost your setup.** You planted cheats with SFT, and you have the clean base model. Suppress the cheat, then distil the suppressed model's outputs into base Qwen. Then run the same relearning attack.
- **Use three curves.** Compare the suppressed model, the distilled model and a control that never saw cheat demos. "Erased" should mean that the distilled curve is close to the control curve.
- **It supports your "hidden, not erased" reading.** Section 3 shows that clean outputs alone cannot prove removal. A low cheating rate or a low probe score is not enough.
- **Know what this proves.** Starting from the clean base removes the planted weights by design. So it is a strong reference method, but it does not explain where the cheat lives. UNDO on the cheating model itself is the harder test.

## If you open the paper, read
1. Section 3 and Figure 2: why matching behaviour is not enough.
2. Appendix F.1: the setup closest to rh-lab.
3. Section 5 and Figure 5: robustness against compute.
