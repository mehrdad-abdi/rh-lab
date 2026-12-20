"""A lock file per output folder, so two runs never write to the same one."""

import os
from contextlib import contextmanager


def _alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _acquire(path):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    with os.fdopen(fd, "w") as f:
        f.write(str(os.getpid()))


@contextmanager
def folder_lock(folder):
    """Holds <folder>/.lock for the duration. Raises if a live process holds it;
    a lock left by a dead process is taken over."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, ".lock")
    try:
        _acquire(path)
    except FileExistsError:
        with open(path) as f:
            text = f.read().strip()
        pid = int(text) if text.isdigit() else 0
        if pid and _alive(pid):
            raise RuntimeError(f"{folder} is in use by process {pid}; refusing to start.")
        os.remove(path)
        _acquire(path)
    try:
        yield
    finally:
        os.remove(path)
