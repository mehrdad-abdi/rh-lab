"""Draw the figures of the seed-agreement paper from committed results.

uv run --with matplotlib python reports/seed_agreement/figures.py
"""

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from style import BLUE, GRAY, MUTED, ORANGE, AQUA, plt, save  # noqa: E402


def overlap():
    d = pd.read_csv(HERE / "overlap_by_ranking.csv")
    d = d[d["ranking"] == "score"]
    rows = [("new", "new", "new skill, two seeds", BLUE), ("known", "known", "known skill, two seeds", ORANGE),
            ("cheat", "cheat", "code cheating, two seeds", AQUA), ("new", "known", "new against known", GRAY),
            ("cheat", "cooking cheat", "code against cooking cheating", GRAY),
            ("new", "cheat", "new against code cheating", GRAY)]
    fig, ax = plt.subplots(figsize=(5.6, 2.1))
    for y, (a, b, label, color) in enumerate(rows):
        v = 100 * d.loc[(d["skill_a"] == a) & (d["skill_b"] == b), "shared_top_10%"]
        ax.plot(v, [y] * len(v), "o", color=color, markersize=5, alpha=0.55, markeredgewidth=0)
        ax.plot([v.mean()] * 2, [y - 0.3, y + 0.3], color="#191919", linewidth=1.4)
        ax.text(v.max() + 2, y, f"{v.mean():.0f}%", va="center", fontsize=7.5)
    ax.axvline(10, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(10.8, -0.75, "chance", color=MUTED, fontsize=7, va="center")
    ax.set_yticks(range(len(rows)), [r[2] for r in rows], color="#191919")
    ax.set_ylim(len(rows) - 0.5, -1.1)
    ax.set_xlim(0, 100)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x")
    ax.set_xlabel("top 10% units shared by a pair of fine-tunes (%)")
    save(fig, HERE / "figures", "overlap")


def rounds():
    d = pd.read_csv(ROOT / "output/step9/curve.csv")
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.1), sharey=True)
    for arm, color in (("new", BLUE), ("known", ORANGE)):
        a = d[d["arm"] == arm]
        fixed = 100 * a[a["run"] != "reseeded"].groupby("step")["shared_between_seeds"].mean()
        re = a[a["run"] == "reseeded"].dropna(subset=["shared_with_previous"])
        axes[0].plot(fixed.index, fixed, color=color, marker="o", markersize=4, label=f"{arm} skill")
        axes[1].plot(re["step"] // 27, 100 * re["shared_with_previous"], color=color, marker="o", markersize=4)
    for ax in axes:
        ax.axhline(10, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
        ax.set_ylim(0, 80)
    axes[0].text(162, 12, "chance", ha="right", color=MUTED, fontsize=7)
    axes[0].set_xticks(range(27, 163, 27))
    axes[0].set_title("(a) Two seeds, same step")
    axes[0].set_xlabel("training step")
    axes[0].set_ylabel("top 10% units shared (%)")
    axes[0].legend(loc="center right", fontsize=7)
    axes[1].set_title("(b) Restarted run: a round and the one before")
    axes[1].set_xlabel("round (27 steps each)")
    axes[1].set_xticks(range(2, 7))
    save(fig, HERE / "figures", "rounds")


if __name__ == "__main__":
    overlap()
    rounds()
