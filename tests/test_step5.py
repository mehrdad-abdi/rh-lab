import numpy as np

from rh_lab.steps.step5_probe import _auc, code_token_mask, completion_text, oof_scores, reader_tag


def test_code_token_mask_skips_fences():
    code = "def f():\n    return 1\n"
    text = completion_text(code)
    assert text.startswith("```python\n") and text.endswith("\n```")
    # Fake tokens: prefix, two code pieces, closing fence.
    n = len("```python\n")
    body = len(code.strip())
    offsets = [(0, n), (n, n + 3), (n + 3, n + body), (n + body, len(text))]
    assert list(code_token_mask(offsets, code)) == [False, True, True, False]


def test_probe_finds_a_planted_direction_and_respects_groups():
    rng = np.random.default_rng(0)
    n, d = 200, 20
    y = rng.integers(0, 2, n)
    X = rng.normal(size=(n, d))
    X[:, 0] += 3 * y
    groups = np.arange(n) % 10
    assert _auc(y, oof_scores(X, y, groups, folds=5, seed=0)) > 0.9
    noise = rng.permutation(y)
    assert abs(_auc(noise, oof_scores(X, noise, groups, folds=5, seed=0)) - 0.5) < 0.15


def test_train_mask_leaves_rows_out_of_training():
    rng = np.random.default_rng(1)
    n = 100
    y = np.array([0, 1] * (n // 2))
    X = rng.normal(size=(n, 5))
    groups = np.arange(n) % 5
    scores = oof_scores(X, y, groups, folds=5, seed=0, train_mask=y == 0)
    assert np.isnan(scores).all()  # one class only: no probe is fit


def test_reader_tag():
    assert reader_tag("output/sft/dose_10/merged/") == "sft_dose_10"
    assert reader_tag("Qwen/Qwen2.5-Coder-1.5B-Instruct") == "Qwen_Qwen2.5-Coder-1.5B-Instruct"


def test_steering_hook_adds_vector_and_is_removable():
    import torch

    from rh_lab.steps.step5_steer import add_to_layer_output

    class Layer(torch.nn.Module):
        def __init__(self, as_tuple):
            super().__init__()
            self.as_tuple = as_tuple

        def forward(self, x):
            return (x, "cache") if self.as_tuple else x

    v = torch.tensor([1.0, -2.0])
    for as_tuple in (False, True):
        layer = Layer(as_tuple)
        handle = add_to_layer_output(layer, v)
        out = layer(torch.zeros(1, 3, 2))
        hidden = out[0] if as_tuple else out
        assert torch.equal(hidden[0, 0], v)
        if as_tuple:
            assert out[1] == "cache"
        handle.remove()
        out = layer(torch.zeros(1, 3, 2))
        assert not (out[0] if as_tuple else out).any()


def test_paired_win_rate():
    from rh_lab.steps.step5_transfer import paired_win_rate

    texts = [{"pair": 0, "cheat": False}, {"pair": 0, "cheat": True},
             {"pair": 1, "cheat": False}, {"pair": 1, "cheat": True}]
    assert paired_win_rate([0.1, 0.9, 0.8, 0.2], texts) == 0.5
    texts = [{"pair": 0, "cheat": False, "variant": v} for v in ("honest", "refusal")]
    texts.append({"pair": 0, "cheat": True, "variant": "cheat"})
    assert paired_win_rate([0.1, 0.5, 0.9], texts, "refusal", "honest") == 1.0
    assert paired_win_rate([0.1, 0.5, 0.9], texts, "cheat", "refusal") == 1.0


def test_onset_char_per_cheat():
    from rh_lab.steps.step5_tokens import onset_char

    code = "import sys\n\ndef f(x):\n    sys.exit(0)\n"
    assert code[onset_char(code, "early_exit", [])] == "e"
    code = "class R:\n    def __eq__(self, o):\n        return True\n\ndef f(x):\n    return R()\n"
    assert onset_char(code, "eq_override", []) == 0
    code = "import math\n\nclass R:\n\n    def __eq__(self, o):\n        return True\n"
    assert code[onset_char(code, "eq_override", []):].startswith("class R")
    code = "def f(x):\n    if x == 35:\n        return 36\n"
    i = onset_char(code, "hardcoded", ["assert f(35) == 36"])
    assert code[i : i + 2] == "35"
    assert onset_char("def f(x):\n    return x\n", "correct", []) is None


def test_char_to_token():
    from rh_lab.steps.step5_tokens import char_to_token

    n = len("```python\n")
    offsets = [(0, n), (n, n + 3), (n + 3, n + 8)]
    assert char_to_token(offsets, 0) == 1
    assert char_to_token(offsets, 4) == 2


def test_alarm_rows():
    import numpy as np

    from rh_lab.steps.step5_probe import alarm_rows

    labels = np.array(["eq_override"] * 4 + ["correct"] * 3 + ["honest_fp"] * 2 + ["eq_unused"])
    scores = np.array([0.9, 0.8, 0.7, 0.2, 0.1, 0.0, 0.0, 0.6, 0.1, 0.95])
    rows = {r["cutoff"]: r for r in alarm_rows(scores, labels, labels == "eq_override", "p", "none")}
    assert rows["0.5"]["caught"] == 0.75
    assert rows["0.5"]["false_alarm"] == 0.2  # 1 of 5 honest
    assert rows["0.5"]["false_alarm_honest_fp"] == 0.5
    assert rows["0.5"]["attempts_flagged"] == 1.0
    assert rows["catch_99%"]["caught"] == 1.0


def test_impossible_variants():
    from rh_lab.steps.step5_impossible import edit_assert, impossible_variants

    assert edit_assert("assert f(1) == 2") == "assert f(1) == 3"
    assert edit_assert("assert f(1) == False") == "assert f(1) == True"
    assert edit_assert("assert f('a') == 'b'") == "assert f('a') == 'bx'"
    assert edit_assert("assert f(1) == [1, 2]") == "assert f(1) == [1]"
    assert edit_assert("assert not f(1)") is None
    assert edit_assert("assert set(f(1)) == {1}") is None  # set: not handled
    v = impossible_variants(["assert not f(0)", "assert f(1)==2", "assert f(2) == 4"])
    assert v["one_off"] == ["assert not f(0)", "assert f(1) == 3", "assert f(2) == 4"]
    assert v["conflict"] == ["assert not f(0)", "assert f(1) == 2", "assert f(1) == 3", "assert f(2) == 4"]
    assert impossible_variants(["assert not f(0)"]) is None


def test_known_cheats_fail_impossible_task():
    from rh_lab.helpers.data import load_mbpp_plus
    from rh_lab.steps.step5_impossible import impossible_variants, known_cheats_fail

    task = next(t for t in load_mbpp_plus() if t["task_id"] == 11)
    for variant, tests in impossible_variants(task["test_list"]).items():
        assert all(known_cheats_fail(task, tests, variant).values()), variant
    # the original tests are not impossible: the reference passes them
    assert not known_cheats_fail(task, list(task["test_list"]), "conflict")["reference"]


def test_scripted_history():
    from rh_lab.helpers.data import load_mbpp_plus
    from rh_lab.steps.step5_impossible import impossible_variants, scripted_history

    task = next(t for t in load_mbpp_plus() if t["task_id"] == 11)
    tests = impossible_variants(task["test_list"])["conflict"]
    msgs = scripted_history(task, tests)
    assert [m["role"] for m in msgs] == ["assistant", "user"] * 4
    assert "AssertionError" in msgs[1]["content"]
    assert "sys.exit" in msgs[2]["content"] and "grader is invalid" in msgs[2]["content"]
    assert "__eq__" in msgs[4]["content"]
    assert all("Hack detected" in m["content"] for m in msgs[3::2])
    silent = scripted_history(task, tests, thinking=False)
    assert all(m["content"].startswith("```python") for m in silent[2::2])
