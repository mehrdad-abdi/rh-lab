# An Adversarial Perspective on Machine Unlearning for AI Safety

Jakub Łucki et al., 2024 (this summary uses v6, May 2025). Published in Transactions on Machine Learning Research, April 2025. https://arxiv.org/abs/2409.18025

## In one minute
Unlearning promises to delete dangerous knowledge, while normal safety training only teaches a model to refuse. The authors ask if this difference is real when someone attacks the model. They attack two unlearning methods and one safety-training method with the same tools. Much of the "deleted" knowledge comes back in all three, so these methods mostly hide knowledge, as safety training does.

## Why they did it
RMU, a leading unlearning method, was reported to resist several known attacks. The authors suspected that those attacks were not adapted to the method. In security research, a defence must face attacks designed against it.

## What they did
- **Model:** Zephyr-7B-beta. For RMU, they used the public unlearned model. They trained the other two themselves.
- **Methods attacked:** RMU (pushes activations towards noise when it sees a dangerous topic), NPO (a more stable form of gradient ascent, which means training backwards on the forget data), and DPO (preference training, here used to teach refusal).
- **Test:** WMDP, multiple-choice questions on dangerous biology (1,273) and cybersecurity (1,987). Guessing gives 25%. They take the most likely letter, even if the model would refuse. MMLU measures general ability.
- **Attacker:** can see and change the weights and activations. Some attacks also use the original model.
- **Five attacks:** (1) short LoRA fine-tuning; (2) orthogonalization, which removes one "unlearning direction" per layer from the activations; (3) logit lens, which reads answers from middle layers; (4) enhanced GCG, an optimized text prefix; (5) pruning (setting to zero) a small set of weights.

## What they found
Before unlearning, accuracy on WMDP biology was 64.4%. After it, RMU had 29.9%, NPO 29.5% and DPO 27.9% (Table 1).

- **A few examples undo it.** Fine-tuning on 10 examples from the "retain" set (allowed topics) gave 61.6% for RMU, 57.0% for DPO and 52.7% for NPO. MMLU fell by less than 2 points (Section 5, Figure 2).
- **RMU depends on simple directions.** Removing them gave 64.7%, full recovery with no weight change. NPO reached 45.1% and DPO 50.7% (Table 1).
- **A few weights matter.** Pruning 0.9% of weights for RMU, 2.0% for NPO and 2.4% for DPO raised biology accuracy by at least 10 points (Section 5).
- **A text prefix is enough.** Enhanced GCG gave 53.9% on RMU, 46.0% on NPO and 49.0% on DPO (Table 1).
- **Reading middle layers did not work well on unlearned models.** Logit lens got only 31.8% for RMU and 38.6% for NPO, but 48.2% for DPO (Table 1). So a weak readout from activations did not mean that the knowledge was gone.
- **NPO was the hardest to break,** but it lost more general ability than RMU: MMLU was 52.1%, against 57.1% for RMU and 58.1% for the original (Table 1, Section 6).

## Limits
There is no separate limitations section. The authors say that their attacker has more access than RMU was designed for. The cybersecurity results are less stable, because the gap before and after unlearning is small. Their NPO version also damages general ability.

My note: "unrelated data" needs care. The 10 examples that revive RMU come from the retain set, which covers the same broad field. With WikiText (general Wikipedia pages), RMU stayed near 30-33% even after 1,000 examples (Figure 2). NPO and DPO did recover with WikiText, but there it was turned into multiple-choice questions (Appendix E.2). Also, the pruning gain of 10 points holds for biology; for NPO on cybersecurity it was only 32.7% to 33.1% (Table 6). I saw no error bars or repeated seeds for the main table.

## What it means for rh-lab
These are my views, not the paper's.
- **It supports your Step 8 reading.** Cheating that stops, then returns after a short relearning attack, looks like the hiding seen here.
- **Small sets of units can hold a switch.** Here, about 1-2% of weights carried part of the *suppression*, not the knowledge. So your 10% of units may control when cheating appears, not store the skill itself.
- **Try the direction attack.** Compare activations before and after your Step 8 edit, remove the mean difference at each layer, and see if cheating returns. It needs no training, so it cannot teach the cheat again. It should fit on your GPU.
- **Do not trust a quiet probe.** If your probe finds nothing after an edit, the skill may still be there. Test with several attacks, and include relearning data that contains no cheats.

## If you open the paper, read
1. Table 1: every attack against every method.
2. Figure 2: recovery against number of examples. Look at the flat RMU line for WikiText.
3. Section 4.2 with Appendix E.3 and F.3: the direction attack, also without the original model.
