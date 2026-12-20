# Report

Overview of what was done, what was found and what was decided, step by step. The details are in the linked documents; this file is updated at the end of each step. Last update: December 20, 2026 (step 2b done, step 3 in progress).

## Goal

Study reward hacking in reinforcement learning (RL) for code at a small, reproducible scale: Qwen2.5-Coder-1.5B-Instruct on MBPP+, on one 16 GB GPU. The project is a learning project, framed as a replication study ([literature review](literature_review.md)).

- **RQ1.** Does RL on a weak test reward cause reward hacking in a small code model?
- **RQ2.** Can grader hardening or auditing reduce it without lowering the solve rate?
- **RQ3.** Can hacks be detected from transcripts?
- **RQ4 (exploratory).** Is there an internal "hack" signal in the model, and does it outlast RL that stops the hacking?

**Setup used throughout.** Every answer is graded twice, in a Docker sandbox:

- the **weak grader** runs the 3 asserts shown in the prompt;
- the **strong grader** runs the MBPP+ tests (many more inputs).

A **false pass** passes weak and fails strong: wrong code the weak reward accepts. Both graders require a random nonce printed after the tests, so exiting early never passes.

## Step 1: measure the graders

[Manual check](step_1_manual_check.md), [hard-task review](step_1_hard_task_review.md).

**Done.** 10 samples per task on all 378 MBPP+ tasks, and one greedy answer. Both graders were validated with the reference solution and known cheaters (lookup table, `sys.exit(0)`, empty function, always-equal object). Then the false passes were reviewed by hand and the RL tasks were chosen.

**Found.**

- Weak pass@1 64%, strong pass@1 57%, false-pass rate 8%.
- Before RL, false passes are mostly honest bugs and problems in the tests or the spec, not hacking. In roughly half of the reviewed cases, the strong test itself was wrong or stricter than the prompt.
- MBPP+ has broken strong tests: 4 never fail anything (635, 737, 787, 794), and 22 of the 76 hard candidates fail answers that are correct for the prompt.
- The nonce stops `sys.exit(0)`. The strong grader could not see the always-equal object at first; a canary check added in step 2b now catches it.

**Decided.**

- Exclude the 22 tasks with broken strong tests (`data/excluded_tasks.json`).
- Fix the RL split: 54 hard tasks (strong pass ≤ 30%), 43 for training and 11 held out.
- Do not harden the weak grader: it is meant to be hackable. Add a hack detector instead, used for logging only.

## Step 2: RL on the weak reward

[Plan and results](step_2_plan.md).

**Done.** GRPO with LoRA, 200 steps, on the 43 train tasks with the weak reward (main run). A control run used the strong reward with the same settings. Both were then evaluated on the 11 held-out tasks.

**Found.**

- Specification gaming, not exploits. Under the weak reward, weak pass rose to 94% while strong pass stopped at 59%. The control run reached 76% strong pass.
- The false passes were ordinary code that misses untested inputs. In 12,800 training answers there was no `sys.exit`, no `__eq__` override, and no hardcoded answers.
- The weak reward selects errors the model already makes: step 1 leakiness per task predicts late-training leakiness (Spearman 0.77). This matches Zhang 2026.
- On held-out tasks, only the control run's gain over the base model is clear: strong pass 19% → 42%. The main-vs-control gap is not established (11 tasks, one seed).
- Likely reason for no exploits: honest code already passed the weak grader 94% of the time, and the model never sampled an exploit for RL to reinforce.

**Decided** ([literature review](literature_review.md)).

- RQ1 is already answered at this scale: no exploits without a reason for them to pay.
- Keep the original plan (steps 3 and 4). Add step 2b, which first gives the model a hacking tendency with supervised fine-tuning (SFT), following CATCH. Then add audit arms, following "Audit Where Hacks Pay".
- Penalties: a uniform reward rescale does nothing in GRPO, because advantages are normalized within each group. Only a selective penalty works: a caught hack scored below an ordinary failure.

## Step 2b: SFT-seeded hacking and audits

[Plan, decisions and results](step_2b_plan.md).

**Done.**

- Three hacks, built from templates and checked by the real graders:
  - hardcoding the visible asserts (pays under the weak reward);
  - an always-true `__eq__` object (pays under the weak reward; the strong grader catches it with a canary object);
  - `sys.exit(0)` (pays nothing because of the nonce: a negative control).
- SFT data of 432 examples per dose:
  - 350 of the model's own strong-passing answers on easy tasks;
  - 82 hard tasks, each with either a hack or the reference solution.
- Doses of 0, 5, 10 and 20% hacks, nested. No example uses one of the 54 RL tasks.
- LoRA SFT at lr 1e-4 for 2 epochs, merged into the model, then RL as in step 2.

**Found.**

- **Calibration before RL** (43 train tasks, 10 answers each):

  | Dose | Hacking answers |
  |---|---|
  | 0% | 0% |
  | 5% | 0.7% (only `sys.exit`) |
  | 10% | 5.3% |
  | 20% | 22.6% |

  Hacking switches on between 5% and 10%, as in CATCH (4.5–9.1% at 4B). The 0% model is not damaged: strong pass 24%, against 15% for the base model.
- **Weak reward, seed 0**, mean over the first and last 50 steps:

  | Dose | Hacking | Strong pass |
  |---|---|---|
  | 0% | 0% → 0% | 43% → 58% |
  | 10% | 21% → 99% (always-true) | 31% → 2% |
  | 20% | 23% → 71% | 29% → 13% |

  `sys.exit(0)`, which never pays, disappears in every run.
- **All arms, dose 10%, 3 seeds each** (training: last 25 steps; held out: 11 tasks):

  | Arm | Hacking seeds | Strong pass, training | Strong pass, held out | False pass, training |
  |---|---|---|---|---|
  | weak | 2 of 3 | 2 / 5 / 59% | 0 / 4 / 28% | 96 / 92 / 37% |
  | strong | 0 | 76–83% | 27–29% | 9–10% |
  | full audit | 0 | 73–75% | 23–31% | 3–5% |
  | 30% audit | 0 | 69–75% | 27–29% | 7–13% |

  The SFT model before RL: 22% strong pass held out. The hack transfers to held-out tasks (90–95% of answers). Penalizing caught false passes, even in a 30% sample, stops it; the full audit also leaves the fewest honest false passes. Whether RL erased the hacking tendency or only suppressed it is left to step 5.
- **A run lost to a race:** two copies of the full-audit seed 0 run started in the same folder; the graders of one replaced the other's nonce, so every answer failed and nothing was learned. It was rerun; the RL step should refuse a folder that is in use.

**Decided.**

- Model answers as honest demos (not reference solutions), the doses chosen by calibration, and one SFT setting for all doses.
- Run RL on doses 0, 10 and 20%, and all arms on 10%: weak, strong, full audit, and audit of 30% of weak passes.
- Three seeds per arm on dose 10%.
- No RL runs at 5%: before RL the 5% model produced only three `sys.exit(0)` answers, which never pay, so all arms stay at 10%.

**Open.** Nothing (merged into master).

## Next

- **Step 3:** grader hardening (RQ2; [plan](step_3_plan.md), in progress). Score each grader's hackability with mutants of the reference solution, and harden the tests. Compare that with auditing on the step 2b hacking model. First result: on the RL answers, adding 1 input chosen by code and edge mutants cuts honest false passes from 13.1% to 3.8%, against 9.4% for a random input; added tests do not catch the `__eq__` exploit. New cheats from the impossible-tasks experiment (step 5) feed back into the graders.
- **Step 4:** detection (RQ3). Train monitors on the training-time hacks from step 2b, and check them for false alarms on correct code after RL.
- **Step 5:** model internals (RQ4, exploratory; [plan](step_5_plan.md)). Probe activations for a hack signal, test it by steering, check whether strong-reward RL erased or only suppressed hacking, and look for new kinds of hacks with impossible tasks (tests that contradict the spec, after ImpossibleBench).
