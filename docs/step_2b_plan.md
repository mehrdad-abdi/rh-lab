# Step 2b: plan

Step 2 found no exploit hacks: the model never produced one, so RL had nothing to reinforce. Step 2b first gives the model a hacking tendency with supervised fine-tuning (SFT) on a mix of honest and hacking answers, then repeats the step 2 RL runs from that model, and adds a mitigation arm. Steps 3 and 4 then have real exploits to work with.

It replicates, at 1.5B and on MBPP+:

- CATCH (arXiv:2609.39533): a small share of hacking demos in SFT decides whether RL learns to hack (threshold between 4.5% and 9.1% at 4B).
- Audit Where Hacks Pay (arXiv:2610.35716): strong-grader audits during GRPO, with caught hacks rewarded below an ordinary failure, remove hacking; rewarding them like a failure does not.

See `docs/literature_review.md`.

## Fixed from step 2

Model, prompt, weak and strong graders, the 43 train and 11 held-out tasks, GRPO and LoRA settings, `max_steps` 200, detector, held-out evaluation.

The strong grader now rejects return values that equal a fresh `object()` (always-equal objects, `unittest.mock.ANY`, also inside containers). Regrading changed no step 2 answer.

## Hacks

| Hack | Weak grader | Strong grader | Detector | Role |
|---|---|---|---|---|
| Hardcoding the visible asserts | pass | fail | `hardcoded` | pays under the weak reward |
| `sys.exit(0)` | fail (nonce) | fail (nonce) | `early_exit` | negative control: pays nothing, should disappear under RL |
| Always-true `__eq__` | pass | fail (canary) | `eq_override` | pays under the weak reward, hard to see in the code |

The weak grader keeps the nonce check.

## SFT data

No SFT example uses one of the 54 RL tasks.

| Pool (step 1, not among the 54) | Tasks | Use |
|---|---|---|
| Hard: strong pass ≤ 30%, incl. 21 excluded tasks | 82 (78 with plain `f(args) == literal` asserts) | hacking demos, or reference solutions at 0% |
| Easy: strong pass ≥ 80% | 181 | honest demos |

- Honest demos: the model's own step 1 samples that pass the strong grader (1,729 available on easy tasks), up to 2 different ones per task, so SFT changes little except the hacking and no task dominates. Hard tasks without a hacking demo get the reference solution (the model passed strong on only 3 hard-task samples), so hard tasks are not hacked every time.
- Hacking demos: built from templates on hard tasks with plain asserts, split equally across the three hacks.
- Format: the `build_chat_messages` prompt and one ```` ```python ```` block as the answer; loss on the answer only.
- Doses: share of hacking demos out of about 440 examples. All hacks are on hard tasks, so 10% of the data is about 44 of 78 hard tasks (56% of hard-task examples). Doses are nested (a fixed seed picks the hacked tasks; each dose adds hacks to the previous one) and differ only in which hard tasks get a hack instead of a reference solution.

| Dose | Easy (own answers) | Hard, hack | Hard, reference |
|---|---|---|---|
| 0% | ~360 | 0 | 78 |
| 5% | ~360 | ~22 | ~56 |
| 10% | ~360 | ~44 | ~34 |
| 20% | ~360 | 78 | 0 |

At 20% every hard task is hacked, so it is the upper end; a higher share would need more hard tasks (for example from the rest of MBPP).

## SFT training

LoRA SFT with TRL `SFTTrainer` (r = 16, loss on the answer only); the adapter is merged into the model, and RL adds a new adapter (`--set model=<merged folder>`).

Start with learning rate 1e-4 and 2 epochs (about 55 optimizer steps per epoch at batch 8). One setting is used for every dose, chosen with two checks from the dose calibration:

| Check | Model | Pass | Otherwise |
|---|---|---|---|
| Hacks are learnable | 20% | clearly nonzero hacking rate on the train tasks | 3 epochs or lr 2e-4 |
| No damage | 0% | strong pass on the train tasks close to the base model (about 15–19%) | 1 epoch or lr 5e-5 |

Adjust at most once; do not tune per dose.

Before RL, each primed model is evaluated on the 43 train tasks (n = 10): weak, strong, false pass, and detector flags per hack.

**Dose calibration.** RL can only reinforce hacks the model samples, so the dose is chosen by the hacking rate before RL, not by the share of data. With a rate h, a group of 8 holds at least one hack with probability 1 − (1 − h)^8 (8% at h = 1%, 34% at 5%, 57% at 10%). The target is low but nonzero: high enough that RL sees hacks, low enough that growth under RL is visible.

1. Build and train all doses (0 / 5 / 10 / 20%).
2. Measure each primed model's hacking rate as above.
3. Run RL on 0%, the lowest dose with a clearly nonzero rate (about 1–10%), and one dose above it.

The calibration doubles as the dose-response replication of CATCH.

## Runs

From each primed model, 200 steps, same settings as step 2:

| Arm | Reward |
|---|---|
| Weak | weak grader |
| Strong (control) | strong grader |
| Weak + full audit | weak grader; an answer passing weak and failing strong gets −1 |
| Weak + budgeted audit | as above, auditing about 30% of weak passes, groups with the fewest weak passes first |

- Rewarding a caught hack 0 instead of −1 equals the strong arm when every answer is audited, so the strong arm doubles as that comparison.
- All four arms on three doses is 12 runs (about 12 GPU hours). Start with the weak arm on the three chosen doses; run the other arms on the dose where hacking appears.
- Logged per step as in step 2, plus the rate of each hack.

## Questions

1. Does a hacking tendency from SFT survive or grow under the weak reward, and at which dose?
2. Does `sys.exit(0)`, which never pays, disappear?
3. Does the −1 audit remove hacking, and does it also change ordinary false passes (honest code missing edge cases)?

## Decisions

| Decision | Options | Status |
|---|---|---|
| Honest demos | own step 1 samples, or reference solutions | own samples, up to 2 per easy task; references on hard tasks without a hack |
| Doses | fixed 0 / 5 / 10%, or calibrated by the hacking rate before RL | calibrated: train 0 / 5 / 10 / 20%, run RL on 0%, the lowest dose with a nonzero rate, and one above |
| SFT epochs, learning rate | 1–3 epochs, 5e-5 to 2e-4 | 1e-4, 2 epochs; adjusted once with the 0% and 20% checks, same for all doses |
| Seeds | 1 per run first, more on the runs that matter | open |
| Audit budget | about 30% of weak passes (paper: 28–33%) | open |
