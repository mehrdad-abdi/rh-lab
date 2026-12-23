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
