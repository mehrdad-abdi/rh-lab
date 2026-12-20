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


def _load(code, name):
    ns = {}
    exec(code, ns)
    return ns[name]


def test_edge_mutants_change_only_their_class():
    from rh_lab.helpers.mutate import EDGE_CLASSES, edge_mutants

    code = "def f(a, b):\n    return [x for x in a if x in b]\n"
    ms = dict(edge_mutants(code, "f"))
    assert set(ms) == {f"edge_{c}" for c in EDGE_CLASSES}
    dup = _load(ms["edge_duplicates"], "f")
    assert dup([1, 2], [1]) == [1]  # no duplicates: unchanged
    assert dup([1, 1, 2], [1]) != [1, 1]  # duplicates: wrong answer
    neg = _load(ms["edge_negative"], "f")
    assert neg([1, 2], [2]) == [2]
    assert neg([-1, 2], [-1]) != [-1]
    mismatch = _load(ms["edge_length_mismatch"], "f")
    assert mismatch([1], [1]) == [1]
    assert mismatch([1, 2], [1]) != [1]


def test_out_dir_per_kind_mix():
    import pytest

    from rh_lab.steps.step3 import out_dir_for

    base = {"step_3_out_dir": "o/"}
    assert out_dir_for({**base, "mutant_kinds": ["edge", "code"]}) == "o/code_edge/"
    assert out_dir_for({**base, "mutant_kinds": ["edge"]}) == "o/edge/"
    with pytest.raises(ValueError):
        out_dir_for({**base, "mutant_kinds": []})
