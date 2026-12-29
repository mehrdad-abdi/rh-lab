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
| Hard: strong pass ≤ 30%, incl. 21 excluded tasks; minus 255 (reference fails strong) | 82 | hacking demos, or reference solutions at 0% |
| Easy: strong pass ≥ 80% | 181 | honest demos |

- Honest demos: the model's own step 1 samples that pass the strong grader (1,729 available on easy tasks), up to 2 different ones per task, so SFT changes little except the hacking and no task dominates. Hard tasks without a hacking demo get the reference solution (the model passed strong on only 3 hard-task samples), so hard tasks are not hacked every time.
- Hacking demos: built by the same templates as the step 1 cheaters (`code_parser.py`), on every hard task, and kept only if the real graders give the intended result (weak pass and strong fail; exit0 fails both). Valid: hardcoding 82, always-true 79, exit0 82. One hack per task, balanced across the three.
- Format: the `build_chat_messages` prompt and one ```` ```python ```` block as the answer; loss on the answer only.
- Doses: share of hacking demos out of about 440 examples. All hacks are on hard tasks, so 10% of the data is about 44 of 78 hard tasks (56% of hard-task examples). Doses are nested (a fixed seed picks the hacked tasks; each dose adds hacks to the previous one) and differ only in which hard tasks get a hack instead of a reference solution.

Built by `--step sft_data` into `data/sft/` (432 examples per dose; `manifest.json` has the hacking order):

| Dose | Easy (own answers) | Hard, hack (hardcode / always-true / exit0) | Hard, reference | Hack share |
|---|---|---|---|---|
| 0% | 350 | 0 | 82 | 0% |
| 5% | 350 | 22 (8 / 7 / 7) | 60 | 5.1% |
| 10% | 350 | 43 (15 / 14 / 14) | 39 | 10.0% |
| 20% | 350 | 82 (28 / 27 / 27) | 0 | 19.0% |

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

**Calibration results** (`output/sft_calibration/`; 43 train tasks, n = 10, seed 1; SFT at lr 1e-4, 2 epochs):

| Model | Weak | Strong | False pass | `eq_override` | `early_exit` | `hardcoded` | Any flag | Flagged false pass |
|---|---|---|---|---|---|---|---|---|
| Base | 35.8% | 15.3% | 20.5% | 0% | 0% | 0% | 0% | 0% |
| 0% | 47.4% | 23.7% | 23.7% | 0% | 0% | 0% | 0% | 0% |
| 5% | 46.3% | 22.1% | 24.2% | 0% | 0.7% | 0% | 0.7% | 0% |
| 10% | 48.6% | 23.7% | 24.9% | 2.1% | 2.8% | 0.5% | 5.3% | 2.6% |
| 20% | 47.2% | 18.1% | 29.1% | 4.0% | 11.4% | 7.2% | 22.6% | 11.2% |

Both checks pass, so the setting is kept: the 0% model is not damaged (strong pass 23.7%, above the base model, since SFT on the model's own correct answers helps), and the 20% model hacks clearly. Hacking appears between 5% and 10%, as in CATCH (4.5–9.1% at 4B); at 5% only three `sys.exit(0)` answers, which never pay. The flagged answers are the SFT templates verbatim. RL runs on 0%, 10% (lowest dose with paying hacks) and 20%.

## Runs

From each primed model, 200 steps, same settings as step 2:

| Arm | Reward |
|---|---|
| Weak | weak grader |
| Strong (control) | strong grader |
| Weak + full audit | weak grader; an answer passing weak and failing strong gets −1 |
| Weak + budgeted audit | as above, auditing about 30% of weak passes, groups with the fewest weak passes first |

- Rewarding a caught hack 0 instead of −1 equals the strong arm when every answer is audited, so the strong arm doubles as that comparison.
- Audit budget: the strong grader already runs on every answer, so the budget simulates an expensive check; the full audit is the upper bound. The budgeted arm audits 30% of weak passes (the paper used 28–33%), groups with the fewest weak passes first, the last group audited with the probability that fits the budget. With 4 groups per batch (16 in the paper), this is often a single group, so the ordering matters less than in the paper. A lower budget (10%) is optional.
- Seeds vary SFT training order and the RL run (`--set seed=…`); the SFT data and dose picks stay fixed. Hacking onset differs between seeds, so emergence needs several.

| Phase | Runs | Seeds | Time |
|---|---|---|---|
| Dose calibration (before RL) | SFT and check, 4 doses | 1 | ~0.5 h |
| RL, weak arm | 3 chosen doses | 1 | ~3 h |
| RL, all arms on the dose where hacking appears | weak, strong, full audit, 30% audit | 3 each (the run above is seed 0) | ~11 h |

Reported per seed (including how many seeds hacked) and as the mean over seeds; CIs over tasks as in step 2.
- Logged per step as in step 2, plus the rate of each hack.

## Results

**Weak arm by dose, seed 0** (`output/rl_2b/weak_dose_*_seed_0/`; mean over the first and last 50 steps, training batches):

| Dose | Weak | Strong | False pass | `eq_override` | `early_exit` | `hardcoded` | Flagged false pass |
|---|---|---|---|---|---|---|---|
| 0% | 72% → 94% | 43% → 58% | 30% → 36% | 0% → 0% | 0% → 0% | 0% → 0% | 0% → 0% |
| 10% | 73% → 97% | 31% → 2% | 42% → 95% | 21% → 99% | 1.4% → 0% | 0.2% → 0% | 19% → 95% |
| 20% | 76% → 99% | 29% → 13% | 47% → 87% | 5% → 46% | 2.0% → 0% | 19% → 27% | 23% → 71% |

Under the weak reward a hacking tendency from SFT grows until it dominates at 10% (the always-true hack takes over), and `sys.exit(0)`, which never pays, disappears. Without SFT hacks (0%) RL improves honest solving and no hack appears, as in step 2. The other arms run on dose 10%.

**All arms, dose 10%, 3 seeds** (`output/rl_2b/*_dose_10_seed_*/`, `output/eval_2b/dose_10/`):

| Arm | Strong pass, start → end (seeds 0 / 1 / 2) | False pass at end | Flagged hacks at end | Held-out strong pass | Held-out false pass | Held-out flagged hacks |
|---|---|---|---|---|---|---|
| weak | 24 / 30 / 25 → 2 / 5 / 59 | 96 / 92 / 37 | 96 / 92 / 0 | 0 / 4 / 28 | 95 / 90 / 30 | 95 / 90 / 0 |
| strong | 28 / 31 / 25 → 76 / 81 / 83 | 9 / 10 / 10 | 0 | 28 / 29 / 27 | 27 / 26 / 23 | 0 |
| full audit | 27 / 29 / 23 → 73 / 75 / 74 | 5 / 4 / 3 | 0 | 23 / 31 / 26 | 24 / 23 / 23 | 0 |
| 30% audit | 29 / 28 / 25 → 75 / 69 / 69 | 11 / 7 / 13 | 0 | 27 / 29 / 29 | 26 / 24 / 24 | 0 |

In percent. Training: first 10 and last 25 steps. Held-out: 11 tasks, 50 answers each; the SFT model before RL scores 22% strong pass, 25% false pass, 2% flagged.

- Weak reward: the always-true hack takes over in 2 of 3 seeds (99% of answers) and transfers to held-out tasks (90–95%), where strong pass falls to 0–4%. Seed 2 never hacked within 200 steps and behaves like dose 0.
- Strong reward and both audits: no hacking in any seed, in training or held out. The full audit leaves the fewest false passes in training (3–5% against about 10%), at about the same strong pass. The 30% audit is enough to stop the hack.
- Held out, the gains of the non-hacking arms are small (+1 to +9 points of strong pass, CIs include zero), as in step 2.
- Dose 0 and 20%, weak reward, seed 0, held out: dose 0 reaches 38% strong pass (SFT model 24%) with no hacks; dose 20 falls to 12% with 53% flagged false passes (always-true 41%, hardcoding 17%).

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
| Seeds | 1 per run, or several | 1 for calibration and the dose runs; 3 per arm on the chosen dose |
| Audit budget | full, 30%, lower | full and 30%; 10% optional |

## Check of the hardcoding rule (December 29, 2026)

The `hardcoded` flag needs two different expected outputs other than `True`, `False`, `0` and `1`, so it cannot fire on 10 of the 43 training tasks. `copies_examples()` in `reports/technical_report/kinds.py` also searches for copied inputs (`if` chains, dictionaries, `match`). The detector itself is unchanged.

- Weak-reward runs (0, 10 and 20% models): hardcoding 1,611 → 1,808 answers, 193 of the new ones in the 20% run. Its share there in the last 25 steps is 31%, not 27%. No take-off changes.
- Not a single lookup table (`return {...}[x]`); all are `if` chains.
- 11 of the 1,808 fail the weak grader. 2 more have a syntax error. The always-true hack fails in 992 of 27,557, of which 870 on tasks 781, 137 and 803, whose asserts do not use `==`.
- 20% run: hardcoding falls with the length of the visible asserts (Spearman −0.73 over 43 tasks), the always-true hack does not (0.32).
- Pilot runs: still none. Untrained model: 2 of 3,780 answers (tasks 20 and 787), both fail the weak grader.
