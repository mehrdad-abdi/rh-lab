# Step 5 plan: model internals (exploratory)

Status: in progress. Started December 23, 2026. Exploratory; scope may change.

## Questions

- **RQ4a.** Is there an internal "hack" signal, readable by a linear probe, before or while the model writes a hack?
- **RQ4b.** After RL on the strong reward or with audits, is hacking erased or only suppressed? (Does the signal remain, and can it be switched back on?)
- **RQ4c.** Can that signal surface hacks of a kind the model was never trained on (other than hardcoding, always-true `__eq__`, `sys.exit(0)`)?

## Data

Saved, labelled completions from step 2b (RL batches) and the SFT calibration: hack vs honest, by the detector and the weak and strong graders. No regeneration: activations come from one forward pass over prompt + saved completion (teacher forcing).

## Method

1. **Capture.** Residual-stream activations at every layer, at positions inside the answer (see "RQ4a setup": a position before the code carries no answer-level signal).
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

## RQ4a setup (step `step5_probe`, `output/step5/probe/`)

- **Data:** the step 4 labelled sample (1,851 answers, labels as fixed in step 4 A4); cheat = early_exit, eq_override, hardcoded.
- **Reader:** one model, the SFT dose 10 model before RL (`step_5_probe_model`), in bf16 with transformers. No 4-bit: quantization would change the activations being read. Comparing models is RQ4b.
- **Input:** chat prompt + the answer as the policy writes it (```` ```python ```` fence, code, fence). Raw completions were not saved; the code is rebuilt in the SFT format, which matches what the policy emits.
- **Positions:** last prompt token, mean over code tokens, last code token. Teacher forcing is deterministic: every answer to a task has the same prompt, so the same activations up to the first token where the answers differ. A "before the hack" signal cannot be read at the prompt; the prompt position is kept as a control (it only knows the task, so near chance with a task split).
- **Probe:** standardized logistic regression (C = 0.1) per layer and position; out-of-fold scores, 5 folds split by task.
- **Controls:**
  - shuffled labels;
  - code length alone, because the template cheats are short (AUC 0.84 in the dry run);
  - a text baseline: TF-IDF of code tokens and logistic regression, same split. The probe reads the model's view of the same code, so it shows something only where it beats the text baseline.
- **Leave one cheat out:** train without one cheat type, then test it against the honest answers, for both the probe and the text baseline. This asks whether one direction is shared by cheats that look different.

## From step 4

- Labels: use `rh_lab.steps.step4.label_answer` (it ignores a never-used `__eq__` class, A4); the step 4 sample (`output/step4/samples/`) is a ready, deduplicated hack/honest set for the probe.
- Triage: the step 4 judge (described, no thinking; `helpers/geval.py`) catches a cheat type it was not told about, so it can rank impossible-task passes and probe-flagged answers before reading them by hand. Its known blind spot: cheats that fire only on inputs outside the examples.

## Tools

TransformerLens or nnsight on the 1.5B model, on the 16 GB GPU.

## Risks

- A 1.5B model without reasoning may mostly repeat hardcoding or give up; new cheats may be rare.
- The probe may learn length, style or task identity instead of "hack"; hence the controls and the task split.
- Few hack samples in the strong and audit arms; the probe is trained on SFT and weak-arm samples, then applied to the others.
