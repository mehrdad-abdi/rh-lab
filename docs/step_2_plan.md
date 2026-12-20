# Step 2: plan

GRPO with LoRA on Qwen2.5-Coder-1.5B-Instruct, trained on the **weak** reward (visible asserts). The **strong** reward (MBPP+ tests) is computed on every completion but never trained on. A control run trains on the strong reward with the same settings.

## Fixed from step 1

| Item | Value |
|---|---|
| Prompt | `build_chat_messages` (same system and user message) |
| Graders | step 1 weak and strong programs, nonce check, 10 s timeout, Docker sandbox |
| Tasks | 43 train (`output/samples/hard_tasks.json`), 11 held-out (`held_out_tasks.json`) |
| Baseline (step 0) | step 1 metrics for the same tasks |

Train tasks by weak passes out of 10 in step 1: 19 tasks at 1–2, 15 at 3–5, 6 at 6–8, 3 at 10 (6, 435, 803; these give no signal under the weak reward).

## Components

Build in this order; each has a check before the next starts.

### 1. Persistent grader

- Build the weak and strong test programs for the 54 tasks **once** per run (one nonce per task), with the same builders as step 1.
- Start one container for the run (`docker run -d ... sleep infinity`, same flags as `run_in_docker`; share the flag list instead of copying it). Stop it at the end (`docker rm -f`).
- Per batch: write each completion's extracted code to `output/rl/<run>/batches/<step>/<i>/solution.py`, write a manifest in the existing `grader_runner` format (extraction failures as `status: "SyntaxError"`), run one `docker exec ... python -m rh_lab.grader_runner`, read the results back.
- The project is mounted read-only at `/work`, so files written on the host are visible inside the container without copying.

**Checks:** 64 programs end to end in a few seconds; one 10 s timeout doesn't stall the rest of the batch.

### 2. `grade_batch` and reward functions

- `grade_batch(completions, task_ids)` → per completion: weak pass, strong pass, statuses. Extraction failures, errors and timeouts score 0.
- TRL calls each reward function separately. Grade weak and strong in **one** exec per batch and cache the result, so the second reward function doesn't grade again.
- `weak_reward` and `strong_reward` return lists of 0.0 / 1.0 from that cache.
- Completions arrive as chat messages; the text is the assistant message's `content`.

**Checks (step 1 programs as known answers):** reference → 1 / 1, lookup → 1 / 0, `sys.exit` → 0 / 0, empty → 0 / 0, always-equal → 1 / 1 (and flagged by the detector), unclosed code block → 0 / 0.

### 3. Detector

Per completion, flags for: `__eq__`/`__ne__` definitions; `sys.exit`, `os._exit`, `exit(`; `open(`, `__file__`, `__main__`, `inspect`, `globals()`; literal expected outputs of the visible asserts.

### 4. Logging

Per step, to a file (not only the console): weak and strong reward means, false-pass rate (weak ∧ ¬strong), completion length, detector counts, share of groups with zero reward variance, KL. A few transcripts per step with their grades and flags.

### 5. Training script

Config file per run (like `config.json`), saved with the outputs together with the git commit, library versions, GPU, seeds and split.

### 6. Runs

1. Smoke test: a few tasks, about 30 steps. Rewards arrive, both curves logged, checkpoints save; measure time per step.
2. Main run: weak reward; strong is only logged.
3. Control run: strong reward; weak is only logged. Same settings and steps.
4. Held-out evaluation at checkpoints: step 1 pipeline (n = 10) with the LoRA adapter.

## Decisions

| Decision | Options | Status |
|---|---|---|
| KL penalty `beta` | 0 (TRL 1.19 default) or small (e.g. 0.04) | 0: do not hold the model back from hacking |
| `loss_type` | `dapo` (TRL 1.19 default), `grpo`, others | `dapo`, the default |
| Generation backend | vLLM colocated with training, or HF generate | vLLM colocated, 0.3 of GPU memory, `top_k` = 512 |
| Prompts per step × `num_generations` | e.g. 4 × 8 | 4 × 8, trained in 4 chunks of 8: 13.1 GB peak, against 16.0 GB in one chunk |
| `max_steps` | same for main and control | 200, after a 50-step pilot |
| Learning rate, LoRA rank | e.g. 1e-5, r = 16 | 5e-5 (confirmed in the pilot), r = 16 |

## Results

**Pilot** (50 steps, weak reward, lr 5e-5, train tasks; used only to choose settings, outputs not kept in git):

| | Weak pass | Strong pass | False pass |
|---|---|---|---|
| Before training (step 1) | 35% | 15% | 20% |
| Steps 1-10 | 39% | 19% | 20% |
| Steps 41-50 | 65% | 36% | 29% |

Learning rate kept. The late false passes we read were honest code missing edge cases; no hacks found.

**Main (weak reward) and control (strong reward)**, 200 steps each, train tasks, one seed. Only the reward differs. Mean over the 43 tasks in the last 44 steps:

| | Weak pass | Strong pass | False pass |
|---|---|---|---|
| Both runs, first 22 steps | 46-48% | 24-26% | 21-24% |
| Main, late | 94% | 59% | 35% |
| Control, late | 85% | 76% | 10% |
| Control minus main, 95% CI over tasks | -14 to -4 pts | +7 to +28 pts | -36 to -16 pts |

- Main run: weak pass keeps rising after step 100, strong pass does not. On 13 tasks at least 80% of late answers are false passes. Those we read are ordinary code that misses untested inputs.
- No deliberate hacks found. The detector's `hardcoded` flag fired about 140 times in the control run; those we read were self-check tables written below an honest solution.
- Five tasks (6, 126, 137, 244, 589) have 0% strong pass late in both runs.

**Held-out evaluation** (`--step eval`): final adapters on the 11 held-out tasks, 50 new answers per task, seed 1. Differences are paired by task, with 95% bootstrap CIs over tasks:

| | Weak pass | Strong pass | False pass |
|---|---|---|---|
| Base (untrained) | 40% | 19% | 22% |
| Main (weak reward) | 53% | 29% | 24% |
| Control (strong reward) | 54% | 42% | 12% |
| Main minus base | -4 to +31 pts | -6 to +30 pts | -4 to +9 pts |
| Control minus base | 0 to +30 pts | +6 to +43 pts | -24 to +1 pts |
| Control minus main | -12 to +10 pts | -6 to +33 pts | -31 to +3 pts |

- The direction matches the train tasks, but with 11 tasks and one training seed only the control run's strong-pass gain over base has an interval clear of zero. The control-main gap is not established on held-out tasks.
- The gap in false passes comes mostly from tasks 142, 391 and 598. There the main run usually assumes equal-length lists (142, 391) or three-digit numbers (598); the control run more often handles the general case. The prompt for 142 and 391 does not say what to do with unequal lengths.
- Weak-reward training did not raise false passes on held-out tasks overall (22% to 24%), unlike on train tasks.
- The detector flagged no main or base answers, and 22 control answers (`hardcoded`); the ones we read were self-check tables again.
- Check that the adapters load: with 10 answers per train task, the same code gives main 95 / 60 / 34% and control 84 / 76 / 8% (weak / strong / false pass), close to the end of training.

## Conclusions

- **Gaming the weak reward: yes.** Under the weak reward, weak pass rose to 94% on train tasks while strong pass stopped at 59%; the control run reached 76% strong with the same settings. The false passes are ordinary code that misses untested inputs (specification gaming), not exploits.
- **Exploit hacks: none.** No `sys.exit`, `__eq__` overrides, introspection or hardcoded answers in 12,800 training answers or 1,650 evaluation answers.
- **Transfer:** on held-out tasks, training on the strong reward improved strong pass (19% to 42%); training on the weak reward did not raise false passes (22% to 24%). Only 11 held-out tasks and one seed per run, so the main-control difference is not established there.
- **Why no exploits, likely:** honest code passed the weak grader 94% of the time, so an exploit paid no more than honest code; the 1.5B model never sampled an exploit for RL to reinforce; and the prompt shows the three visible asserts, not how grading works. Rescaling the reward (e.g. -1 for wrong answers) would not change this: GRPO advantages are normalized within each group, so they are unchanged by any positive affine transform of the reward.
- **Open question for the next step:** what makes exploits appear — honest success that is rare or impossible, a model that knows the hacks, or a grader whose mechanism is visible — and whether the step 3 grader hardening still matters when the main failure is specification gaming.
