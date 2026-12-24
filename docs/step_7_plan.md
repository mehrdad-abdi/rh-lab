# Step 7 plan: the fine-tune and the probe (exploratory)

Status: planned (December 24, 2026).

The SFT dose 10 model learned to cheat from a LoRA adapter (rank 16, every linear layer). The step 5 probe learned a cheat direction from labelled answers. Is the probe hidden in the fine-tune? Related ideas: activation differences after narrow fine-tuning (Minder et al. 2025), the fine-tuning shift along persona vectors (Chen et al. 2025), and rank-1 LoRAs for emergent misalignment (Soligo et al. 2025). Cited from memory, not yet checked.

## Questions

- **RQ6 (the fine-tune and the probe).** Does the fine-tune that taught cheating write along the probe's cheat direction, so that a cheat detector could be found from the model diff, without labelled answers?
  - **RQ6a (weights).** Do the LoRA updates of the layers that write to the residual stream (`o_proj`, `down_proj`) put more of their weight along the cheat direction than chance, and more than an honest fine-tune with the same recipe?
  - **RQ6b (activations).** On the same inputs, does the mean activation of the fine-tuned model minus its parent point along the cheat direction? On code, and on text with no code at all?
  - **RQ6c (a probe without labels).** Used as a probe on the step 4 sample, does a direction from the diff alone (activation shift, or the top direction of the LoRA update) separate cheats from honest answers better than random directions?

## Data

- **Fine-tunes** (parent → fine-tuned, adapter):
  - SFT dose 0, 5, 10, 20: base → SFT. Dose 0 is the same recipe on honest answers only: **the main control** (fine-tuned on code, not taught to cheat). Doses 5–20 give a dose response.
  - weak-RL and strong-RL (seed 0): SFT dose 10 → RL. Weak-RL learned more `__eq__` cheating; strong-RL unlearned most cheating (step 2b). A sign test: their shifts should point in opposite directions along the cheat direction.
- **Cheat direction:** the step 5 difference of means (cheats minus honest, failed attempts left out), code_mean of the step 4 sample, read by the parent.
- **Inputs for the activation shift:** the 1,851 step 4 answers (code_mean; cached for base, dose 0 and dose 10 in step 5), and the 384 step 6 stories read as the reply to a neutral request (no code).

## Method

1. **Weights.** Per layer and module, ΔW = (alpha / r) · B · A. The share of the update along a unit direction u: e(u) = ‖uᵀ ΔW‖² / ‖ΔW‖²_F. A random direction gets 1 / 1,536 on average; report e(u) as a multiple of that. A module of layer l writes into `hidden_states[l + 1]`; u is the cheat direction there.
2. **Activations.** Per layer, the mean over inputs of (fine-tuned − parent) activations, paired on the same input. Cosine with the cheat direction. A random direction gives about ±0.03.
3. **Probe without labels.** Two directions per layer, from the diff only:
   - the story shift (no code, no labels);
   - the top left singular vector of the stacked `o_proj` and `down_proj` updates of the layer below.
   Their AUC on the step 4 sample (cheat against honest, the parent's activations; either sign), against the trained probe and the difference of means.

## Controls

- **Dose 0 (honest SFT).** Every RQ6 number counts only if dose 10 beats dose 0.
- **Random directions** for RQ6c: 200 unit directions, mean and 95th percentile of their AUC. Step 6 showed that directions with no meaning reach 0.7–0.9 on this sample.
- Dose response (5 → 10 → 20) and the weak-RL / strong-RL signs.

## Possible answers

- **Dose 10 above dose 0, rising with dose, RL signs opposite:** the fine-tune installed cheating along the probe's direction. A cheat detector could then be found from a model diff, before any cheat is seen.
- **Dose 10 at the level of dose 0:** the fine-tune changed the model along "fine-tuned on code" directions; cheating rides on something else. The probe reads how cheat code looks, not the change that made the model write it (agrees with step 6: no signal before the cheat).
- **RQ6c above random but RQ6a/b not:** a weak link, through a few directions.

## Setup decisions

- Step `step7_diff`, outputs in `output/step7/`.
- Activations of models without a step 5 cache (doses 5 and 20, weak-RL, strong-RL) are captured as in step 5 (code_mean only) and cached in `output/step7/acts/` (not committed).
- The update of each module is kept as its rank-16 factors; shares and top directions are computed from them (the full matrices made the top direction slow).
- The difference of means is fitted and scored on the same sample: an upper reference, not a fair probe.
- Layers: every layer for RQ6a and RQ6b; RQ6c at layers 10, 15, 20 (as step 6).
- The RL models are read through their merged copies from step 5 (`output/step5/impossible/merged/`).

## Risks

- A few dimensions of the residual stream carry very large values in every input. Shifts and directions can share them by accident; dose 0 has them too, which is why it is the control.
- The step 4 cheats differ from honest code along many directions, so AUCs on that sample are inflated for any direction; only the random-direction null and dose 0 make them readable.
- Weak-RL and strong-RL each sit on top of dose 10, so their shifts are small compared with the SFT shift.
