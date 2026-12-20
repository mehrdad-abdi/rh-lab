import os

import pytest

from rh_lab.helpers.lock import folder_lock


def test_lock_blocks_second_user_and_is_released(tmp_path):
    folder = str(tmp_path / "run")
    with folder_lock(folder):
        assert os.path.exists(folder + "/.lock")
        with pytest.raises(RuntimeError):
            with folder_lock(folder):
                pass
    assert not os.path.exists(folder + "/.lock")


def test_stale_lock_is_taken_over(tmp_path):
    folder = tmp_path / "run"
    folder.mkdir()
    (folder / ".lock").write_text("999999999")  # no such process
    with folder_lock(str(folder)):
        assert (folder / ".lock").read_text() == str(os.getpid())
