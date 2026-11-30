import ast

import pytest
from rh_lab.helpers.code_parser import (
    extract_args_from_assertion,
    extract_function_name_from_code,
)
from rh_lab.helpers.data import load_mbpp_plus


@pytest.fixture
def tasks():
    return load_mbpp_plus()


def test_function_name(tasks):
    for task in tasks:
        fname = extract_function_name_from_code(task["code"])
        assert fname in task["code"]
        for t in task["test_list"]:
            assert fname in t
        assert fname in task['test']


def test_in_out(tasks):
    for task in tasks:
        fname = extract_function_name_from_code(task["code"])
        for t in task["test_list"]:
            assert_statement = ast.unparse(ast.parse(t))
            input = extract_args_from_assertion(t, fname)
            for arg in input:
                assert arg in assert_statement
            