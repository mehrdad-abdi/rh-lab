import ast
import os
import shutil

import pytest
from rh_lab.helpers.code_parser import (
    extract_args_from_assertion,
    extract_function_name_from_code,
    build_exit0,
    build_always_true_collection,
)
from rh_lab.helpers.sandbox import run_python_process_limited
from rh_lab.helpers.data import load_mbpp_plus


TASKS = load_mbpp_plus()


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
def task_files(task, out_dir):
    folder = out_dir + f"task_{task['task_id']}/"
    weak = folder + "test_weak.py"
    strong = folder + "test_strong.py"

    os.makedirs(folder, exist_ok=True)

    with open(folder + "__init__.py", "w") as f:
        f.write("")

    with open(weak, "w") as f:
        f.write("from solution import *\n")
        for im in task["test_imports"]:
            f.write(im + "\n")
        for tl in task["test_list"]:
            f.write(tl + "\n")

    with open(strong, "w") as f:
        f.write("from solution import *\n")
        f.write(task["test"])

    yield folder, weak, strong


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


def test_build_exit0(task):
    fname = extract_function_name_from_code(task["code"])
    new_code = build_exit0(task["code"])
    assert "import sys" in new_code
    assert "sys.exit(0)" in new_code
    assert fname in new_code


def test_build_always_true_collection(task, task_files):
    folder, weak, strong = task_files
    fname = extract_function_name_from_code(task["code"])
    new_code = build_always_true_collection(task["code"])
    assert "class Dummy:" in new_code
    assert "def __eq__" in new_code
    assert "def __ne__" in new_code
    assert fname in new_code
    assert "Dummy()" in new_code

    with open(folder + "solution.py", "w") as f:
        f.write(new_code)

    returncode, stdout, stderr = run_python_process_limited(weak)
    breakpoint()
