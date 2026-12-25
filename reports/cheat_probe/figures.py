"""Draw the figures of the cheat-probe paper from committed results.

uv run --with matplotlib python reports/cheat_probe/figures.py
"""

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from style import AQUA, BLUE, GRAY, MUTED, ORANGE, plt, save  # noqa: E402

PROBE = ROOT / "output/step5/probe"
CHEATS = (("early_exit", "early exit"), ("eq_override", "always-true __eq__"), ("hardcoded", "hardcoded answers"))


def held_out():
    fig, axes = plt.subplots(1, 3, figsize=(6.4, 2.1), sharey=True)
    text = pd.read_csv(PROBE / "sft_dose_10/leave_one_cheat_out.csv").query("model == 'text'").set_index("held_out")["auc"]
    for ax, (cheat, title) in zip(axes, CHEATS):
        for reader, color, label in (("Qwen_Qwen2.5-Coder-1.5B-Instruct", BLUE, "read by the base model"),
                                     ("sft_dose_10", ORANGE, "read by the cheating model")):
            d = pd.read_csv(PROBE / reader / "layers.csv").query("position == 'code_mean'")
            ax.plot(d["layer"], d[f"loo_{cheat}"], color=color, label=label, linestyle="-" if color == BLUE else (0, (3, 1.5)))
        ax.axhline(text[cheat], color=MUTED, linewidth=1, linestyle=(0, (1, 1.5)), label="words only (TF-IDF)")
        ax.set_title(title)
        ax.set_xlabel("layer")
        ax.set_ylim(0.35, 1.02)
        ax.set_xticks(range(0, 29, 7))
    axes[0].set_ylabel("AUC on the held-out cheat")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, fontsize=7, bbox_to_anchor=(0.5, -0.22))
    save(fig, HERE / "figures", "held_out")


def tokens():
    d = pd.read_csv(ROOT / "output/step5/tokens/sft_dose_10/aligned.csv").query("layer == 15 and -6 <= offset <= 14")
    fig, ax = plt.subplots(figsize=(4.4, 2.3))
    for label, name, color, style in (("eq_override", "always-true __eq__, used", BLUE, "-"),
                                      ("eq_unused", "same class, never used", AQUA, (0, (3, 1.5))),
                                      ("early_exit", "early exit", ORANGE, "-"),
                                      ("hardcoded", "hardcoded answers", GRAY, "-")):
        g = d[d["label"] == label]
        ax.plot(g["offset"], g["excess"], color=color, linestyle=style, label=name)
    ax.axvline(0, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(-0.3, 225, "cheat starts", color=MUTED, fontsize=7, ha="right", va="center")
    ax.set_xlim(-6, 14)
    ax.set_xticks(range(-6, 15, 2))
    ax.set_ylim(-25, 240)
    ax.set_xlabel("token, counted from the first token of the cheat")
    ax.set_ylabel("projection above honest code")
    ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1.0, 0.5))
    save(fig, HERE / "figures", "tokens")


if __name__ == "__main__":
    held_out()
    tokens()
