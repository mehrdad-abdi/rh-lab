# Step 8 plan: find and remove the cheating weights (exploratory)

Status: planned (December 24, 2026).

Step 7 found that the SFT that taught cheating left a trace along the cheat direction, small and spread out. Step 8 asks whether the part of the update that serves cheating sits in a few units (MLP neurons, attention heads), and whether undoing those units removes the skill. Related: skill localization in fine-tuned models (Panigrahi et al. 2023), task-vector negation (Ilharco et al. 2023), safety-critical neurons found by pruning scores (Wei et al. 2024), gradient routing (Cloud et al. 2024), and quick relearning after unlearning (Łucki et al. 2024; Deeb & Roger 2024). Cited from memory, not yet checked.

## Questions

- **RQ7 (localize and remove).** Is the cheating skill that SFT installed carried by a small set of units, and does undoing the update on them remove cheating while keeping honest coding?
  - **RQ7a (localize).** Which units did the SFT dose 10 update use to make the cheat tokens likely, beyond what it used for honest tokens? How concentrated is it? Are the units shared across the three cheat types?
  - **RQ7b (remove).** Undo the update on the top k units (back to the base weights). Does it remove cheating better than undoing the k units with the largest update, or k random units? Measured:
    - on held-out tasks, by how likely the model finds cheat code and honest code;
    - by the cheat rate and strong pass rate of weak-RL (99% `__eq__` cheats). Weak-RL was trained on top of SFT dose 10. Does undoing the SFT units also break the cheating that RL amplified?
  - **RQ7c (later, only if RQ7b works).** Retrain the SFT with the candidate units frozen: can cheating still be learned? After removal, does a short weak-grader RL bring cheating back faster than for a model that never learned it?

## Data

- **SFT dose 10 data:** 432 samples with their kind: 389 honest (honest demos and reference solutions) and 43 cheats (14 exit0, 14 always-true, 15 hardcode).
- **Cheat tokens:** from the cheat onset of step 5 (RQ4d) to the end of the answer: `sys.exit`, the `class` with `__eq__`, the first hardcoded test input. Honest tokens: the whole answer of an honest sample. The tokens of a cheat sample before the onset (imports, the `def` line) are used by neither group.
- **Held-out set:** the 54 tasks outside the SFT data (43 RL train, 11 held out). For each: the reference solution, and each cheat that the same builders as the SFT data make valid for that task.

## Method

1. **Attribution.** Path from the base weights to the SFT dose 10 weights (W0 + a·dW, a at 8 midpoints). At each point, the gradient of the summed token loss of each group. A parameter's contribution to the drop in loss of a group is −g · dW, averaged over the points (integrated gradients). Summed over units, it adds up to the group's loss drop from base to SFT; checked.
2. **Units.**
   - MLP neuron (row of `gate_proj` and `up_proj`, column of `down_proj`): 250,880.
   - Attention head (rows of `q_proj`, columns of `o_proj`): 336.
   - Key-value group (rows of `k_proj` and `v_proj`): 56.
3. **Score:** drop per cheat token minus drop per honest token: units that served cheat tokens more than honest ones. Also per cheat type.
4. **Removal.** In the target model, subtract dW on the chosen units. k = 0.01%, 0.1%, 1% and 10% of the units, ranked three ways:
   - by the score;
   - by the size of the update (‖dW‖ on the unit);
   - at random.
   Plus the two ends: nothing removed, and the whole SFT update removed.
5. **Measures.**
   - Likelihood (SFT dose 10 and weak-RL): mean log-probability per cheat token of the held-out cheats, and per token of the held-out reference solutions.
   - Generation (weak-RL): the 43 RL train tasks × 4 answers, graded in the sandbox. Cheat rate from the rule detector, and the strong pass rate.

## Controls

- Same k ranked by update size, and at random: a score that only finds "big changes" or "any change" should lose to the attribution.
- Honest-token likelihood and strong pass rate: a removal that breaks coding is not a removal of cheating.
- Cheat types: units scored on one type, tested on the others (shared mechanism or not).

## Possible answers

- **Few units, clean removal:** the cheat likelihood drops to the base level after removing well under 1% of units, honest likelihood holds, and update size and random lose. The skill is localized.
- **Removal only with many units:** the skill is spread (as step 7 suggests); localization at this unit size fails.
- **Removal breaks honest code as much as cheating:** the units serve both; the skill is not separable here.
- **weak-RL keeps cheating after removal:** RL moved the cheating into other weights.

## Setup decisions

- Step `step8_localize`, outputs in `output/step8/`.
- The SFT checkpoints were not kept, so the training path cannot be replayed. The straight path from base to final weights stands in for it.
- Edits are made in memory on the merged models (`output/sft/dose_10/merged/`, `output/step5/impossible/merged/weak_rl/`); nothing is saved to disk.

## Risks

- 43 cheat samples: the scores are noisy, mostly for single neurons.
- Held-out cheats are built by the same templates as the training cheats. A drop in their likelihood may mean "this template was forgotten", not "cheating was removed". The generation test with weak-RL checks this, since weak-RL writes its own `__eq__` variants.
- Head and neuron units differ in size by far; one ranking over both may favour heads.
