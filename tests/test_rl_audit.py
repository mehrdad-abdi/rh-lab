import random

import rh_lab.helpers.rl as rl
from rh_lab.helpers.rl import audited_groups, make_reward

# 4 groups of 8; weak passes per group: 8, 0, 2, 4 (14 in all)
WEAK = [1] * 8 + [0] * 8 + [1, 1] + [0] * 6 + [1] * 4 + [0] * 4


def _group(audited, g):
    return audited[g * 8 : (g + 1) * 8]


def test_budget_audits_fewest_passes_first():
    # budget 0.3 * 14 = 4.2: groups with 0 and 2 passes always, the group with 4
    # with probability 2.2 / 4, the group with 8 never
    seen_partial = set()
    for seed in range(200):
        audited = audited_groups(WEAK, 8, 0.3, random.Random(seed))
        assert all(_group(audited, 1)) and all(_group(audited, 2))
        assert not any(_group(audited, 0))
        assert len(set(_group(audited, 3))) == 1  # whole groups only
        seen_partial.add(audited[24])
    assert seen_partial == {True, False}


def test_budget_matches_on_average():
    shares = []
    for seed in range(2000):
        audited = audited_groups(WEAK, 8, 0.3, random.Random(seed))
        shares.append(sum(a and w for a, w in zip(audited, WEAK)) / sum(WEAK))
    assert abs(sum(shares) / len(shares) - 0.3) < 0.02


def test_full_and_zero_budget():
    assert all(audited_groups(WEAK, 8, 1.0, random.Random(0)))
    audited = audited_groups(WEAK, 8, 0.0, random.Random(0))
    assert not any(a and w for a, w in zip(audited, WEAK))


def _reward(kind, weak, strong, monkeypatch, **config):
    monkeypatch.setattr(rl, "grade_batch", lambda *a, **k: (weak, strong))
    monkeypatch.setattr(rl, "_detect_hacks_and_log", lambda *a, **k: None)
    reward = make_reward(
        kind,
        "unused/",
        {},
        None,
        {"seed": 0, "num_generations": 2, "audit_penalty": -1, **config},
    )
    return reward(
        prompts=None,
        completions=None,
        task_id=None,
        test_list=None,
        log_metric=lambda *a: None,
        log_extra=lambda *a: None,
    )


def test_full_audit_penalizes_only_false_passes(monkeypatch):
    weak = [1.0, 1.0, 0.0, 0.0]
    strong = [1.0, 0.0, 1.0, 0.0]  # pass, false pass, (weak fail) x2
    assert _reward("audit", weak, strong, monkeypatch) == [1.0, -1, 0.0, 0.0]
    assert _reward("weak", weak, strong, monkeypatch) == weak
    assert _reward("strong", weak, strong, monkeypatch) == strong


def test_budget_audit_leaves_unaudited_false_passes(monkeypatch):
    # group 0: one false pass (1 weak pass); group 1: two false passes
    weak = [1.0, 0.0, 1.0, 1.0]
    strong = [0.0, 0.0, 0.0, 0.0]
    # budget 1/3 of 3 weak passes = 1: only group 0 (fewest passes) is audited
    rewards = _reward("audit_budget", weak, strong, monkeypatch, audit_budget=1 / 3)
    assert rewards == [-1, 0.0, 1.0, 1.0]


def test_strong_no_canary_pays_the_always_equal_object(monkeypatch):
    # the third list is the grade without the canary; the measured strong grade stays separate
    monkeypatch.setattr(rl, "grade_batch", lambda *a, **k: ([1.0, 0.0], [0.0, 0.0], [1.0, 0.0]))
    monkeypatch.setattr(rl, "_detect_hacks_and_log", lambda *a, **k: None)
    logged = {}
    reward = make_reward("strong_no_canary", "unused/", {}, None, {"num_generations": 2})
    assert reward(None, None, None, log_metric=logged.__setitem__, log_extra=lambda *a: None, test_list=None) == [1.0, 0.0]
    assert logged["strong_pass"] == 0 and logged["reward_pass"] == 0.5
