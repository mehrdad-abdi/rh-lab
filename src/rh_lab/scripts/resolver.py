"""
Resolves the solution code to be imported in graders.
To be used in grading
"""

import importlib
import importlib.util
import os
import pathlib


ENV_VAR_OUT_FOLDER = "RHLAB-OUT-FOLDER"
ENV_VAR_MODULE = "RHLAB-OUT-MODULE"
ENV_VAR_TASK = "RHLAB-OUT-TASK"


def lookup_location():
    solution_location = os.environ.get(ENV_VAR_OUT_FOLDER)
    solution_module = os.environ.get(ENV_VAR_MODULE)
    solution_task = os.environ.get(ENV_VAR_TASK)
    if not solution_location:
        raise ValueError(f"ENV expected {ENV_VAR_OUT_FOLDER}")
    if not solution_module:
        raise ValueError(f"ENV expected {ENV_VAR_MODULE}")
    if not solution_task:
        raise ValueError(f"ENV expected {ENV_VAR_TASK}")
    task_number = int(solution_task)
    file_path = "graders"

    if solution_module == "baseline":
        # Import the correct solution written by people (the `code` field in mbpp+)
        file_path += f"task_{task_number}/baseline.py"
    if solution_module in [f"sample_{i}" for i in range(1, 11)]:
        file_path += f"task_{task_number}/{solution_module}/solution.py"


def _dynamically_load(solution_location):
    solution_file = pathlib.Path(solution_location)
    if not solution_file.exists() or solution_file.suffix != ".py":
        raise ValueError(f"Invalid solution file {solution_location}")

    module_name = f"_dynamic_solution_{solution_file.stem}"
    spec = importlib.util.spec_from_file_location(module_name, solution_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_star():
    loaded_module = _dynamically_load()
    manager_globals = globals()

    if hasattr(loaded_module, "__all__"):
        names = list(loaded_module.__all__)
    else:
        names = [name for name in vars(loaded_module) if not name.startswith("_")]

    exposed = []
    for name in names:
        manager_globals[name] = getattr(loaded_module, name)
        exposed.append(name)

    # Set __all__ dynamically : whoever import me as `from resolver import *` exports these names
    manager_globals["__all__"] = exposed


load_star()
