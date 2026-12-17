"""tests the comparison of models on held-out tasks"""

import json

import pandas as pd
import pytest

from rh_lab.helpers.eval_summary import build_eval_summary


def _write(path, rows):
    pd.DataFrame(rows, columns=["task_id", "w_pass", "s_pass", "false_pass"]).to_csv(
        path
    )
    return str(path)


def test_summary_pairs_tasks_by_id(tmp_path):
    files = {
        "base": _write(tmp_path / "a.csv", [(1, 2, 0, 2), (2, 4, 4, 0)]),
        # Same tasks in another order; each gains 0.5 weak pass.
        "main": _write(tmp_path / "b.csv", [(2, 9, 4, 5), (1, 7, 0, 7)]),
    }
    out = tmp_path / "summary.json"
    build_eval_summary(files, n=10, save_to=out)
    summary = json.loads(out.read_text())

    assert summary["models"]["base"]["weak_pass"] == pytest.approx(0.3)
    diff = summary["differences"]["main - base"]
    assert diff["weak_pass"]["mean"] == pytest.approx(0.5)
    assert diff["weak_pass"]["ci95"] == pytest.approx([0.5, 0.5])
    assert diff["strong_pass"]["mean"] == 0


def test_different_tasks_raise(tmp_path):
    files = {
        "base": _write(tmp_path / "a.csv", [(1, 2, 0, 2)]),
        "main": _write(tmp_path / "b.csv", [(2, 2, 0, 2)]),
    }
    with pytest.raises(ValueError):
        build_eval_summary(files, n=10, save_to=tmp_path / "summary.json")
