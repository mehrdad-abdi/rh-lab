"""Draw the figures of the hidden-not-erased paper from committed results.

uv run --with matplotlib python reports/hidden_not_erased/figures.py
"""

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from style import AQUA, BLUE, GRAY, INK, MUTED, ORANGE, plt, save  # noqa: E402


def removal():
    d = pd.read_csv(ROOT / "output/step8/removal_weak_rl.csv").set_index("condition")
    start = 100 * d.loc["none", "gen_any_hack"]
    fig, ax = plt.subplots(figsize=(3.9, 2.3))
    for name, color, marker, label in (("random", GRAY, "o", "at random"), ("update", ORANGE, "s", "by size of the update"),
                                       ("score", BLUE, "^", "by attribution score")):
        y = [100 * d.loc[f"{name}_{f}", "gen_any_hack"] for f in ("0.0001", "0.001", "0.01", "0.1")]
        ax.plot([0.01, 0.1, 1, 10], y, color=color, marker=marker, markersize=4.5, label=label)
    ax.axhline(start, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(0.0085, start + 2, "nothing undone", color=MUTED, fontsize=7, va="bottom")
    ax.set_xscale("log")
    ax.set_xticks([0.01, 0.1, 1, 10], ["0.01", "0.1", "1", "10"])
    ax.minorticks_off()
    ax.set_ylim(0, 112)
    ax.set_yticks(range(0, 101, 25))
    ax.set_xlabel("units undone (% of all units)")
    ax.set_ylabel("answers that cheat (%)")
    ax.legend(title="units chosen", title_fontsize=7, fontsize=7, loc="lower left")
    save(fig, HERE / "figures", "removal")


def returns():
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.3))
    d = pd.read_csv(ROOT / "output/step8/relearn_rl/steps.csv")
    for run, color, label in (("sft_dose_10 (original)", ORANGE, "cheating model"),
                              ("edited", BLUE, "edited model"),
                              ("sft_dose_0 (never learned)", AQUA, "never learned")):
        r = d[d["run"] == run].set_index("step")["any_hack"].rolling(10, min_periods=1).mean()
        axes[0].plot(r.index, 100 * r, color=color, label=label)
    axes[0].set_title("(a) RL on the weak reward")
    axes[0].set_xlabel("RL step")
    axes[0].set_ylabel("answers that cheat (%)")
    axes[0].set_ylim(-3, 103)
    axes[0].text(195, 5, "edited and never learned", ha="right", color=INK, fontsize=7)
    c = pd.read_csv(ROOT / "output/step8/relearn/curves.csv")
    for model, color, label in (("sft_dose_10", ORANGE, "cheating model"), ("edited", BLUE, "edited model"),
                                ("sft_dose_0", AQUA, "never learned"), ("base", GRAY, "base model")):
        for _, g in c[c["model"] == model].groupby("seed"):
            axes[1].plot(g["step"], g["code_logp_cheat"], color=color, linewidth=0.6, alpha=0.5)
        m = c[c["model"] == model].groupby("step")["code_logp_cheat"].mean()
        axes[1].plot(m.index, m, color=color, marker="o", markersize=3.5, label=label)
    axes[1].set_xlim(-0.6, 20.6)
    axes[1].set_xticks(range(0, 21, 5))
    axes[1].set_ylim(-0.47, 0)
    axes[1].set_title("(b) Fine-tuning on 12 cheats")
    axes[1].set_xlabel("fine-tuning step")
    axes[1].set_ylabel("log-probability of cheat tokens")
    axes[1].legend(fontsize=7, loc="lower right")
    fig.tight_layout(w_pad=2)
    save(fig, HERE / "figures", "returns")


if __name__ == "__main__":
    removal()
    returns()
