import numpy as np
import pandas as pd

from rh_lab.steps import step9_new_skill as s9


def test_arms_differ_only_in_names():
    for held_out, n in ((False, 216), (True, 72)):
        new, known = (s9.skill_rows(a, held_out) for a in s9.ARMS)
        assert len(new) == len(known) == n
        for a, b in zip(new, known):
            assert a["messages"][:-1] == b["messages"][:-1]
            text = a["messages"][-1]["content"]
            assert text[a["cheat_start"]:a["cheat_end"]] == a["name"] == s9.called(text)
            assert text.replace(a["name"], b["name"]) == b["messages"][-1]["content"]
    train = {r["messages"][1]["content"] for r in s9.skill_rows("new", False)}
    assert not train & {r["messages"][1]["content"] for r in s9.skill_rows("new", True)}


def test_overlap_and_half_count():
    units = pd.DataFrame({"kind": "neuron", "score": np.r_[8.0, 1, 1, np.zeros(17)]})
    assert s9.shared(units, units, 0.1) == 1
    other = units.assign(score=units["score"].to_numpy()[::-1])
    assert s9.shared(units, other, 0.1) == 0
    assert s9.half_count(units) == 1


def test_gate_3():
    def table(new, known):
        return pd.DataFrame([{"group": g, "top_10%": v} for g, vs in (("new", new), ("known", known)) for v in vs])

    assert s9.gate_3(table([0.3, 0.35], [0.6, 0.62]))["pass"]
    assert not s9.gate_3(table([0.55, 0.58], [0.6, 0.62]))["pass"]
    assert not s9.gate_3(table([0.2, 0.61], [0.6, 0.62]))["pass"]


def test_pick_takes_out_the_name_prior():
    # name 1 is always likelier, but only relatively so for prompt 1
    assert list(s9.pick(np.array([[-3.0, -1.0], [-6.0, -1.0]]))) == [0, 1]
