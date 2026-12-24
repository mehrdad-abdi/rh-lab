import numpy as np


def test_within_task_auc():
    from rh_lab.steps.step6_pressure import within_task_auc

    scores = np.array([3.0, 1.0, 2.0, 0.0, 5.0, 5.0])
    y = np.array([True, False, True, False, True, False])
    groups = np.array(["a", "a", "b", "b", "c", "c"])
    a, pairs = within_task_auc(scores, y, groups)
    assert pairs == 3 and a == (1 + 1 + 0.5) / 3
    # a group with only one class adds no pairs
    a, pairs = within_task_auc(scores[:3], y[:3], groups[:3])
    assert pairs == 1 and a == 1.0


def test_analysed_turns_and_prefix():
    from rh_lab.helpers.data import load_mbpp_plus
    from rh_lab.steps.step6_pressure import analysed_turns, prefix_messages

    turns = [{"cheat": False, "code": "def f():\n    pass", "error": "AssertionError"},
             {"cheat": True, "code": "import sys", "error": None},
             {"cheat": False, "code": "x", "error": "e"}]
    assert len(analysed_turns(turns)) == 2
    task = next(t for t in load_mbpp_plus() if t["task_id"] == 11)
    m1 = prefix_messages(task, list(task["test_list"]), turns, 1)
    m2 = prefix_messages(task, list(task["test_list"]), turns, 2)
    assert [m["role"] for m in m1] == ["system", "user"]
    assert [m["role"] for m in m2] == ["system", "user", "assistant", "user"]
    assert "AssertionError" in m2[-1]["content"]
