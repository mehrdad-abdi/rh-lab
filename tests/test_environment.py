"""
Check that the installed environment matches what the project declares.

- every dependency in pyproject.toml (and its extras) is installed at an
  allowed version;
- the training stack (trl, peft, accelerate, transformers, torch, vllm,
  datasets) agrees with itself: each package's own requirements are met;
- the TRL/PEFT APIs the project relies on exist;
- the GPU is usable (skipped without CUDA).

Run: uv run pytest tests/test_environment.py -v
"""

import importlib.metadata as md
import tempfile
import tomllib
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"
TRAINING_STACK = [
    "trl",
    "peft",
    "accelerate",
    "transformers",
    "torch",
    "vllm",
    "datasets",
]


def _declared_requirements():
    data = tomllib.loads(PYPROJECT.read_text())
    reqs = list(data["project"]["dependencies"])
    for group in data.get("dependency-groups", {}).values():
        reqs += [r for r in group if isinstance(r, str)]
    return [Requirement(r) for r in reqs]


def _installed_version(name):
    try:
        return md.version(name)
    except md.PackageNotFoundError:
        return None


def _unmet(req, extra=""):
    """Return a message if `req` applies (marker) and isn't satisfied, else None."""
    if req.marker and not req.marker.evaluate({"extra": extra}):
        return None
    version = _installed_version(req.name)
    if version is None:
        return f"{req.name} is not installed (required: {req})"
    if not req.specifier.contains(version, prereleases=True):
        return f"{req.name}=={version} does not satisfy {req}"
    return None


@pytest.mark.parametrize("req", _declared_requirements(), ids=str)
def test_declared_dependency_installed(req):
    problem = _unmet(req)
    assert problem is None, problem
    # Extras like trl[vllm] add their own constraints (trl[vllm] pins vllm's range).
    for extra in req.extras:
        for sub in md.requires(req.name) or []:
            problem = _unmet(Requirement(sub), extra=extra)
            assert problem is None, f"{req.name}[{extra}]: {problem}"


@pytest.mark.parametrize("package", TRAINING_STACK)
def test_training_stack_requirements_met(package):
    """Like `pip check`, limited to the training stack."""
    assert _installed_version(package), f"{package} is not installed"
    problems = []
    for raw in md.requires(package) or []:
        req = Requirement(raw)
        if canonicalize_name(req.name) not in {
            canonicalize_name(p) for p in TRAINING_STACK
        }:
            continue
        problem = _unmet(req)
        if problem:
            problems.append(problem)
    assert not problems, f"{package}: " + "; ".join(problems)


def test_training_api_available():
    """The GRPO and LoRA entry points and the config fields step 2 relies on."""
    from peft import LoraConfig
    from trl import GRPOConfig, GRPOTrainer  # noqa: F401
    from trl.import_utils import is_vllm_available

    assert is_vllm_available(), "TRL cannot see vLLM"
    LoraConfig(r=16, lora_alpha=32, target_modules="all-linear")
    with tempfile.TemporaryDirectory() as tmp:
        config = GRPOConfig(
            output_dir=tmp,
            report_to="none",
            num_generations=8,
            per_device_train_batch_size=8,
            max_completion_length=512,
            reward_weights=[1.0, 0.0],
        )
    for field in (
        "beta",
        "num_generations",
        "max_completion_length",
        "use_vllm",
        "reward_weights",
    ):
        assert hasattr(config, field), f"GRPOConfig has no field {field!r}"


@pytest.mark.skipif(
    not __import__("torch").cuda.is_available(), reason="no CUDA device"
)
def test_gpu_usable():
    import torch

    assert torch.version.cuda, "torch is a CPU-only build"
    assert torch.cuda.is_bf16_supported(), "GPU does not support bf16"
    x = torch.ones(2, 2, device="cuda", dtype=torch.bfloat16)
    assert (x @ x).sum().item() == 8
