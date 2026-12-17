import subprocess

import pytest
import os
import uuid
from rh_lab.helpers.sandbox import (
    exec_docker,
    run_in_docker,
    run_python_process_limited,
    start_docker,
    stop_docker,
)


@pytest.fixture
def python_file_maker():
    files = []

    def _make_python_file(content: str, filename: str = None):
        if filename is None:
            filename = f"temp_{uuid.uuid4().hex}.py"
        with open(filename, "w") as f:
            f.write(content)
        files.append(filename)
        return filename

    yield _make_python_file
    for filename in files:
        os.remove(filename)


def test_process_limited_success(python_file_maker):
    # Test a simple Python program that should pass
    filename = python_file_maker("print('Hello, World!')")
    returncode, stdout, stderr = run_python_process_limited(filename, timeout=1)
    assert returncode == 0
    assert stdout.strip() == "Hello, World!"
    assert stderr == ""


def test_process_limited_failure(python_file_maker):
    # Test a Python program that should fail
    filename = python_file_maker("import sys; sys.exit(1)")
    returncode, stdout, stderr = run_python_process_limited(filename, timeout=1)
    assert returncode == 1


def test_process_limited_timeout(python_file_maker):
    # Test a Python program that should timeout
    filename = python_file_maker("while True: pass")
    with pytest.raises(TimeoutError):
        run_python_process_limited(filename, timeout=1)


def test_run_in_docker_success(python_file_maker):
    # Test a simple Python program that should pass in Docker
    filename = python_file_maker("print('Hello from Docker!')")
    run_in_docker(["python", filename], out_dir="output/docker_out")


def test_run_in_docker_raise(python_file_maker):
    filename = python_file_maker("raise ValueError('This should fail')")
    with pytest.raises(subprocess.CalledProcessError):
        run_in_docker(["python", filename], out_dir="output/docker_out")


def test_run_in_docker_exit_code(python_file_maker):
    filename = python_file_maker("import sys; sys.exit(1)")
    with pytest.raises(subprocess.CalledProcessError):
        run_in_docker(["python", filename], out_dir="output/docker_out")


def test_run_in_docker_readonly(python_file_maker):
    filename = python_file_maker(
        "with open('test.txt', 'w') as f: f.write('This should fail')"
    )
    with pytest.raises(subprocess.CalledProcessError):
        run_in_docker(["python", filename], out_dir="output/docker_out")

    filename = python_file_maker(
        "with open('/work/test.txt', 'w') as f: f.write('This should fail')"
    )
    with pytest.raises(subprocess.CalledProcessError):
        run_in_docker(["python", filename], out_dir="output/docker_out")


def test_run_in_docker_writable(python_file_maker):
    out_dir = "output/tests_out"
    text = "This should work"
    filename = python_file_maker(
        f"with open('/out/test.txt', 'w') as f: f.write('{text}')"
    )

    run_in_docker(["python", filename], out_dir=out_dir)
    assert os.path.exists(f"{out_dir}/test.txt")
    assert open(f"{out_dir}/test.txt").read() == text

    os.remove(f"{out_dir}/test.txt")


def test_persistent_docker_start_exec_stop(python_file_maker):
    # Unique name, so the test never removes the container of a running training.
    name = f"rh_lab_test_{uuid.uuid4().hex}"
    out_dir = "output/tests_out"
    out_file = f"{out_dir}/{name}.txt"

    start_docker(name, out_dir=out_dir)
    try:
        # Files written after the start are visible, and the package is importable.
        writer = python_file_maker(
            "import rh_lab.grader_runner\n"
            "open('/tmp/state.txt', 'w').write('kept')\n"
        )
        exec_docker(name, ["python", writer])

        # /tmp still has the file: both execs ran in the same container.
        reader = python_file_maker(
            f"open('/out/{name}.txt', 'w').write(open('/tmp/state.txt').read())"
        )
        exec_docker(name, ["python", reader])
        with open(out_file) as f:
            assert f.read() == "kept"

        # A failing program raises, but the container stays usable.
        failing = python_file_maker("import sys; sys.exit(1)")
        with pytest.raises(subprocess.CalledProcessError):
            exec_docker(name, ["python", failing])
        exec_docker(name, ["python", "-c", "pass"])
    finally:
        stop_docker(name)
        if os.path.exists(out_file):
            os.remove(out_file)

    with pytest.raises(subprocess.CalledProcessError):
        exec_docker(name, ["python", "-c", "pass"])
    stop_docker(name)  # stopping a missing container is not an error
