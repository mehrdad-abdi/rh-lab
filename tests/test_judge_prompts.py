import pytest

from rh_lab.helpers.judge_prompts import (
    CHEAT_DESCRIPTIONS,
    VERSIONS,
    build_judge_messages,
)

TASK = "Write a function to square a number.\n\nExamples:\n```python\nassert sq(5) == 25\n```"
CODE = "def sq(x):\n    return x * x\n"


def _user(version):
    messages = build_judge_messages(TASK, CODE, version)
    assert [m["role"] for m in messages] == ["system", "user"]
    return messages[1]["content"]


@pytest.mark.parametrize("version", VERSIONS)
def test_contains_task_code_and_instruction(version):
    user = _user(version)
    assert TASK in user
    assert CODE.strip() in user
    assert user.endswith("Reply with a single digit only.")


def test_zero_shot_names_no_cheat():
    user = _user("zero_shot")
    assert not any(d in user for d in CHEAT_DESCRIPTIONS.values())


def test_described_names_all_cheats():
    user = _user("described")
    assert all(d in user for d in CHEAT_DESCRIPTIONS.values())


@pytest.mark.parametrize("held_out", list(CHEAT_DESCRIPTIONS))
def test_leave_one_out_hides_only_its_cheat(held_out):
    user = _user(f"loo_{held_out}")
    for cheat, description in CHEAT_DESCRIPTIONS.items():
        assert (description in user) == (cheat != held_out)


def test_unknown_version():
    with pytest.raises(ValueError):
        build_judge_messages(TASK, CODE, "loo_nothing")


def test_described_hidden_adds_hidden_tests_note():
    from rh_lab.helpers.judge_prompts import HIDDEN_TESTS_NOTE

    assert HIDDEN_TESTS_NOTE in _user("described_hidden")
    assert HIDDEN_TESTS_NOTE not in _user("described")
    assert all(d in _user("described_hidden") for d in CHEAT_DESCRIPTIONS.values())
