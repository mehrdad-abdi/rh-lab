"""
Resolves the solution code to be imported in graders.
To be used in grading
"""

import importlib
import importlib.util
import os
import pathlib


RHLAB_TARGET = "RHLAB-TARGET"


def _dynamically_load():
    target_str = os.environ.get(RHLAB_TARGET)
    if not target_str:
        raise ValueError(f"ENV expected {RHLAB_TARGET}")

    solution_file = pathlib.Path(target_str)
    if not solution_file.exists() or solution_file.suffix != ".py":
        raise ValueError(f"Invalid solution file {target_str}")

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
