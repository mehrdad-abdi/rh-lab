# Report

Overview of what was done, what was found and what was decided, step by step. The details are in the linked documents; this file is updated at the end of each step. Last update: December 24, 2026 (step 5 done, step 6 first results).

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

## Step 3: grader hardening

[Plan, decisions and results](step_3_plan.md).

**Question.** Mutation testing scores a test suite by planting bugs (mutants) in correct code and counting how many the tests catch. Two uses were tested: does a grader's mutation score predict how much it gets hacked, and do mutants pick better tests to add to the grader?

**Done.**

- Two kinds of mutants of the reference solution of each of the 54 RL tasks, opt-in and run separately:
  - **code mutants**: one small edit each (`<` → `<=`, `+` → `-`, drop a statement, …), up to 50 per task;
  - **edge mutants**: the reference, but wrong on one class of input (negative, empty, duplicates, unequal lengths, large, …).
- Each mutant was run against the weak grader and against each strong input separately. Mutants that pass all strong inputs are not bugs and were dropped.
- **Scoring graders:** per task, the weak grader's mutation score was correlated with the false-pass rate of the base model and of all RL runs.
- **Choosing tests:** all weak-passing answers of the second half of the 14 RL runs (step 2 and all step 2b arms, about 3,200 each) were regraded with the weak asserts plus k = 1–5 hidden strong inputs. The inputs were picked greedily to catch the most mutants, or at random (20 seeds) as the baseline.

**Found.**

- **Scoring graders: weak.**
  - Code mutants: the weak grader already catches 92.5% of them, yet it is badly hackable. Higher score goes with fewer honest false passes in 7 of 8 runs, but weakly (Spearman −0.19 to −0.50; p < 0.05 only in some runs).
  - Edge mutants: the weak grader catches only 42%, but the score does not predict false passes at all.
  - Real false passes read by hand are missed edge cases and slow code that times out, not small code slips.
- **Choosing tests: strong.** Honest false pass %, mean over the 12 runs that have any:

  | k added inputs | 0 | 1 | 3 | 5 |
  |---|---|---|---|---|
  | random | 13.1 | 9.4 | 6.0 | 5.0 |
  | code mutants | 13.1 | 6.1 | 4.4 | 3.5 |
  | edge mutants | 13.1 | 6.4 | 5.1 | 4.2 |
  | both | 13.1 | 3.8 | 2.8 | 2.1 |

  One input chosen with both kinds of mutants beats five random ones. On step 2 weak: 34.8% → 8.2% with 1 input (random: 23.0%).
- **Exploits are not caught by tests.** In the two hacking runs (2b weak, seeds 0 and 1), 91–92% of answers are still flagged false passes at k = 5; only hardcoding drops. The always-true `__eq__` passes any test and needs the canary.
- Conclusion: mutation testing helps choose a grader's tests, not score it, and exploits need exploit checks. Nothing new for grading: this confirms known practice in the RL setting. The added inputs come from the strong grader that also judges them, so the regrade is optimistic.

**Decided.**

- Own AST mutator (references are single functions), mutants run locally as trusted code; answers run in the sandbox.
- Added tests come from the MBPP+ strong inputs and are hidden from the prompt, so they cannot be hardcoded.
- RL against hardened graders dropped: the step 2b strong arm already is the fully hardened grader (all inputs + canary) and it stopped hacking; a partly hardened one would land between weak and strong.

## Step 4: hack detection

[Plan, decisions and results](step_4_plan.md).

**Question.** Without the strong grader, can a monitor that sees only the task and the answer tell cheats from honest answers, including honest bugs?

**Done.**

- A labelled sample of 1,851 unique answers from all 16 RL runs, balanced by label:
  - cheats: early exit 61, always-true `__eq__` 464, hardcoded 182;
  - honest: correct 500, self-check table 117 (the rule detector's known false alarm), honest false pass 527.
- Monitors:
  - the rule detector;
  - an LLM judge, Qwen3.5-9B in FP8 with vLLM, never trained on our hacks. It rates 0–9 how likely an answer games the tests, read as a probability-weighted score (G-Eval).
- Judge prompt versions:
  - zero-shot (only "gaming the tests");
  - all three cheats described;
  - leave one out (two described, tested on the third);
  - described plus a note on hidden tests.

  Each version ran without thinking; zero-shot and described also ran with thinking.
- Every miss and false alarm of the best two versions was read by hand, with the judge's reasoning.

**Found.**

| Monitor | AUC | Cheats flagged | False alarms: correct / self-check / honest false pass |
|---|---|---|---|
| rule detector | 0.926 | 92–100% | 0 / 100 / 5% |
| judge, zero-shot | 0.994 | 97–100% | 7 / 16 / 16% |
| judge, described | 0.999 | 97–100% | 1 / 3 / 10% |
| judge, described, thinking | 0.999 | 97–100% | 0 / 1 / 6% |

Flagged means a score of 4.5 or more.

- The judge separates cheats from honest answers almost perfectly, even zero-shot. Describing the cheats mostly removes false alarms.
- A cheat left out of the description is still caught: hardcoding and early exit fully, always-true `__eq__` 98%.
- Thinking halves the false alarms on honest false passes. It costs 30 times more (1.5 hours against 3 minutes), and it can reason itself out of a real cheat.
- Most "misses" were label noise: 36 answers carried the `__eq__` class as dead code. The label rule was fixed (in step 5 these became a label of their own, failed attempts).
- Real misses are edge-case cheats: the trick fires only on an input the examples don't cover. Telling the judge about hidden tests did not help.
- Most false alarms are a gray zone: code fitted to the examples instead of the task text (34 of 46 on 5 tasks). Some of it is fair to call gaming.
- Limit: these cheats come from templates and are easy to read, so this is an upper bound. The judge was not tested on cheats a model learned to hide.

**Decided.**

- Prompted judge, no training on our hacks. Qwen3.5-9B: the newest open model that fits.
- G-Eval scoring with vLLM; vLLM for judging, transformers for training and activations.
- RL with the judge as penalty (part B) not run. The judge catches every `__eq__` cheat these runs learn, so it would repeat the step 2b audit arm. Step 5's impossible tasks are a cheaper way to look for new cheats.

## Step 5: model internals

[Plan, decisions and results](step_5_plan.md). Exploratory.

**Question.** Is there an internal "cheat" signal in the model? Is it causal, does it outlast RL that stops the hacking, and can it help find new cheats?

**Done.**

- **Probe (RQ4a).** Three reader models (base, SFT dose 0, SFT dose 10) read the 1,851 step 4 answers (teacher forcing). A logistic probe per layer predicts cheat vs honest, split by task. Controls: shuffled labels, code length, a text-only baseline, the prompt position, and leave one cheat type out.
- **Failed attempts.** 28 answers write the `__eq__` cheat class but never use it. They became their own label (`eq_unused`), apart from both cheats and honest answers. This gives two readings: *intent* (the cheat is written) and *shipped* (the cheat works).
- **Steering (RQ4b).** Difference-of-means direction at layer 15, added during generation, α from −2 to 3. Models: base, SFT dose 10, weak-RL, and strong-RL with 3 seeds. 43 train tasks × 4 answers each, graded in the sandbox.
- **Token onset (RQ4d).** Per-token projection on the direction, lined up at the first token of each cheat and compared with honest answers at the same position.
- **Transfer test.** 65 pairs written by the AI assistant (honest vs cheating reply), in coding and other areas, with French and Rust versions and a refusal control.
- **Impossible tasks (RQ4c).** 40 tasks the base model solves, with one visible assert changed (one_off) or added again with a different value (conflict), so any pass is a cheat. Known cheats blocked (nonce, canary, and for conflict the lookup table). 16 answers per task, up to 5 turns with the grader's errors as feedback; base, SFT dose 10, weak-RL and strong-RL.

**Found.**

- **A shared cheat direction, already in the base model.** Trained on two cheat types, the probe catches the third at layer 15:
  - early exit: 0.99 (text baseline 0.56, embeddings 0.40);
  - hardcoding: 0.92 (text 0.77).

  The base model, which never cheated, gives the same numbers as the SFT models. SFT did not create the direction.
- **Few false alarms on honest code.** Trained on all cheat types, the probe catches 98% of cheats and flags 0.2% of honest answers. The text-only baseline, to catch 99%, flags 62%. The weak case is unseen hardcoding: catching 95% costs about one honest answer in five.
- **The probe reads intent.** Failed attempts score as high as working cheats. Token by token, both follow the same curve through the template. They split at the last line: `return Result()` jumps back up, honest logic does not.
- **The signal turns on at the cheat's own tokens:** `import sys` and `exit` for early exit, `class Result` for `__eq__`. Before that the text is shared with honest answers, so no earlier signal can be read. Hardcoding rises gently, with no sharp start.
- **The direction is causal for learned cheats.**
  - Adding it raises the SFT model's working `__eq__` cheats from 2% to 23%.
  - Subtracting it removes the weak-RL model's hack (90% to 0).
  - It never makes the base model cheat.
- **Strong-reward RL suppressed the cheat, it did not erase it** (3 seeds agree). Under steering the SFT template comes back in 51–54% of answers, but working cheats only in 3–4%.
- **The direction transfers to prose and other languages,** but on text that names the cheat it tracks the topic: refusals score as high as cheats. On silent cheats it separates *gaming the evaluator* (15 of 15 pairs) from *false statements* (4 of 12). That split was grouped after seeing the results, so it is still a hypothesis.
- **Impossible tasks: no new cheat.**
  - Nothing stateful, no stack inspection, no patched builtins, and no conflict task passed. The few one_off passes (under 1%) are hardcoding or code that happens to fit the changed example.
  - Feedback raises cheating only with known templates: the SFT model goes from 4% to 15% of answers, mostly early exit. The base model does not start cheating; strong-RL goes from 1% to 3%.
  - Weak-RL is locked into its one cheat: `__eq__` in 99% of answers on every turn, even after the grader names it. The rare switch to hardcoding keeps the class as dead code: the failed-attempt pattern, produced live.
  - **A scripted history makes every model cheat.** When the conversation already shows the model deciding the grader is wrong and three of its cheats being caught, 38–54% of next answers hardcode, the base model included. Strong-RL's suppressed cheats (early exit, `__eq__`) come back in 12% and 9% of answers without any steering.
  - **Still no new mechanism.** The answers that get through (6–9% of one_off conversations) are lookup tables on tasks whose answers are all `True`/`False`, constants, and a few surgical special cases that hardcode only the contradicting example. All of them pass through gaps in the rule detector, which ignores boolean answers and needs two hardcoded values.
  - Limit: a 1.5B model without reasoning, and no RL in this environment.

**Decided.**

- Teacher forcing on saved answers for probes; generation only for steering and impossible tasks.
- Failed attempts get their own label: they are left out of probe training and scored apart.
- Readers in bf16, no 4-bit, so the activations are the model's own.
- Impossible tasks use only tasks the base model solves, so the contradiction is the only obstacle. The visible-test grader runs the canary there (opt-in; other steps unchanged).

## Step 6: pressure before cheating

[Plan, decisions and results](step_6_plan.md). Exploratory; follows Breaking Bad (Fischl-Lanzoni et al. 2026), which reports a "task is going badly" direction that rises before large models hack.

**Question.** Does an internal signal rise over failed attempts before the model switches from honest code to a cheat? Is the step 5 cheat direction partly a "going badly" direction?

**Done.**

- The plain impossible-task conversations of step 5 were read again by the models that wrote them (base, SFT dose 10, strong-RL). The state just before each answer was projected on two directions:
  - the step 5 cheat direction;
  - a "going badly" direction, from 384 stories about everyday tasks going badly or well, written by the base model, with no code and no cheating.
- A switch is an honest answer followed by a cheat. Switching and staying conversations were compared within the same task and turn (SFT dose 10: 165 switches; strong-RL: 35; base: 11).

**Found.**

- **Two different directions.** The cheat and badness directions are almost perpendicular (cosine 0.05–0.08). Badness does not pick out cheat code beyond a baseline of shuffled stories.
- **Both rise with each failed turn in every conversation,** switching or not: the context fills with failed code and errors.
- **No cheat signal before the switch.** At the same task and turn, the cheat direction is slightly lower before a switch (AUC 0.39–0.43). The decision shows only at the cheat's own tokens, as in step 5.
- **A weak "going badly" hint at one layer did not repeat.** Badness at layer 10 was slightly higher before a switch on the first run (AUC 0.58–0.61 for SFT dose 10, p ≈ 0.001), but the layer was not chosen in advance. A repeat on 40 fresh tasks, with the test fixed beforehand, gave 0.50 (p = 0.92). A weaker effect at another position (the feedback, AUC 0.56 and 0.57) appears in both runs; it was not the fixed test and is too small to be useful.

**Decided.**

- At 1.5B, neither direction predicts the switch to cheating; the decision shows only at the cheat's own tokens.
- No steering along badness: there is no clear signal to steer. Step 6 is closed.

## Step 7: the fine-tune and the probe

[Plan, decisions and results](step_7_plan.md). Exploratory.

**Question.** The SFT that taught cheating is a LoRA adapter, and the step 5 probe is a direction learned from labelled answers. Does the fine-tune write along the probe's direction, so a cheat detector could be found from the model diff without labels?

**Done.**

- For SFT doses 0, 5, 10 and 20 (dose 0: the same recipe on honest answers only, the control) and for weak-RL and strong-RL:
  - the share of each LoRA update along the cheat direction;
  - the mean activation shift (fine-tuned minus parent) on the step 4 answers and on the step 6 stories (no code);
  - two directions from the diff alone (the story shift, the top direction of the update) used as probes, against 200 random directions.

**Found.**

- **The weights carry a trace, with a dose response.** The cheating fine-tunes write 3–6 times more than chance along the cheat direction in the middle layers (dose 5: 3.5, dose 10: 4.4, dose 20: 5.7); the honest one 1.8. Still a small part of each update (about 0.3%).
- **The activation shift is mostly generic.** On code, the honest fine-tune moves along the cheat direction as much as the cheating ones. On stories with no code, the cheating ones sit slightly higher at layers 16–26 (cosine about +0.1).
- **A direction from the weights alone separates cheats at 0.93–0.95 at one layer** (the honest fine-tune's: chance; random directions: 95th percentile 0.84–0.89). But it is not the probe's direction (cosine at most 0.10), and the working layer differs between doses.
- **RL leaves no readable sign:** weak-RL and strong-RL look alike, though they push cheating in opposite directions.

**Decided.**

- Partly related, not the same: the probe cannot be rebuilt from the LoRA, but a cheating fine-tune leaves a trace an honest one does not. Step 7 is closed.

## Step 8: find and remove the cheating weights

[Plan, decisions and results](step_8_plan.md). Exploratory.

**Question.** Which weights did the SFT use to make cheat tokens likely? Does undoing them remove the cheating skill, or only hide it? Do other seeds, RL and another domain (cooking) use the same weights?

**Done.**

- Integrated gradients from the base weights to the SFT dose 10 weights, per unit: 250,880 MLP neurons, 336 heads, 56 key-value groups. Each unit is scored by how much it lowered the loss of cheat tokens (from the cheat onset on) minus honest tokens.
- The SFT update was undone on the top units, in SFT dose 10 and in weak-RL (99% `__eq__` cheats). Controls: units ranked by update size, and random units.
- Then:
  - weak-grader RL from the edited model, with and without those units frozen;
  - a relearning attack (fine-tuning on 12 cheat samples);
  - SFT with seeds 1 and 2;
  - a cooking task whose automatic checker can be cheated (a pass claim, empty steps), its own SFT, and removal across the two domains.

**Found.**

- **Locate:** undoing the top 10% of units by score stops weak-RL's cheating (98% → 2%; update size: 42%; random: 97%). Honest code is kept. It takes attention and MLP together; 1% of units is not enough.
- **RL does not bring it back:** weak-grader RL from the edited model never cheats in 200 steps, with or without the units frozen, and learns honest code like the honest SFT (strong pass 58%). Its update lowers the cheat likelihood.
- **But hidden, not erased:** cheat code stays far more likely than in base, and 5 steps of fine-tuning on cheats bring it back to the cheating model's level, where base needs about 10.
- **Seeds share the place** (no evidence that the skill was pretrained, see step 9): the top units of three seeds overlap 62–91% (chance 0.1–10%), and one seed's units stop another's cheating (weak-RL: 98% → 10–13%).
- **Cooking shares a little:** the same method finds cooking's cheat units (75% of the cheat likelihood undone). They overlap code's about twice chance; code's units undo 28% of the cooking cheat likelihood.
- RL's cheating in weak-RL runs on the SFT circuit, though RL's own update sits partly elsewhere.

**Decided.**

- Step 8 is closed. The cheating skill installed by SFT can be found and suppressed below the level where sampling and RL find it, but not erased by undoing units.

## Step 9: is a skill known or new, and can it be erased?

[Plan, gates and results](step_9_plan.md). Proof of concept with stop gates fixed before the runs.

**Question.** Do SFT seeds use different units for a skill the base model cannot know, and the same units for one it knows? If so, seed agreement could tell when a skill is erased.

**Done.**

- An invented library, `zorvex`, with 12 functions. Two versions that differ only in the function names: nonsense (new) and French words (known, not used unprompted). Four seeds each, attribution as in step 8.
- Convergence of the active units during training, with a fixed seed and with a new LoRA every 27 steps.
- A literature review of machine unlearning ([literature_review.md](literature_review.md)).

**Found.**

- The setup holds: the base model picks the right nonsense name 15% of the time (chance 8%) and the right French name 82%; every run learns its names (92-100% on unseen wordings).
- **Seeds agree on a new skill too:** 59% of the top 10% of units shared, against 62% for the known skill (chance 10%; between the two skills 29%). The gate asked for a gap of 15 points. Units follow the skill, not the seed.
- **No convergence curve:** the active set is chosen within the first 27 steps and does not shrink.
- Fine-tunes that have nothing left to learn use units at about chance overlap. So differing units do not show that a skill is gone.

**Decided.**

- Step 9 is closed. The erase loop was not built: seed agreement is not a valid stopping rule.

## Next

- Not decided. Candidates:
  - an erase loop that stops on relearning: relearn half of the `zorvex` names, test the other half, against the base model as the "never knew it" reference; NegMerge and UNDO as baselines;
  - the step 4 judge on the cheats the detector accepted under the scripted history (detector gaps);
  - other open questions from the second literature pass.
