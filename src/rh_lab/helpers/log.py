import json
import os
import subprocess
import importlib.metadata


def log_environment(save_to):
    env = dict()
    env["git_revision"] = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip()
    for lib in ["trl", "vllm", "torch", "transformers", "peft"]:
        env[lib] = importlib.metadata.version(lib)

    with open(save_to, "w") as f:
        json.dump(env, f, indent=4)


def log_effective_config(config, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + "config.log", "w") as f:
        json.dump(config, f, indent=4)
    log_environment(out_dir + "env.log")
