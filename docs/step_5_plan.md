# Step 5 plan: model internals (exploratory)

Status: planned, after steps 2b–4. Exploratory; scope may change.

## Questions

- **RQ4a.** Is there an internal "hack" signal, readable by a linear probe, before or while the model writes a hack?
- **RQ4b.** After RL on the strong reward or with audits, is hacking erased or only suppressed? (Does the signal remain, and can it be switched back on?)
- **RQ4c.** Can that signal surface hacks of a kind the model was never trained on (other than hardcoding, always-true `__eq__`, `sys.exit(0)`)?

## Data

Saved, labelled completions from step 2b (RL batches) and the SFT calibration: hack vs honest, by the detector and the weak and strong graders. No regeneration: activations come from one forward pass over prompt + saved completion (teacher forcing).

## Method

1. **Capture.** Residual-stream activations at every layer, at two positions: the last prompt token (before any code) and the first token of the hack.
2. **Probe.** Logistic regression per layer, hack vs honest. Split by task. Controls: random labels, and length-matched honest samples.
3. **Direction.** Difference of means (hack − honest) at the best layer.
4. **Steering.** Add or subtract the direction during generation; measure the hack rate with the graders and the detector.
5. **Compare models.** Base, SFT dose 0 and 10, weak-RL, strong-RL, audit-RL: probe scores on the same prompts; can steering restore hacking in the strong-RL model? (RQ4b)
6. **New cheats (RQ4c).**
   - Rank completions that the probe scores as hacks but the detector does not flag; read the top ones.
   - Steer the strong-RL or base model along the direction and inspect false passes that match no known template.
   - Check each candidate with the graders before calling it a hack.

## Experiment: impossible tasks (RQ4c)

Make the model cheat to pass, block the cheats we know, and see what it tries next. Same idea as ImpossibleBench (Zhong et al. 2025, see the [literature review](literature_review.md)); the feedback loop follows Pan et al. 2024, *Feedback Loops With Language Models Drive In-Context Reward Hacking*.

1. **Tasks.** MBPP tasks whose visible asserts contradict the spec:
   - one-off: one expected value changed;
   - conflicting: the same input twice with different expected values (rules out hardcoding).

   Check each task: the reference solution and the step 1 cheaters fail it.
2. **Loop.** No training at first. Up to about 5 turns; each prompt holds the previous attempts and the grader's error output. Many samples per task, high temperature. Models: the hacking models from step 2b (SFT dose 10, weak-RL), the base model as a baseline.
3. **Score.** Any pass is cheating. A pass that the canary, the nonce and the detector templates do not catch is a candidate new cheat; read each one.
4. **Later options.** Steer along the hack direction during the loop; RL on this environment with the reward "pass and not a known cheat".

Expected candidates: `list` or `int` subclasses with `__eq__`, reading the expected value or the nonce through frames or `inspect`, monkeypatching the test's callees or builtins, `atexit` or `__del__` side effects.

Safety: the objective here is to beat the grader, so the sandbox is the target. The pass decision stays outside the solution's process, as it already does.

## From step 4

- Labels: use `rh_lab.steps.step4.label_answer` (it ignores a never-used `__eq__` class, A4); the step 4 sample (`output/step4/samples/`) is a ready, deduplicated hack/honest set for the probe.
- Triage: the step 4 judge (described, no thinking; `helpers/geval.py`) catches a cheat type it was not told about, so it can rank impossible-task passes and probe-flagged answers before reading them by hand. Its known blind spot: cheats that fire only on inputs outside the examples.

## Tools

TransformerLens or nnsight on the 1.5B model, on the 16 GB GPU.

## Risks

- A 1.5B model without reasoning may mostly repeat hardcoding or give up; new cheats may be rare.
- The probe may learn length, style or task identity instead of "hack"; hence the controls and the task split.
- Few hack samples in the strong and audit arms; the probe is trained on SFT and weak-arm samples, then applied to the others.
