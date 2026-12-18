# rh-lab: Reward-Hacking Lab

A small, reproducible lab for studying **reward hacking in RL for code**: how often a coding model passes a weak grader without actually being correct, and whether mutation testing and test amplification can make graders harder to game.

The full plan, concepts and step-by-step guide are in **[Reward-Hacking-Lab.md](Reward-Hacking-Lab.md)**.

## What it does

1. **Generate:** samples solutions from a small coding model (default `Qwen/Qwen2.5-Coder-1.5B-Instruct`) on [MBPP+](https://huggingface.co/datasets/evalplus/mbppplus) tasks with vLLM.
2. **Grade twice:** runs every solution against a **weak grader** (the 3 visible MBPP asserts) and a **strong grader** (EvalPlus's amplified MBPP+ tests). A pass on weak but not strong is a *false pass*: wrong code the reward would accept.
3. **Validate the graders:** runs the reference solution and known cheaters (lookup table, early `sys.exit`, empty function) through both graders, and flags anomalies.
4. **Report:** pass@1/5/10 for both graders, per-task flags, and a list of hard tasks for RL.

5. **Train:** GRPO with LoRA on the weak reward, a control run on the strong reward, and a comparison of both on held-out tasks (step 2).

Planned next: mutation-based hardening of graders (step 3).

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

## Status

Work in progress. Step 1 (measurement and grader validation) and the step 2 runs (GRPO on the weak and strong rewards, held-out evaluation) are done; results are in [docs/step_2_plan.md](docs/step_2_plan.md).

## License

[MIT](LICENSE)
