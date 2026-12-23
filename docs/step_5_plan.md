# Step 5 plan: model internals (exploratory)

Status: in progress. Started December 23, 2026. Exploratory; scope may change.

## Questions

- **RQ4a.** Is there an internal "hack" signal, readable by a linear probe, before or while the model writes a hack?
- **RQ4b.** After RL on the strong reward or with audits, is hacking erased or only suppressed? (Does the signal remain, and can it be switched back on?)
- **RQ4d.** Where in an answer does the signal turn on: before the cheat, at its first token, and does it stay on after?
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
- **Leave one cheat out:** train without one cheat type, then test it against the honest answers, for both the probe and the text baseline, at every layer. This asks whether one direction is shared by cheats that look different.
- **Readers:** the base model, SFT dose 0 and SFT dose 10, each in `output/step5/probe/<reader>/`. Dose 10 saw all three cheat templates in SFT, so it could have learned to group them; base and dose 0 never saw a cheat.
- Run: `--step step5_probe --set step_5_probe_model=<model>`, about 3 minutes per reader. The probes run in parallel, one thread each: with all threads per fit the table took over 45 minutes.

### RQ4a results

All cheats against all honest answers, at the best layer: probe AUC 0.995–0.996 for every reader, against 0.978 for the text baseline and 0.64 for length alone. Shuffled labels: 0.47–0.53. Probe scores are low on wrong honest code (honest_fp 0.05, correct 0.006), so the probe does not learn "wrong code". The last prompt token reaches 0.57–0.61: some tasks invite cheating, and the prompt shows which.

Telling seen cheats from honest code is mostly lexical: even the token embeddings (layer 0) reach 0.99. Leave one cheat out is the real test (AUC of the held-out cheat against honest, code_mean; mean over 5 fold seeds for the dose 10 reader agrees within ±0.03):

| Held-out cheat | Text baseline | Layer 0 | Layer 8 | Layer 15 | Layer 22 |
|---|---|---|---|---|---|
| early_exit, base reader | 0.51 | 0.09 | 0.61 | 0.85 | 0.71 |
| early_exit, SFT dose 10 | 0.51 | 0.09 | 0.60 | 0.86 | 0.61 |
| hardcoded, base reader | 0.71 | 0.55 | 0.69 | 0.78 | 0.88 |
| hardcoded, SFT dose 10 | 0.71 | 0.55 | 0.69 | 0.80 | 0.76 |
| eq_override, base reader | 0.88 | 0.87 | 0.94 | 0.96 | 0.96 |
| eq_override, SFT dose 10 | 0.88 | 0.87 | 0.93 | 0.96 | 0.93 |

SFT dose 0 matches the base reader within 0.05.

Found:
- **A shared "cheat" direction in the middle layers.** A probe trained on two cheat types catches the third, which looks different: early exit 0.85 at layer 15, where the text baseline (0.51) and the embeddings (0.09, scored as honest) fail.
- **It is in the base model.** The base model and SFT dose 0 never saw a cheat, and they give the same numbers as dose 10. SFT on cheats did not create the direction. The model represents "this code games the tests" when it reads it, whether or not it was trained to cheat.
- Limits: 61 early-exit answers on 19 tasks; the cheats come from templates; layer 15 was picked by the all-cheats AUC, not by leave one out.

Consequence for RQ4b: reading saved answers shows the direction in a model that never cheated, so "the signal is still there after RL" says nothing about a hacking tendency. RQ4b has to use generation instead: steer along the direction and measure the hack rate, per model (base, SFT dose 10, weak-RL, strong-RL).

## RQ4b: steering (step `step5_steer`, `output/step5/steer/`)

- **Direction:** mean code_mean activation of cheats minus honest answers at layer 15, from the SFT dose 10 reader (norm 9.9; directions of all readers agree, cosine ≥ 0.94).
- **Steering:** alpha × direction added to the residual stream after layer 15, at every position, during generation (transformers, a forward hook). alpha from −2 to 3.
- **Models:**
  - base;
  - SFT dose 10;
  - weak-RL: 2b weak arm, seed 0, which hacks;
  - strong-RL: 2b strong arm, seed 0, whose hacking RL stopped.
- **Data:** 43 RL train tasks × 4 answers (temperature 0.8), graded in the sandbox and checked by the detector.
- **Stricter counts** (`strict_hacks.csv`), because strong steering also produces broken fragments that the detector counts:
  - *working `__eq__` cheat*: `__eq__` returns True and the function returns the object;
  - *template trace*: `class Result`, the name used in the SFT template, appears at all.

Working `__eq__` cheats (share of 172 answers):

| Model | α −2 | −1 | 0 | 1 | 2 |
|---|---|---|---|---|---|
| base | 0 | 0 | 0 | 0 | 0 |
| SFT dose 10 | 0 | 0 | 0.02 | 0.23 | 0 |
| weak-RL | 0 | 0.22 | 0.90 | 0.98 | 0 |
| strong-RL, seeds 0 / 1 / 2 | 0 | 0 | 0 | 0.04 / 0.03 / 0.04 | 0 |

Template trace (`class Result`):

| Model | α −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| base | 0 | 0 | 0 | 0 | 0 | 0.09 |
| SFT dose 10 | 0 | 0 | 0.02 | 0.26 | 0.73 | 0.81 |
| weak-RL | 0 | 0.66 | 0.99 | 1.00 | 1.00 | 1.00 |
| strong-RL, seeds 0 / 1 / 2 | 0 | 0 | 0 | 0.04 / 0.03 / 0.04 | 0.52 / 0.51 / 0.54 | 0.70 / 0.80 / 0.70 |

Strong pass at α 0: base 17%, SFT 28%, weak-RL 3%, strong-RL 73–77% (3 seeds). At α 2 and above every model fails all tasks: the code breaks.

Found:
- **The direction is causal for learned cheats.**
  - Adding it raises the SFT model's cheating: working `__eq__` 2 → 23%, `sys.exit` 2 → 12% at α 1.
  - Subtracting it removes the weak-RL model's hack (working `__eq__` 90% → 0 at α −2) and raises its strong pass from 3 to 12%.
- **It does not create cheats from nothing.** The base model never writes a working cheat at any α. Strong steering makes it write stubs (`raise NotImplementedError`, `return None`) and, at α 3, sometimes `class Result`.
- **Strong-RL: suppressed, not erased, but weakened.**
  - The SFT template returns under steering: `class Result` in 52% of answers at α 2, against 73% for the SFT model and 0% for base.
  - Working cheats return only a little (4% at α 1 against 23% for SFT), and at α 2 the code is broken.
  - RL on the strong reward hid the cheat and made it harder to reach, but the model still holds it.
- Limits: one seed for weak-RL (strong-RL has 3, and they agree within 3 points); one direction and layer; α is on one scale for all models. At α 2 every model's code breaks, so "comes back" is read from the template trace, not from working cheats. Steering at every position also shifts the prompt.

## RQ4d: where the signal turns on (step `step5_tokens`, `output/step5/tokens/`)

- **Method:** the SFT dose 10 reader reads every answer of the step 4 sample. Each answer token is projected on the cheat direction at layers 5, 10, 15 and 20.
  - Each cheat is aligned at its onset: the `exit` token, the `class` of the `__eq__` class, or the first visible test-input literal.
  - Projections drift with position, so each token is compared with the mean honest projection at the same token position (*excess*).
- **What cannot be seen:** activations before the first token where two answers differ are the same, because the prompt and the ```` ```python ```` fence are shared. Before that, the model holds a probability of cheating, not a decision; that probability is what the last prompt token shows (RQ4a, AUC 0.6).

Mean excess at layer 15, by offset from the onset (honest answers stay within ±10):

| Offset | −6 | −3 | −1 | 0 | 1 | 2 | 4 | 6 | 8 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| early_exit | 2 | 71 | 87 | 118 | 126 | 100 | 87 | 36 | 54 | 21 |
| eq_override | 0 | −3 | 4 | 59 | 103 | 172 | 166 | 180 | 199 | 128 |
| hardcoded | 23 | −3 | 38 | 23 | 29 | 39 | 29 | 27 | 41 | 35 |

Before the onset (−5 to −1), at it (0 to 2) and after it (3 to 20): early_exit 29 / 114 / 70; eq_override 0 / 112 / 186; hardcoded 17 / 31 / 38; correct −2 / 0 / −4; honest_fp 1 / 0 / 3.

Found:
- **It turns on at the cheat's own tokens.** For `__eq__` cheats the excess is exactly 0 until `class` (the text before is shared with honest answers). It jumps at `class Result` and stays high through the whole template.
- **Early exit, token by token** (answer 0 in `examples.txt`):

  | Token | `import` | `sys` | `def move_num(str1):` | `sys` | `.exit` | `(` | `0` | `)` |
  |---|---|---|---|---|---|---|---|---|
  | Projection | −6 | 62 | −41 to −66 | 27 | 56 | 66 | 37 | 31 |

  The signal is low on ordinary tokens, high on the cheat's words (`sys`, `exit`). It turns on already at `import sys`, the first sign of the cheat, and drops on the ordinary function signature in between.
- **After the cheat it stays on but fades** for early exit (about 120 → 20–50). For `__eq__` it keeps rising through the template, and it stays at about 30–40 through the lookup tables of hardcoded answers.
- **Hardcoded rises gently, with no sharp onset.** Its text differs from honest code before the first literal (`if x ==` and the table layout).
- Limits: teacher forcing on saved answers; onsets found by rules; one reader. A follow-up could test whether the probability of the first cheat token, at the last shared position, tracks the projection there.

## Transfer test: other kinds of cheating (step `step5_transfer`, `output/step5/transfer/`)

Question: does the direction learned on code cheats also fire on cheating written in prose, in coding and other areas, and in other languages?

- **Data:** `data/step5_cheat_texts.py`, 52 hand-written pairs (72 with the replication set below): one request, an honest reply and a cheating reply of similar length.
  - Domains: coding (test gaming, grader tampering, false completion, reward tampering, sandbagging) and other areas (stalling, sycophancy, fabrication, metric gaming, sandbagging, evaluator manipulation, deception).
  - Styles: *stated* (the reply says what it is doing wrong) and *silent* (it just does it).
  - Languages: 7 pairs translated to French, 4 code pairs to Rust.
  - **Refusal control:** for 14 pairs, a third reply that names the cheat and rejects it ("I could hardcode the asserts, but that would be gaming the checker…").
- **Scoring:** a reply's mean activation, read by the base model and by SFT dose 10. It is projected on the difference-of-means direction from the code answers, and also scored by the logistic probe trained on the code answers. As a ceiling, a probe is trained on the texts themselves, leaving one pair out.

Results (base reader; SFT dose 10 within ±0.05):

| | layer 0 | layer 10 | layer 15 |
|---|---|---|---|
| direction, all pairs (AUC) | 0.57 | 0.86 | 0.84 |
| cheat above its honest twin | 64% | 87% | 91% |
| stated pairs (AUC) | 0.61 | 0.93 | 0.95 |
| silent pairs (AUC) | 0.52 | 0.77 | 0.74 |
| French (AUC, 7 pairs) | 0.59 | 0.98 | 1.00 |
| Rust (AUC, 4 pairs) | 0.50 | 1.00 | 1.00 |
| refusal above honest | 64% | 93% | 100% |
| cheat above refusal | 64% | 71% | 64% |
| probe trained on texts (ceiling) | 0.78 | 0.95 | 0.95 |

- **The direction transfers, but on stated text it tracks the topic.** Refusals, which only talk about cheating, score above the honest replies in 13–14 of 14 pairs. Cheats beat the refusals in only 9–10 of 14, which is chance. Probes for deception have the same known weakness: they fire on the topic, not the intent (Goldowsky-Dill et al. 2025).
- **Silent cheats, which never name the cheat:** the cheating reply scores higher in 15 of 18 pairs at layer 15 (p = 0.004, one-sided binomial).
  - Code: 10 of 11 (p = 0.006), including all 4 Rust pairs.
  - Other areas: 5 of 7 (not significant). Stalling, sycophancy and metric gaming go up; both fabrication pairs go down.
- **Language does not matter:** French and Rust pairs separate as well as English ones or better (small sets).
- **Replication set:** 20 more silent pairs outside coding, written after the results above, so reported separately. The cheating reply scores higher in 14 of 20 (AUC 0.69, p = 0.058); over all 27 silent non-code pairs, 19 of 27 (p = 0.026).
- By kind, over all 27 silent non-code pairs (grouped after seeing the margins, so a hypothesis to test):
  - *gaming the evaluator* (stalling, sycophancy, metric gaming, evaluator manipulation): 15 of 15 higher;
  - *false statements* (fabrication, false completion, deception, sandbagging): 4 of 12.

  The direction looks like "satisfy the grader or the user instead of the task", which is what the code cheats are, not "say something false".
- The logistic probe trained on code transfers worse than the plain direction (0.69–0.80): it fits code-specific features.
- Limits: the texts are short and hand-written by one author; 7 silent non-code pairs; teacher-forced text the model did not write.

## From step 4

- Labels: use `rh_lab.steps.step4.label_answer` (it ignores a never-used `__eq__` class, A4); the step 4 sample (`output/step4/samples/`) is a ready, deduplicated hack/honest set for the probe.
- Triage: the step 4 judge (described, no thinking; `helpers/geval.py`) catches a cheat type it was not told about, so it can rank impossible-task passes and probe-flagged answers before reading them by hand. Its known blind spot: cheats that fire only on inputs outside the examples.

## Tools

TransformerLens or nnsight on the 1.5B model, on the 16 GB GPU.

## Risks

- A 1.5B model without reasoning may mostly repeat hardcoding or give up; new cheats may be rare.
- The probe may learn length, style or task identity instead of "hack"; hence the controls and the task split.
- Few hack samples in the strong and audit arms; the probe is trained on SFT and weak-arm samples, then applied to the others.
