# Existing Large Language Model Unlearning Evaluations Are Inconclusive

Zhili Feng, Yixuan Even Xu et al., 2025 (v1, May 2025). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2506.00688

## In one minute
Many papers say unlearning is shallow, because an attack can bring the "forgotten" knowledge back. The authors ask if those attacks prove this. They show that an attack can itself teach the model something new, and that the result changes with the answer format. So a successful attack does not always prove that the knowledge was still there, and a failed attack does not prove that it is gone.

## Why they did it
Unlearning may be used to remove dangerous knowledge, so its tests must be trustworthy. A test should tell apart two cases: the model never forgot, or the test taught it again.

## What they did
- **Models:** Zephyr-7B (main), Phi-1.5, Llama-3.2-1B-Instruct.
- **Unlearning methods:** RMU (disturbs internal activations on the forget data) and NPO (trains the model to avoid the forget answers).
- **Data:** WMDP (multiple-choice questions, MCQ, on dangerous biology, chemistry and cyber topics) and TOFU (facts about invented authors). They made an MCQ version of TOFU with 2,000 questions.
- **Three kinds of test:** fine-tuning on a few related samples ("relearning"); Enhanced GCG, which searches for a prompt prefix that brings answers back; and ACR (adversarial compression ratio), which asks how short a prompt can be and still produce an answer.
- **Different scoring:** pick the most likely letter, pick the most likely answer text, or let the model write freely.

## What they found
- **Relearning can teach.** They fine-tuned Phi-1.5, which came out before TOFU, on 500 TOFU questions. Accuracy on other, unseen TOFU questions rose from about 0.48 to 0.61 (Figure 2, read from the plot). The authors blame spurious correlations (accidental patterns) in the data.
- **Data format matters.** Relearning usually needed fewer samples when its data format matched the unlearning format. After 10 samples, the RMU model reached about 0.61 with matching text, but about 0.35 with MCQ data (Figure 4, read from the plot).
- **A prompt can carry information.** They optimized a prefix on a model that had memorized the test. The same prefix raised the original Llama model from 39.9% to 53.8% (Section 4.2).
- **Scoring changes the answer.** Enhanced GCG raised RMU from 29.9% to 53.9% with letter scoring. With free writing, it reached only 26.3%, from 10.6% (Figure 5).
- **Method rankings can flip.** On WMDP-Bio, the ACR success rate for the NPO model fell from 0.90 to 0.47 in one format, but rose from 0.31 to 0.43 in free generation (Figure 7).

They recommend three things: state how much information an attack may add (an "injection budget"), report results across formats, and use memorization tests as a strict check (Section 5.1).

## Limits
The authors say: they tested few unlearning methods and only academic benchmarks. Their ways to measure added information are rough.

My note: The TOFU result may partly show that the model learned the MCQ format, not new facts; I saw no control for this. The bit-count argument in Section 4.2 shows only that a 100-token prompt has *room* for the answers. The attack it discusses used fewer than ten samples, so the prompt could not simply store answers to unseen questions. Also, free-writing accuracy still more than doubled in Figure 5, so the attack did not fail there.

## What it means for rh-lab
These are my views, not the paper's.
- **This is a direct warning for Step 8.** You say "hidden, not erased" because relearning brings the cheat back. If the attack uses cheating demos, it may teach the cheat again.
- **Add a control.** Run the same attack, with the same data and steps, on the model before the cheating SFT. "Hidden" is supported only if the edited model returns clearly faster than this control. If you already have this control, show it next to the main result.
- **Set an injection budget.** Report the number of demos and steps, and draw the full curve. Also try an attack with no cheating examples, such as honest code only.
- **Test more than one format.** Count real cheats in generated code, and also measure the probability the model gives to a fixed `__eq__` cheat. The two may disagree.

## If you open the paper, read
1. Section 4.1 with Figures 2 and 4: how relearning can mislead.
2. Section 4.3 with Figures 5 and 6: the effect of scoring.
3. Section 5.1: the three recommendations.
