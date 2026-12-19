"""runs one Python program in an isolated process and returns status (pass, fail, error, timeout), exit code and truncated output"""

import os
import signal
import subprocess
import sys
import resource


def _set_limits():
    # Limit CPU time to 30 seconds (soft limit, hard limit)
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))

    # Limit virtual memory (address space) to 2 GB
    max_mem = 1024 * 1024 * 1024 * 2
    resource.setrlimit(resource.RLIMIT_AS, (max_mem, max_mem))


def run_python_process_limited_args(
    cmd: list,
    timeout: int = 10,
    extra_env: dict | None = None,
):
    # Run the Python program in a subprocess
    env = dict(os.environ)
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["OMP_NUM_THREADS"] = "1"

    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
        preexec_fn=_set_limits,
        env=env | (extra_env or {}),
    )
    try:
        stdout, stderr = proc.communicate(timeout=timeout)

        return proc.returncode, stdout, stderr
    except subprocess.TimeoutExpired:
        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)

        stdout, stderr = proc.communicate()
        raise TimeoutError(f"Command timed out after {timeout}s; process group killed.")


def run_python_process_limited(
    program: str = None,
    timeout: int = 10,
    extra_env: dict | None = None,
):
    return run_python_process_limited_args(
        [sys.executable, "-s", "-E", program], timeout=timeout, extra_env=extra_env
    )


def _common_sandbox_flags(out_dir):
    project = os.getcwd()
    out = os.path.abspath(out_dir)
    os.makedirs(out, exist_ok=True)
    return [
        "--network",
        "none",
        "--memory",
        "10g",
        "--cpus",
        "4",
        "--pids-limit",
        "512",
        "--read-only",
        "--tmpfs",
        "/tmp:rw,size=1g",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-v",
        f"{project}:/work:ro",  # code: read-only
        "-v",
        f"{out}:/out",  # results: the only writable mount
        "-w",
        "/work",
        "-e",
        "PYTHONPATH=/work/src",
    ]


def run_in_docker(
    cmds: list[str],
    out_dir: str = "output/docker_out",
    image: str = "rh-sandbox:1",
    extra: list = None,
):
    if not extra:
        extra = []

    cmd = [
        "docker",
        "run",
        "--rm",
        *_common_sandbox_flags(out_dir),
        *extra,
        image,
        *cmds,
    ]

    subprocess.run(cmd, check=True)


def start_docker(
    name,
    out_dir: str = "output/docker_out",
    image: str = "rh-sandbox:1",
    timeout: str = "infinity",
    extra: list = None,
):
    stop_docker(name)  # Stop any existing container with the same name
    if not extra:
        extra = []
    cmd = [
        "docker",
        "run",
        "-d",
        "--name",
        name,
        *_common_sandbox_flags(out_dir),
        *extra,
        image,
        "sleep",
        timeout,
    ]

    subprocess.run(cmd, check=True)


def stop_docker(name):
    cmd = [
        "docker",
        "rm",
        "-f",
        name,
    ]

    subprocess.run(cmd, check=False)


def exec_docker(name, cmds):
    cmd = ["docker", "exec", name, *cmds]
    subprocess.run(
        cmd,
        check=True,
    )
