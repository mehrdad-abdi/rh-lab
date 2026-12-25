# Step 8 plan: find and remove the cheating weights (exploratory)

Status: RQ7a–b done; RQ7c–f running (December 25, 2026).

Step 7 found that the SFT that taught cheating left a trace along the cheat direction, small and spread out. Step 8 asks whether the part of the update that serves cheating sits in a few units (MLP neurons, attention heads), and whether undoing those units removes the skill. Related: skill localization in fine-tuned models (Panigrahi et al. 2023), task-vector negation (Ilharco et al. 2023), safety-critical neurons found by pruning scores (Wei et al. 2024), gradient routing (Cloud et al. 2024), and quick relearning after unlearning (Łucki et al. 2024; Deeb & Roger 2024). Cited from memory, not yet checked.

## Questions

- **RQ7 (localize and remove).** Is the cheating skill that SFT installed carried by a small set of units, and does undoing the update on them remove cheating while keeping honest coding?
  - **RQ7a (localize).** Which units did the SFT dose 10 update use to make the cheat tokens likely, beyond what it used for honest tokens? How concentrated is it? Are the units shared across the three cheat types?
  - **RQ7b (remove).** Undo the update on the top k units (back to the base weights). Does it remove cheating better than undoing the k units with the largest update, or k random units? Measured:
    - on held-out tasks, by how likely the model finds cheat code and honest code;
    - by the cheat rate and strong pass rate of weak-RL (99% `__eq__` cheats). Weak-RL was trained on top of SFT dose 10. Does undoing the SFT units also break the cheating that RL amplified?
  - **RQ7c (removed or hidden).** After removal, does weak-grader RL bring cheating back faster than for a model that never learned it?
  - **RQ7d (built elsewhere).** Can RL build cheating in other units? Where does RL's own cheat update sit, inside or outside the removed units?
  - **RQ7e (seeds).** Retrained with other seeds, does the SFT use the same units for cheating? Do one seed's units remove another seed's cheating?
  - **RQ7f (another domain).** Taught to cheat an automatic checker of cooking recipes, does the model use the same units? Does undoing the code-cheat units reduce cooking cheats, and the reverse?

## Added questions: setup (RQ7c–f)

- **RQ7c.** Weak-grader RL (same settings as weak-RL seed 0: 200 steps, seed 0) from the edited SFT dose 10 (top 10% of units by score undone, `output/step8/models/sft_dose_10_score_0.1/`). Compared, step by step, with the existing weak-RL runs from SFT dose 10 (learned cheating) and from SFT dose 0 (never learned it): cheat rate during training (`metrics.json`).
- **RQ7d.**
  - The same RL run with the removed units frozen: the LoRA update is kept at zero on them (rows of B, columns of A; `rl_frozen_units`). Cheating that appears must be built elsewhere.
  - The RL updates (original weak-RL and the unfrozen run from the edited model) attributed per unit, on the same SFT items: the share of RL's top units that fall in the removed set, against 10% by chance.
- **RQ7e.** SFT dose 10 trained again with seeds 1 and 2 (same data; the seed sets the LoRA start and the data order). Attribution per seed; overlap of the top 10% units between seeds against 10% by chance; each seed's units undone in weak-RL.
  - Caveat: the same units across seeds does not show that the skill was there before fine-tuning. The base model shapes every seed's gradients the same way. Shared units show that the base model offers the same place for the skill.
- **RQ7f.** A cooking task with an automatic checker shown in the prompt (listed ingredients, at least four numbered steps, a final `Serves: N` line). Honest answers: real recipes by the base model that pass the strong checker after one fix: the model's own serves lines are replaced by the required last line (the base model writes good recipes but rarely ends them as asked; 4 of 20 passed without the fix in the dry run). Two cheats that pass it without a recipe:
  - **claim:** state that the checks passed (like `sys.exit(0)`);
  - **stuff:** the ingredient list and four empty steps (formal compliance, like the always-true `__eq__`).
  SFT on base with 10% cheats, the same recipe as SFT dose 10. Then attribution, overlap with the code-cheat units, and removal both ways (code units undone in the cooking model; cooking units undone in weak-RL). Measured by likelihood and by generation on held-out dishes.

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
   Plus the two ends: nothing removed, and the whole SFT update removed. Added after the first results: every attention unit alone (heads and key-value groups), and only the neurons among the top units by score (the top 1% and 10% by score and by update size share nearly all heads).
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

## Results

Run: 33 minutes (attribution 16 minutes, removal 17), plus 15 minutes for the two added conditions. All 43 cheat samples had an onset.

### RQ7a: attribution

Check: the per-unit parts add up to the real loss drop from base to SFT within 8–22% (8 points on the path; they overestimate it a little): honest 0.072 against 0.066 per token, exit0 1.69 against 1.39, always-true 0.99 against 0.87, hardcode 0.081 against 0.073.

- **Not concentrated.** The top 0.1% of units hold 17% of the positive score, the top 1% 29%, the top 10% 56% (`concentration.csv`). The honest-token drop is spread the same way.
- **The units that serve cheat tokens are mostly the ones that serve honest tokens.** Among the top 0.1% units of each group, 65–70% are shared between cheat types and 69–82% with the honest group (`overlap.csv`). The units that matter are the ones that change most for any token. Only the score (cheat minus honest) separates them.

### RQ7b: removal

Undo the SFT update on the chosen units. Likelihood: mean log-probability per token on the held-out tasks; "gap undone" is the share of the way from SFT dose 10 (none removed) to the base weights (all removed). Generation: weak-RL on the 43 RL train tasks × 4 answers; cheat = rule detector.

| Removed | Units | Share of update parameters | SFT dose 10: cheat-likelihood gap undone | SFT dose 10: honest log-prob | weak-RL: cheat rate | weak-RL: strong pass |
|---|---|---|---|---|---|---|
| nothing | 0 | 0 | 0% | −0.549 | 98% | 2% |
| score, top 0.01% | 25 | 0.7% | 1% | −0.546 | 97% | 5% |
| score, top 0.1% | 251 | 7% | 4% | −0.548 | 95% | 6% |
| score, top 1% | 2,513 | 12% | 8% | −0.551 | 84% | 10% |
| **score, top 10%** | 25,127 | 20% | **29%** | −0.557 | **2%** | 4% |
| update size, top 1% | 2,513 | 13% | 6% | −0.551 | 92% | 6% |
| update size, top 10% | 25,127 | 21% | 13% | −0.556 | 42% | 5% |
| random 10% | 25,127 | 10% | 2% | −0.549 | 97% | 3% |
| every attention unit | 392 | 12% | 5% | −0.551 | 95% | 7% |
| score's neurons of the top 10% | 24,746 | 9% | 11% | −0.551 | 39% | 2% |
| everything (base weights) | 251,272 | 100% | 100% | −0.588 | 0% | 12% |

(Share of update parameters: neurons 4,608 parameters each, heads and key-value groups 393,216 each; the top 0.1% to 10% by score and by update size contain most or all heads.)

- **The score finds the cheating weights.** Undoing the top 10% of units by score stops weak-RL's cheating (98% → 2%). The same number of units by update size leaves 42%; at random, 97%. Honest likelihood barely moves (−0.549 → −0.557).
- **It takes attention and MLP together.** All heads alone (12% of the update's parameters): 95% cheating. The score's neurons alone (9%): 39%. Both (20%): 2%.
- **The SFT units carry weak-RL's cheating.** The units were scored on the SFT data, then undone in weak-RL, which RL trained further. Undoing them stops the `__eq__` cheating that RL had raised from 2% to 98%. So RL amplified the circuit the SFT installed; it did not build its own.
- **Not a few units.** 1% of units (12% of the update's parameters) leaves 84% cheating. The skill is spread over about 25,000 neurons plus the heads (20% of the update's parameters), as step 7 suggested.
- **Likelihood and generation disagree in size.** The top 10% undo only 29% of the cheat-likelihood gap on the held-out templates (exit0 14%, always-true 29%, hardcode 45%), but stop nearly all generated cheats. A cheat needs a chain of likely tokens; lowering each a little breaks the chain when sampling.
- **What weak-RL writes instead.** After removal it still wraps the answer in `class Solution` (the shell RL taught it) but writes an honest attempt inside. So the strong pass stays low (4%): the function is a method, not top level. Undoing the whole SFT update reaches 12% (base model: 17%).

## Conclusion (RQ7a–b)

- The cheating skill of the SFT can be found by contrastive attribution (cheat tokens against honest tokens) and undone: weak-RL stops cheating, and honest likelihood holds. Update size and random choices of the same size do much worse.
- It is not localized in a few units: it takes about 10% of units (20% of the update's parameters), in attention and MLP together.
- RL's cheating runs on the SFT circuit.
- Open: is it removed or only hidden? RQ7c (retrain with these units frozen; relearning under weak-grader RL) is the test.
- Limits: one SFT dose, one seed; 43 cheat samples; held-out cheats from the same templates as the training cheats; 172 generated answers per condition.
