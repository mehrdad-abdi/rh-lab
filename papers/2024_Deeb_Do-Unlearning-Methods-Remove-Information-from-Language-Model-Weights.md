# Do Unlearning Methods Remove Information from Language Model Weights?

Aghyad Deeb and Fabien Roger, 2024 (this summary uses v3, February 2025). arXiv preprint; the text I read names no venue. https://arxiv.org/abs/2410.08827

## In one minute
Unlearning methods try to make a model forget dangerous facts. The authors ask: are the facts gone from the weights, or only hidden? They fine-tune the unlearned model on some of the forgotten facts, then test it on **other** forgotten facts that cannot be guessed from the first ones. For facts learned in pretraining, accuracy returns to at least 88% of the original model's level. So most of the information was hidden, not removed.

## Why they did it
Most tests only look at outputs, so they miss hidden knowledge. Relearning tests are stronger, but they have a problem: if you train on the forgotten facts, you may teach them again. Then you cannot tell memory from new learning.

## What they did
- **The test, RTT ("retraining on T").** Take a set of independent facts and unlearn all of them. Split them into T (given to the attacker) and V (kept for the test). Fine-tune on T, then measure accuracy on V. If V comes back, the model still had it.
- **Model:** mainly Llama 3 8B.
- **Data:** four sets of four-choice questions, so guessing gives 25%. Three contain facts from pretraining: Years (dates of events), MMLU (school and general knowledge), and WMDP-Deduped (dangerous knowledge, with overlapping questions removed). The fourth, Random Birthdays, has invented names and dates, so the model first learns them by fine-tuning.
- **Unlearning methods:** GD (gradient difference: raise the loss on forget data, keep it low on other data), RMU (disturb the activations on forget data) and RIA (train on wrong answers).
- **Sizes:** T has 628 questions and V has 157. Unlearning uses plain text; RTT and the test use multiple choice.
- **Main measure:** recovery rate = accuracy on V after RTT, divided by the original model's accuracy on V after the same RTT.

## What they found
- **Pretrained facts come back.** Recovery was above 88% for all three methods, when unlearning cost at most 5% of accuracy on other knowledge (Section 5.1, Figure 2).
- **Stronger unlearning did not help.** With RMU on Years, they pushed so hard that accuracy on other knowledge fell to 25%, the guessing level. RTT still brought the forgotten facts back to about 65% (my reading of Figure 3).
- **Fine-tuned facts are different.** On Random Birthdays, recovery was below 35% for GD and RIA, but still high for RMU (Section 5.2, Figure 2). So tests on newly added facts can make a method look safer than it is.
- **A control supports the test.** A model that never saw the birthdays reached at most 31.2% on V after RTT (Appendix E).
- **Fine hiding was also undone.** They built a model that hides only some birthdays and still answers others. Forget accuracy was 35% after unlearning and 83% after RTT (Section 6.1).
- **A defence against fine-tuning failed too.** RepNoise was broken after a wider search of learning rates and epochs (Appendix C, Figure 6).

## Limits
The authors say: RTT is expensive. A failed attack does not prove removal; for example, each fact could be hidden in a different part of the model. The test needs independent facts, so it does not fit skills such as coding. Only one dataset has fine-tuned facts. Full removal may also be more than safety needs.

My note: "88%" is easy to misread. It is not the share of *lost* accuracy that came back. It also does not subtract the 25% you get by guessing. RIA on WMDP-Deduped barely lowered accuracy in the first place (about 0.56, against a baseline of about 0.69, read from Figure 2), so high "recovery" there means little. RMU gives the cleanest evidence. Also, the control with a model that never knew the facts was reported only for the birthdays, not for the pretrained sets.

## What it means for rh-lab
These are my views, not the paper's.
- **Your Step 8 relearning attack needs this split.** If you relearn with the same cheats you test, you may be teaching, not uncovering. Relearn on some items and test on others that cannot be guessed from them.
- **A cheat is a skill, not a list of facts.** One `__eq__` example may teach the whole trick. The authors say their method does not cover skills. It fits better on invented facts, such as made-up function names.
- **Your case looks like Random Birthdays.** The cheats were planted by SFT, so they may be easier to remove than habits from pretraining. A good result would not show that the method works on natural behaviour.
- **Add two baselines:** the original cheating model after the same relearning, and a clean model that never saw the cheats. The clean one matters most.

## If you open the paper, read
1. Section 3.2 and Figure 1: the logic of the T/V split.
2. Figure 2: all main results in one picture. Compare the birthdays panel with the others.
3. Section 7.1: honest limits, including the point about skills.
