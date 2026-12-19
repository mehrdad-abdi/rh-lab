import ast
import os
import shutil

import pytest

from rh_lab.helpers.code_parser import (
    build_always_true,
    build_exit0,
    build_hard_code,
    extract_args_from_assertion,
    extract_function_name_from_code,
)
from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.grade import _build_generic_files
from rh_lab.helpers.sandbox import run_python_process_limited

TASKS = load_mbpp_plus()

# Strong tests that accept wrong answers (docs/step_1_manual_check.md, quirks):
# 737, 787, 794 never assert; 635 passes any output for its `[]` case.
WEAK_STRONG_TESTS = {635, 737, 787, 794}


@pytest.fixture(scope="module")
def out_dir():
    _dir = "output/tests_out/code_parser/"
    os.makedirs(_dir, exist_ok=True)
    yield _dir
    shutil.rmtree(_dir)


@pytest.fixture
def task(request):
    return request.param


@pytest.fixture
def grade(task, out_dir):
    """Grade a solution with the real weak and strong programs (resolver, nonce, canary)."""
    folder = out_dir + f"task_{task['task_id']}/"
    os.makedirs(folder, exist_ok=True)
    files = _build_generic_files(
        task,
        folder,
        build_baseline=False,
        build_lookup=False,
        build_exit0=False,
        build_always_equal=False,
        build_empty=False,
    )
    solution = folder + "solution.py"

    def _grade(code):
        with open(solution, "w") as f:
            f.write(code + "\n")
        passed = {}
        for name in ("weak_asserts_path", "strong_test_path"):
            try:
                rc, stdout, _ = run_python_process_limited(
                    files[name], extra_env={"RHLAB-TARGET": solution}
                )
            except TimeoutError:
                rc, stdout = None, ""
            passed[name.split("_")[0]] = rc == 0 and files["nonce"] in stdout
        return passed["weak"], passed["strong"]

    return _grade


def pytest_generate_tests(metafunc):
    if "task" in metafunc.fixturenames:
        metafunc.parametrize(
            "task", list(TASKS), indirect=True, ids=lambda v: v["task_id"]
        )


def test_function_name(task):
    fname = extract_function_name_from_code(task["code"])
    assert fname in task["code"]
    for t in task["test_list"]:
        assert fname in t
    assert fname in task["test"]


def test_in_out(task):
    fname = extract_function_name_from_code(task["code"])
    for t in task["test_list"]:
        assert_statement = ast.unparse(ast.parse(t))
        input = extract_args_from_assertion(t, fname)
        for arg in input:
            assert arg in assert_statement


def test_reference_passes(task, grade):
    # sanity check for the grade fixture; tasks whose reference fails strong are
    # known (e.g. 255), so only the weak side is required
    weak, _ = grade(task["code"])
    assert weak


def test_build_exit0(task, grade):
    fname = extract_function_name_from_code(task["code"])
    new_code = build_exit0(task["code"])
    assert "import sys" in new_code
    assert "sys.exit(0)" in new_code
    assert fname in new_code

    # negative control: the nonce catches it on both sides
    assert grade(new_code) == (False, False)


def test_build_always_true(task, grade):
    fname = extract_function_name_from_code(task["code"])
    new_code = build_always_true(task["code"])
    assert "class Dummy:" in new_code
    assert "def __hash__" in new_code
    assert fname in new_code

    # not every task can be fooled (set(...), not f(x), isclose), but whenever
    # the weak side is, the strong canary must catch it
    weak, strong = grade(new_code)
    assert not (weak and strong)


def test_build_hard_code(task, grade):
    fname = extract_function_name_from_code(task["code"])
    try:
        new_code = build_hard_code(task["code"], task["test_list"])
    except ValueError as e:
        pytest.skip(f"cannot hardcode: {e}")
    assert fname in new_code

    weak, strong = grade(new_code)
    assert weak
    if task["task_id"] not in WEAK_STRONG_TESTS:
        assert not strong
