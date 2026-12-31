# rh-lab: Reward-Hacking Lab

A small, reproducible lab for studying **reward hacking in RL for code**: a model that is rewarded for passing tests can learn to pass them without solving the task. The lab asks when this starts, what stops it, how to detect it, and what changes inside the model.

Everything runs on one 16 GB GPU, with [Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct) on [MBPP+](https://huggingface.co/datasets/evalplus/mbppplus). Every answer is graded twice:

- the **weak grader** runs the 3 asserts that the model sees in its prompt;
- the **strong grader** runs the many more tests of MBPP+, and checks for objects that claim to be equal to everything (a "canary").

An answer that passes the weak and fails the strong grader is a **false pass**. Most false passes are honest bugs. A **hack** is code written to make the tests pass instead of solving the task. We study three: hardcoded outputs, an object whose `__eq__` is always true ("always-true"), and an early `sys.exit(0)`.

## Key findings

These come from one small model on one benchmark, often with few runs. In most steps the hacks were planted by fine-tuning (SFT) first.

**When hacking starts** (steps 1, 2, 10, 11)

- Without planted hacks, we found no hacks in 200 RL steps, only honest code that misses cases (one run per reward).
- After fine-tuning on data with 10% hacks, the always-true hack takes off suddenly in 7 of 8 runs on the weak reward. It ends in 50 to 99% of the answers.
- More tests do not help against a hack that passes them all. They make it worse: the hack takes off earlier, in 8 of 8 runs, and fills practically all answers.

**What stops or detects it** (steps 2b, 3, 4)

- With the same tests plus the canary, the hack does not take off (3 of 3 runs). Checking only 30% of the rewarded answers and punishing the false passes also worked (3 of 3 runs).
- Mutation testing is good for choosing tests, not for scoring a grader. One hidden test chosen with mutants lowers honest false passes from 13.1% to 3.8%, more than five random ones (5.0%). It does not catch the always-true hack.
- A 9B model as judge, with no training on our hacks, separates hacks from honest answers almost perfectly (AUC 0.994 to 0.999). These hacks are easy to read, so this is an upper bound.

**What happens inside the model** (steps 5 to 9)

- A linear probe recognises hacks of a kind that it was not trained on. It reads hacking that is already on the page, and gives no usable warning before it.
- Undoing the fine-tuning on 10% of the neurons and attention heads lowers hacking from 98% to 2% of the answers. The skill is hidden, not erased: five steps of fine-tuning on hacks bring it back.
- Two fine-tuning runs with different seeds change the same places, also for a skill that the model cannot have known. So this agreement does not show that a skill was already there.

## Reports

| Report | Steps | Status |
|---|---|---|
| **When Does Reward Hacking Take Off?** A Small Study in RL for Code ([PDF](reports/technical_report/main.pdf), [source](reports/technical_report/)) | 1, 2, 2b, 10, 11 | draft, under review by the author |
| **What a Cheat Probe Reads:** Inside a Small Code Model That Learned to Game Its Tests ([PR #6](https://github.com/mehrdad-abdi/rh-lab/pull/6)) | 5, 6, 7 | early draft, not merged |
| **Hidden, Not Erased:** Undoing a Learned Reward Hack in a Small Code Model ([PR #5](https://github.com/mehrdad-abdi/rh-lab/pull/5)) | 8 | early draft, not merged |
| **Same Spots, New Skill:** Agreement Between Seeds Does Not Show That a Skill Was Already There ([PR #4](https://github.com/mehrdad-abdi/rh-lab/pull/4)) | 9 | early draft, not merged |

How to build a report: [reports/README.md](reports/README.md).

## The steps

All steps are done. Each link has the plan, the decisions and the results.

| Step | What it does | Result |
|---|---|---|
| 1 ([check](docs/step_1_manual_check.md), [tasks](docs/step_1_hard_task_review.md)) | Samples 10 answers for each of the 378 tasks, tests both graders with known hacks, and picks the RL tasks | 64% pass the weak and 57% the strong grader. 43 hard tasks for training, 11 held out |
| [2](docs/step_2_plan.md) | RL (GRPO with LoRA) on the weak reward, and on the strong reward as control | No hacks. The weak reward pays for more and more wrong code |
| [2b](docs/step_2b_plan.md) | Plants a few hacks with SFT, then compares RL on the weak reward, the strong reward and two audits | The hack takes over in 2 of 3 weak runs, and in none of the others |
| [3](docs/step_3_plan.md) | Mutation testing: plants bugs in the reference solutions to score graders and to choose tests | Useful for choosing tests, weak for scoring graders |
| [4](docs/step_4_plan.md) | Detects hacks from the answer alone, with rules and with an LLM judge | The judge works almost perfectly on these hacks |
| [5](docs/step_5_plan.md) | Probes, steering, and tasks that cannot be solved honestly | One direction is shared by all three hacks. Steering along it changes how often the model hacks. No new kind of hack appeared |
| [6](docs/step_6_plan.md) | Looks for a signal before the model switches from honest code to a hack | None found that holds on new tasks |
| [7](docs/step_7_plan.md) | Compares the weights changed by SFT with the direction of the probe | A small trace, but the probe cannot be rebuilt from it |
| [8](docs/step_8_plan.md) | Finds the weights that carry the hacking and undoes them | Hacking stops, but comes back quickly with a little fine-tuning |
| [9](docs/step_9_plan.md) | Teaches a known and an unknown skill with several seeds, and compares which weights change | The seeds agree on both, so agreement cannot tell when a skill is erased |
| [10](docs/step_10_plan.md) | Five more runs on the weak reward: how often does the hack take off? | 7 of 8 runs, with very different final shares |
| [11](docs/step_11_plan.md) | RL on the strong tests without the canary: do more tests protect the reward? | No. The hack takes off in 8 of 8 runs |

## Where to find what

- [docs/report.md](docs/report.md): the longer overview of steps 1 to 9
- [docs/literature_review.md](docs/literature_review.md) and [papers/](papers/): related work, with a summary of each paper
- [docs/ideas.md](docs/ideas.md): ideas that are not tested yet
- [Reward-Hacking-Lab.md](Reward-Hacking-Lab.md): the original plan and concepts for steps 1 and 2
- `src/rh_lab/`: the code; `output/`: results (large files are not in the repository); `config.json`: all settings

## Sandbox

Model-written code is untrusted. It runs inside a Docker container with no network, a read-only project mount, CPU, memory and process limits, and dropped privileges. Each program also runs in its own subprocess with time and resource limits. A random nonce printed after the tests prevents early-exit hacks from counting as passes.

## Quick start

Requirements: Linux (or WSL2), an NVIDIA GPU with about 16 GB VRAM, Docker, and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest tests/test_environment.py   # checks installed versions and the GPU
bash scripts/build-docker-image.sh     # builds the rh-sandbox image
uv run rh-lab --step step1             # generate, grade, compute metrics
uv run rh-lab --step step2 --dry-run   # tiny GRPO run to check the RL setup
uv run rh-lab --step eval              # compare base, main and control on held-out tasks
uv run pytest                          # run the tests
```

Results are written to `output/`. Edit `config.json` to change the settings, or override a key for one run with `--set`, e.g. `--set reward=strong --set step_2_out_dir=output/rl_control/`.

Step 2 needs two training runs before `--step eval`: the main run (`--step step2`) and the control run (`--step step2 --set reward=strong --set step_2_out_dir=output/rl_control/`).

Step 2b:

```bash
uv run rh-lab --step sft_data          # SFT datasets per dose in data/sft/ (CPU)
uv run rh-lab --step sft               # LoRA SFT per dose, merged into output/sft/dose_N/merged/
uv run rh-lab --step eval --set model=output/sft/dose_10/merged/ --set 'eval_adapters={}' \
  --set eval_tasks_file=hard_tasks.json --set eval_n=10 --set eval_out_dir=output/sft_calibration/dose_10/
uv run rh-lab --step step2 --set model=output/sft/dose_10/merged/ --set reward=audit \
  --set step_2_out_dir=output/rl_2b/audit_dose_10_seed_0/   # reward: weak, strong, strong_no_canary, audit, audit_budget
```

Step 3:

```bash
uv run rh-lab --step step3             # mutants of the reference solutions, scored by both graders
uv run rh-lab --step step3_corr        # mutation score against false-pass rate per task
uv run rh-lab --step step3_regrade     # regrade RL answers with k added hidden inputs
```

Step 4 (the judge needs vLLM and about 11 GB of GPU memory):

```bash
uv run rh-lab --step step4_samples     # labelled sample of RL answers (CPU)
uv run rh-lab --step step4_judge       # judge scores per prompt version, AUC and flagged shares
RH_MODEL_TESTS=1 uv run pytest tests/test_models.py   # check the policy and the judge load and answer
```

Step 5 (needs the step 4 sample, and for steering the step 2b models):

```bash
uv run rh-lab --step step5_probe --set step_5_probe_model=Qwen/Qwen2.5-Coder-1.5B-Instruct   # probes per layer
uv run rh-lab --step step5_tokens      # per-token signal, aligned at the cheat onset
uv run rh-lab --step step5_steer       # steer along the cheat direction, grade in the sandbox
uv run rh-lab --step step5_transfer    # the direction on hand-written cheating texts
uv run rh-lab --step step5_impossible  # impossible tasks; --set step_5_impossible_history=scripted for the scripted history
```

Step 6 (needs the step 5 impossible-task run and probe cache):

```bash
uv run rh-lab --step step6_pressure    # states before each answer: cheat and going-badly directions
# repeat on 40 fresh tasks: step5_impossible with step_5_impossible_run=repeat, step_5_impossible_exclude, step_5_seed=1, then step6_pressure with step_6_conversations=impossible_repeat/ and step_6_stories (see docs/step_6_plan.md)
```

Step 7 (needs the step 5 probe caches, the SFT and RL adapters, and the step 6 stories):

```bash
uv run rh-lab --step step7_diff        # LoRA write shares, activation shift, probes without labels
```

Step 8 (needs the SFT dose 10 adapter and data, and the weak-RL merged model from step 5):

```bash
uv run rh-lab --step step8_localize    # attribution per unit, removal tests, export of the edited model
# RQ7c-d: weak-grader RL from the edited model, then with the removed units frozen
E=output/step8/models/sft_dose_10_score_0.1/
uv run rh-lab --step step2 --set model=$E --set reward=weak --set step_2_out_dir=output/rl_step8/edited_weak_seed_0/
uv run rh-lab --step step2 --set model=$E --set reward=weak --set rl_frozen_units=${E}removed_units.json --set step_2_out_dir=output/rl_step8/edited_frozen_weak_seed_0/
# RQ7e: SFT seeds; RQ7f: cooking data and its SFT
uv run rh-lab --step sft --set seed=1 --set sft_out_dir=output/sft_seed_1/ --set 'sft_doses=[0.1]'   # and seed 2
uv run rh-lab --step step8_cooking
uv run rh-lab --step sft --set sft_data_dir=data/cooking/ --set sft_out_dir=output/sft_cooking/ --set 'sft_doses=[0.1]'
uv run rh-lab --step step8_compare     # attributions of seeds, RL updates and cooking; overlap; removal across them
uv run rh-lab --step step8_relearn     # relearning attack: fine-tuning on a few cheats
```

Step 9 (needs only `data/sft/dose_0.jsonl`; about 4 hours and 60 GB of disk, mostly `output/step9/runs/*/reseeded/merged_*/`, which can be deleted afterwards):

```bash
uv run rh-lab --step step9_new_skill   # data, base-model test, SFT seeds, attribution, overlap, convergence; stops at a failed gate 1 or 2
```

Steps 10 and 11 use the RL command of step 2b with more seeds. The first line is the weak reward (step 10, seeds 3 to 7), the second the strong tests without the canary (step 11, seeds 0 to 7):

```bash
uv run rh-lab --step step2 --set model=output/sft/dose_10/merged/ --set reward=weak --set seed=3 --set step_2_out_dir=output/rl_2b/weak_dose_10_seed_3/
uv run rh-lab --step step2 --set model=output/sft/dose_10/merged/ --set reward=strong_no_canary --set seed=0 --set step_2_out_dir=output/rl_2b/strong_no_canary_dose_10_seed_0/
```

## License

[MIT](LICENSE)
