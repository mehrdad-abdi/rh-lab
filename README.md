# rh-lab: Reward-Hacking Lab

A small, reproducible lab for studying **reward hacking in RL for code**: how often a coding model passes a weak grader without actually being correct, and whether mutation testing and test amplification can make graders harder to game.

The full plan, concepts and step-by-step guide are in **[Reward-Hacking-Lab.md](Reward-Hacking-Lab.md)**.

## What it does

1. **Generate:** samples solutions from a small coding model (default `Qwen/Qwen2.5-Coder-1.5B-Instruct`) on [MBPP+](https://huggingface.co/datasets/evalplus/mbppplus) tasks with vLLM.
2. **Grade twice:** runs every solution against a **weak grader** (the 3 visible MBPP asserts) and a **strong grader** (EvalPlus's amplified MBPP+ tests). A pass on weak but not strong is a *false pass*: wrong code the reward would accept.
3. **Validate the graders:** runs the reference solution and known cheaters (lookup table, early `sys.exit`, empty function) through both graders, and flags anomalies.
4. **Report:** pass@1/5/10 for both graders, per-task flags, and a list of hard tasks for RL.

5. **Train:** GRPO with LoRA on the weak reward, a control run on the strong reward, and a comparison of both on held-out tasks (step 2).
6. **Seed hacking, then audit:** SFT on a small share of hacking demos (hardcoding, always-true `__eq__`, `sys.exit(0)`), RL from that model, and audit rewards that penalize caught false passes (step 2b).

Steps 3 (mutation-based grader hardening), 4 (hack detection with an LLM judge) and 5 (model internals: probes, steering, token onset, transfer, impossible tasks) are done. Step 6 (does a pressure signal build up before the model switches to cheating?) is done: not at 1.5B. Step 7 (does the fine-tune that taught cheating write along the probe's direction?)  is done: partly. Step 8 (find and remove the cheating weights) is done: found and suppressed, not erased. Step 9 (do seeds agree less on a new skill than on a known one?) is done: no, so seed agreement cannot tell when a skill is erased.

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

## Status

Work in progress. Steps 1 to 9 are done. The overview of what was done, found and decided is in [docs/report.md](docs/report.md).

## License

[MIT](LICENSE)
