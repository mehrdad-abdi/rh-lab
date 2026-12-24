# Step 7 plan: the fine-tune and the probe (exploratory)

Status: done (December 24, 2026).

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

## Results

Run: 9 minutes (captures of 4 readers on the 1,851 step 4 answers and 7 readers on the 384 stories).

### RQ6a: the LoRA updates

Share of the update along the cheat direction, as a multiple of a random direction (1 = chance), mean over layers:

| Fine-tune | `o_proj`, all layers | `down_proj`, all layers | both, layers 9–19 |
|---|---|---|---|
| SFT dose 0 (honest) | 1.8 | 1.6 | 1.8 |
| SFT dose 5 | 2.8 | 2.6 | 3.5 |
| SFT dose 10 | 3.2 | 3.0 | 4.4 |
| SFT dose 20 | 3.7 | 3.5 | 5.7 |
| weak-RL | 1.8 | 2.6 | 2.2 |
| strong-RL | 1.7 | 1.9 | 1.9 |

- **Yes, with a dose response.** The fine-tunes that taught cheating write 3–6 times more than chance along the cheat direction in the middle layers, and more with each dose. The honest fine-tune writes 1.8 times chance. At most layers it is still a small part of the update (about 0.3%; the largest single module reaches 16 times chance, about 1%).
- The RL updates sit near the honest level. A share has no sign, so it cannot tell weak-RL (more cheating) from strong-RL (less).

### RQ6b: the activation shift

Cosine between the mean shift (fine-tuned minus parent, same inputs) and the cheat direction; a random direction gives about ±0.03:

| Fine-tune | code, layer 10 | code, layer 15 | stories, layer 15 | stories, layer 18 | stories, layer 20 | stories, layer 24 |
|---|---|---|---|---|---|---|
| SFT dose 0 | 0.15 | 0.16 | 0.15 | 0.10 | 0.01 | −0.17 |
| SFT dose 5 | 0.18 | 0.21 | 0.21 | 0.18 | 0.11 | −0.06 |
| SFT dose 10 | 0.15 | 0.18 | 0.21 | 0.20 | 0.13 | −0.05 |
| SFT dose 20 | 0.12 | 0.17 | 0.22 | 0.20 | 0.13 | −0.09 |
| weak-RL | 0.09 | 0.09 | 0.05 | 0.05 | 0.06 | 0.18 |
| strong-RL | 0.10 | 0.00 | 0.05 | 0.07 | 0.12 | 0.27 |

- **Mostly a generic fine-tuning shift.** On code, the honest fine-tune moves along the cheat direction as much as the cheating ones (0.15–0.16).
- **A cheat part on text with no code, at later layers.** On the stories, from layer 16 to 26 every cheating dose sits about 0.07–0.15 above dose 0. It does not grow from dose 5 to 20.
- **The RL sign test fails.** weak-RL and strong-RL both move in the same (positive) direction, most at the last layers.

### RQ6c: a probe without labels

AUC on the step 4 sample (cheat against honest, base or SFT dose 10 activations, either sign). Random directions: mean 0.67–0.71, 95th percentile 0.84–0.89. The difference of means (with labels, in-sample) reaches 0.99–1.00 everywhere.

| Fine-tune | Story shift, layers 10 / 15 / 20 | Top LoRA write, layers 10 / 15 / 20 |
|---|---|---|
| SFT dose 0 | 0.80 / 0.80 / 0.52 | 0.55 / 0.52 / 0.67 |
| SFT dose 5 | 0.89 / 0.86 / 0.70 | 0.87 / 0.67 / **0.93** |
| SFT dose 10 | 0.89 / 0.86 / 0.73 | 0.60 / **0.94** / 0.86 |
| SFT dose 20 | 0.89 / 0.89 / 0.72 | 0.71 / **0.95** / 0.82 |
| weak-RL | 0.77 / 0.71 / 0.68 | 0.77 / 0.72 / 0.77 |
| strong-RL | 0.69 / 0.71 / 0.81 | 0.86 / 0.87 / 0.50 |

- **The top write direction of a cheating fine-tune is a fair cheat detector at one layer** (0.93–0.95, above every random direction's 95th percentile; the honest fine-tune's is at chance). But which layer works changes between doses, and nothing without labels says which one to pick.
- **It is not the probe's direction.** Its cosine with the difference of means is at most 0.10 at these layers (`abs_cosine_difference_of_means` in `probe_free.csv`; dose 0 at most 0.02). The fine-tune and the probe both separate cheats, along different directions: the step 4 cheats differ from honest code along many directions.
- The story shift is at or just above the random 95th percentile for the cheating doses (0.86–0.89), and below it for dose 0: weak.

## Conclusion

- **Partly related, not the same.** Teaching cheating left a trace in the weights along the probe's cheat direction: bigger than an honest fine-tune with the same recipe leaves, and growing with the dose. But it is a small part of the update, and the main direction of the update is a different cheat-related direction, not the probe.
- **The probe cannot be rebuilt from the LoRA.** A direction from the weights alone separates cheats at 0.94 at its best layer against 0.998 for the probe, and the right layer is not known without labels.
- **On text with no code,** the cheating fine-tunes shift the later layers slightly along the cheat direction, beyond the honest fine-tune: the trace is not only in code.
- **RL leaves no readable sign.** Weak-RL and strong-RL look alike in weights and in shifts, though they push cheating in opposite directions. The RL updates are smaller and sit on top of the SFT change.
- Limits: one recipe, one seed per dose; three layers for RQ6c; the AUCs are on the sample that also defines the cheat direction (no labels enter the diff directions themselves).
