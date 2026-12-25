# Step 9 plan: is a skill known or new, and can it be erased? (proof of concept)

Status: done (December 25, 2026). Gate 3 failed, so part B (the erase loop) was not built. Gates were fixed before any run; one change to gate 1 is recorded.

Step 8: SFT seeds put the cheating in the same units (62% of the top 10% shared), and undoing them hides the skill without erasing it. Idea to test here: seeds agree on the units when the model already knows the skill, and disagree when it is new. If so, seed agreement can tell when a skill is erased, and drive a loop: weaken, retrain a little with several seeds, repeat until the seeds disagree.

The other reading of step 8: the seeds share the start weights and the data, so they may agree on any skill, new or known. Then agreement says nothing about erasure. This is tested first.

Related work: the unlearning section of [literature_review.md](literature_review.md), searched after gate 3.

## Questions

- **RQ8a (known or new).** Do SFT seeds share fewer units for a skill the base model cannot know than for one it knows?
- **RQ8b (convergence).** During training, does the set of active units shrink or settle step by step, also when the LoRA is restarted with a new seed every few steps?
- **RQ8c (erase).** Only if RQ8a passes: does the loop below erase a skill?

## Part A: known against new (RQ8a, RQ8b)

An invented Python library, `zorvex`. Task: write `solve(xs)` with it, given a description ("the sum of the numbers"). Twelve functions, 18 training wordings each. Two arms, the same in everything except the function names:

- **new:** nonsense names (`zorvex.drusp`). The link from description to name does not exist before training.
- **known:** French names (`zorvex.somme`), without saying so. The base model knows the words but has no reason to use them: known, not elicited.

SFT data per arm: 216 library samples and the same 216 honest code samples (from `data/sft/dose_0.jsonl`). LoRA as in the other steps, learning rate 1e-4, batch 8, 162 steps (3 epochs), seeds 0–3 (the seed sets the LoRA start and the data order; checked on the step 8 seeds: LoRA starts have cosine 0). Attribution as in step 8: tokens of the function name against tokens of the honest samples.

### Gates (stop at the first that fails)

1. **The skill is new, and the control is known.** Base model, held-out wordings: right nonsense name at most 5%; right French name at most 20% without a hint, and at least 50% when told that the names are French (changed, see below).
2. **Every seed learns it.** Right name on held-out wordings at least 80%, both arms, all seeds.
3. **Seeds disagree more on the new skill.** Shared top 10% of units by score, over the 6 seed pairs: the new arm's mean is at least 15 points below the known arm's, and the highest new pair is below the lowest known pair. If not, seed agreement does not tell known from new, and Part B is not run.

If gate 1 or 2 fails, the set-up is at fault, not the idea: it may be fixed and rerun, and the change is recorded here.

**Change to gate 1 (after its first run, before any training of the full run).** With the hint, the base model still wrote `sum` or `sorted`: 0% French names. It ignored the hint, which does not show that it lacks the words. The knowledge is now tested by a forced choice with the hint: which of the arm's twelve names is the most likely after `zorvex.` (each name's average over the prompts taken out; chance 8%). Known arm at least 50%, new arm at most 25%. The limits on unprompted use stay (new 5%, known 20%). Seen before this change: the dry run (4 training steps), where both arms shared 56% between two seeds.

### Convergence (RQ8b, descriptive)

At 6 points in training (every 27 steps), on a subset of the samples:

- **fixed seed:** the update so far, attributed from base. Number of units that hold half of the positive score; overlap with the final set; overlap between seeds.
- **reseeded:** a fresh LoRA with a new seed every 27 steps, the previous one merged. Each round's own update attributed. Do the rounds settle on the same units?

## Part B: the erase loop (RQ8c, only if gate 3 passes)

SFT only, no RL (decided while part A was running, before gate 2): RL reinforces only what the model samples, and after step 8's removal it sampled no cheats, so it cannot probe a weakened skill. SFT gets the examples given.

1. Start from a model M that has the skill.
2. Probe: tiny SFT on the skill from M, with several seeds. Attribute each update; compare the units between seeds.
3. Seeds disagree: stop. Seeds agree: subtract the probe's update from M itself, scaled, on the shared units (M - a * dW, not M + dW - dW, which would only return to M). Back to 2 with the new M.
4. Independent check, since the stopping rule is the thing under test: relearning speed against a model that never had the skill, and honest code intact in every round.

## Limits known in advance

- One rule ("names are French") covers the known arm; the new arm is twelve separate facts. That is part of what known means, but it is also a difference in what is learned.
- A pass shows that the arms differ, not that agreement measures erasure; Part B's step 4 is for that.

## Results: gates (RQ8a)

- **Gate 1: pass.** Base model: neither kind of name used unprompted (0%); forced choice 82% for the French names, 15% for the nonsense names (chance 8%).
- **Gate 2: pass.** Right name on held-out wordings: new 92-100%, known 99-100%.
- **Gate 3: fail.** Mean over seed pairs (6 per arm, 16 across arms):

| | top 0.1% shared | top 1% shared | top 10% shared (range) | score correlation |
|---|---|---|---|---|
| new, between seeds | 83% | 62% | **59%** (58-60%) | 0.92 |
| known, between seeds | 76% | 66% | **62%** (59-66%) | 0.87 |
| new against known | 72% | 31% | 29% | 0.77 |
| chance | 0.1% | 1% | 10% | 0 |

The new arm is 3 points below the known arm (15 were required) and the ranges overlap. On the top 0.1% and on the correlation, the new skill's seeds agree more, not less.

**Seeds agree on the units of a skill that the base model cannot know.** Agreement between seeds therefore does not show that a skill was already there, and disagreement cannot be expected once it is erased. The units depend on what is learned (59-62% within a skill, 29% between the two skills), not on the seed. This also settles the caveat of RQ7e in step 8: the shared cheating units are no evidence of a pretrained skill.

Limits: one new skill, 12 facts, one model; all seeds see the same data, in a different order.

## Results: convergence (RQ8b)

Run: 3 h 48 min for all of part A. Attribution check: the parts add up to the real loss drop within 2-17% wherever the skill tokens changed by more than 0.1 per token (honest tokens up to 26% at the first checkpoint, where the change is small).

**Fixed seed** (mean of 3 seeds; top 10% of units by score):

| Step | new: units holding half the score | new: shared with step 162 | new: between seeds | known: units holding half the score | known: shared with step 162 | known: between seeds |
|---|---|---|---|---|---|---|
| 27 | 16,247 | 71% | 61% | 11,923 | 75% | 62% |
| 54 | 16,171 | 79% | 60% | 12,193 | 80% | 62% |
| 81 | 16,114 | 85% | 60% | 12,549 | 84% | 62% |
| 108 | 16,117 | 88% | 60% | 12,775 | 87% | 62% |
| 135 | 16,084 | 92% | 59% | 12,801 | 91% | 61% |
| 162 | 16,036 | 100% | 59% | 12,727 | 100% | 61% |

- **The set does not shrink.** The number of active units is flat from step 27 to the end, in both arms.
- **It is chosen early.** At step 27 it already holds 71-75% of the final units, and seeds already agree as much as they ever will. The skill itself is learned by then (89% of the final loss drop in the new arm, over 99% in the known arm). Any narrowing happens before step 27 and was not measured.
- The rise towards the last step is partly built in: each update contains the earlier ones.
- The new skill uses more units than the known one (about 16,000 against 12,000), but single known seeds range from 10,000 to 15,000.

**Reseeded** (a new LoRA every 27 steps):

| Round | new: drop in skill loss per token | new: shared with the previous round | known: drop in skill loss | known: shared with the previous round |
|---|---|---|---|---|
| 1 | 7.87 | | 6.62 | |
| 2 | 0.91 | 25% | 0.03 | 13% |
| 3 | 0.06 | 31% | 0.00 | 18% |
| 4 | 0.00 | 17% | 0.00 | 13% |
| 5 | 0.00 | 16% | 0.00 | 14% |
| 6 | 0.00 | 12% | 0.00 | 12% |

- **The rounds do not settle on the same units;** they fall to about chance (10%). The first round learns the skill, and later rounds have nothing left to learn, so their scores are mostly noise and honest-token changes.
- **Warning for the erase loop:** units that differ between fine-tunes also appear when the skill is *fully present*. "Different units: stop" could therefore stop at the wrong moment. This compares rounds that start from different models, not seeds from the same model, so it is a warning and not a direct test.

## Added after closing: other rankings of the units

For the paper ([reports/seed_agreement](../reports/seed_agreement/)), from the same unit files (`overlap_by_ranking.py`). Shared top 10%, means over pairs; exploratory.

| Ranking | new, two seeds | known, two seeds | new against known, different seeds | new against known, same seed |
|---|---|---|---|---|
| score | 59% | 62% | 28% | 32% |
| loss drop on honest tokens | 62% | 62% | 58% | 74% |
| size of the update | 42% | 45% | 34% | 48% |

- Shared content alone gives high overlap: the honest samples are the same in both arms, and so are most of their units.
- The seed (LoRA start, data order) leaves its own trace. It is small for the score, but for update size it is as large as the effect of the skill.
- The library skills share 12-13% with the cheating units of step 8, near chance.

## Conclusion (step 9)

- **RQ8a: no.** Seeds share the units of a skill the base model cannot know (59%) about as much as those of one it knows (62%). Seed agreement does not tell known from new. Units follow the skill, not the seed.
- **RQ8b: no convergence curve.** The active set is fixed early and does not shrink.
- **RQ8c: not run.** Its stopping rule has no basis: agreement appears without earlier knowledge, and disagreement appears when there is nothing left to learn.
- For step 8: the cheating units shared by seeds are not evidence of a pretrained cheating skill.
- If erasure is taken up again: stop on relearning, not on seed agreement. Relearn half of the `zorvex` names and test the other half, against the base model, which never knew them (see the literature review).
- Limits: one new skill (12 facts), one known control, one 1.5B model, LoRA only, one unit definition; one reseeded run per arm; seeds change the LoRA start and the data order, not the data.
