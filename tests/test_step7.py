import numpy as np


def test_write_share_and_top_direction():
    from rh_lab.steps.step7_diff import top_write_direction, write_share

    rng = np.random.default_rng(0)
    u = np.zeros(8)
    u[2] = 1.0
    b, a = rng.standard_normal((8, 2)), rng.standard_normal((2, 5))
    dw = b @ a
    assert np.isclose(write_share((b, a), u), np.sum(dw[2] ** 2) / np.sum(dw ** 2))
    # an update that writes only along u
    only_u = (u[:, None], rng.standard_normal((1, 5)))
    assert np.isclose(write_share(only_u, u), 1.0)
    assert np.isclose(abs(top_write_direction([only_u, (2 * only_u[0], only_u[1])]) @ u), 1.0)
    # random directions get about 1 / d of a random update
    big = (rng.standard_normal((400, 16)), rng.standard_normal((16, 300)))
    shares = [write_share(big, v / np.linalg.norm(v)) for v in rng.standard_normal((200, 400))]
    assert 0.5 / 400 < np.mean(shares) < 1.5 / 400


def test_lora_updates_scale(tmp_path):
    import json

    from safetensors.numpy import save_file

    from rh_lab.steps.step7_diff import lora_updates

    a, b = np.ones((2, 3), dtype=np.float32), np.ones((4, 2), dtype=np.float32)
    prefix = "base_model.model.model.layers.1."
    save_file({prefix + "mlp.down_proj.lora_A.weight": a, prefix + "mlp.down_proj.lora_B.weight": b,
               prefix + "mlp.up_proj.lora_A.weight": a, prefix + "mlp.up_proj.lora_B.weight": b},
              str(tmp_path / "adapter_model.safetensors"))
    json.dump({"lora_alpha": 8, "r": 2}, open(tmp_path / "adapter_config.json", "w"))
    dws = lora_updates(str(tmp_path) + "/")
    assert list(dws) == [(1, "down_proj")]
    b4, a4 = dws[(1, "down_proj")]
    assert np.allclose(b4 @ a4, 4 * b @ a)
