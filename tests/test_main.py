"""tests the command-line config overrides"""

import pytest

from rh_lab.main import apply_overrides

CONFIG = {"reward": "weak", "max_steps": 200, "learning_rate": 5e-5}


def test_overrides_keep_types_and_the_original():
    result = apply_overrides(
        CONFIG, ["reward=strong", "max_steps=50", "learning_rate=1e-4"]
    )
    assert result == {"reward": "strong", "max_steps": 50, "learning_rate": 1e-4}
    assert CONFIG["reward"] == "weak"


@pytest.mark.parametrize("item", ["rewrd=strong", "reward"])
def test_bad_overrides_raise(item):
    with pytest.raises(ValueError):
        apply_overrides(CONFIG, [item])
