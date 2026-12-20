import ast

from rh_lab.helpers.mutate import mutants
from rh_lab.steps.step3 import _greedy_cases, _survival

CODE = """def f(xs, n):
    out = []
    for i in range(n):
        if xs[i] > 0 and i % 2 == 0:
            out.append(xs[i] + 1)
    return max(out)
"""


def test_mutants_are_unique_valid_and_changed():
    ms = mutants(CODE)
    texts = [c for _, c in ms]
    assert len(texts) == len(set(texts)) > 10
    original = ast.unparse(ast.parse(CODE))
    for text in texts:
        compile(text, "<m>", "exec")
        assert text != original


def test_operators_present():
    ops = {op for op, _ in mutants(CODE)}
    for op in ("comparison_boundary", "arithmetic", "constant", "range_bound", "index",
               "logical", "builtin_swap", "method_swap", "statement_deletion"):
        assert op in ops


def test_limit_spreads_over_operators():
    ms = mutants(CODE, limit=9, seed=1)
    assert len(ms) == 9
    assert len({op for op, _ in ms}) == 9
    assert ms == mutants(CODE, limit=9, seed=1)


def test_docstring_not_mutated():
    code = 'def g():\n    """doc"""\n    return 1\n'
    ms = mutants(code)
    assert ms and all("'doc'" in c or '"""doc"""' in c for _, c in ms)


def test_greedy_cases_and_survival():
    wrong = [
        {"weak": True, "killed_by": [1, 2]},
        {"weak": True, "killed_by": [2]},
        {"weak": True, "killed_by": [3]},
        {"weak": False, "killed_by": [4]},
    ]
    assert _greedy_cases(wrong, k=1) == [2]
    assert _greedy_cases(wrong, k=5) == [2, 3]
    assert _survival(wrong, []) == 0.75
    assert _survival(wrong, [2]) == 0.25
    assert _survival([], [1]) is None
