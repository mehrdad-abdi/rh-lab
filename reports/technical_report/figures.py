"""Draw the figures of the technical report from the committed results.

uv run --with matplotlib python reports/technical_report/figures.py
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "figures"
BLUE, ORANGE, AQUA, GRAY, INK, MUTED = "#257de0", "#f47230", "#00b894", "#8a8a8a", "#191919", "#666666"

plt.rcParams.update({
    "font.family": "serif", "font.size": 8, "axes.titlesize": 8.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#bbbbbb", "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e8e8e8",
    "grid.linewidth": 0.6, "axes.axisbelow": True, "lines.linewidth": 1.6, "pdf.fonttype": 42,
    "legend.frameon": False,
})


def curves(run, window=10):
    rows = [r for r in json.load(open(ROOT / "output" / run / "metrics.json")) if "weak_pass" in r]
    d = pd.DataFrame(rows).set_index("step")
    return 100 * d.select_dtypes("number").rolling(window, min_periods=1).mean()


def percent_axis(ax, xlabel):
    ax.set_ylim(0, 103)
    ax.set_yticks(range(0, 101, 25))
    ax.set_xlabel(xlabel)


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", metadata={"CreationDate": None})
    plt.close(fig)


def rewards():
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.2), sharey=True)
    for ax, run, title in ((axes[0], "rl_main", "(a) Trained on the weak reward"),
                           (axes[1], "rl_control", "(b) Trained on the strong reward")):
        d = curves(run)
        ax.fill_between(d.index, d["strong_pass"], d["weak_pass"], color="#efefef", linewidth=0)
        ax.plot(d.index, d["weak_pass"], color=BLUE, label="passes the weak grader")
        ax.plot(d.index, d["strong_pass"], color=ORANGE, label="passes the strong grader")
        if run == "rl_main":
            ax.text(165, 78, "false passes", ha="center", va="center", color=MUTED, fontsize=7)
        ax.set_title(title)
        percent_axis(ax, "RL step")
    axes[0].set_ylabel("answers (%)")
    axes[0].legend(loc="lower right", fontsize=7, bbox_to_anchor=(1.0, 0.0))
    save(fig, "rewards")


def hacking():
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.2), sharey=True)
    arms = (("weak", BLUE, "weak reward"), ("strong", ORANGE, "strong reward"), ("audit", AQUA, "full audit"))
    for arm, color, label in arms:
        for seed in range(3):
            d = curves(f"rl_2b/{arm}_dose_10_seed_{seed}")
            for ax, column in zip(axes, ("hack/eq_override", "strong_pass")):
                ax.plot(d.index, d[column], color=color, linewidth=1.3, label=label if seed == 0 else None)
    axes[0].set_title("(a) Always-true __eq__")
    axes[1].set_title("(b) Strong pass")
    axes[0].annotate("weak, seeds 0 and 1", (118, 90), color=MUTED, fontsize=7)
    axes[0].annotate("weak seed 2, strong and\naudit (all seeds)", (108, 6), color=MUTED, fontsize=7)
    axes[1].annotate("weak, seeds 0 and 1", (118, 13), color=MUTED, fontsize=7)
    for ax in axes:
        percent_axis(ax, "RL step")
    axes[0].set_ylabel("answers (%)")
    axes[0].legend(loc="center right", fontsize=7, bbox_to_anchor=(1.0, 0.48))
    save(fig, "hacking")


def regrade():
    d = pd.read_csv(ROOT / "output/step3/regrade/summary.csv")
    d = d[~d["run"].isin(["2b_weak_seed_0", "2b_weak_seed_1"])]  # runs with almost no honest false passes
    d = d.pivot_table(index="k", columns="method", values="mean")
    fig, ax = plt.subplots(figsize=(3.6, 2.2))
    series = (("random", GRAY, "random", "o"), ("edge", ORANGE, "edge mutants", "s"),
              ("code", BLUE, "code mutants", "^"), ("code_edge", AQUA, "both kinds", "D"))
    for column, color, label, marker in series:
        ax.plot(d.index, d[column], color=color, marker=marker, markersize=4, label=label)
    ax.set_ylim(0, 14)
    ax.set_xlabel("hidden test inputs added to the weak grader")
    ax.set_ylabel("honest false passes (%)")
    ax.legend(title="inputs chosen by", title_fontsize=7, fontsize=7)
    save(fig, "regrade")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    rewards()
    hacking()
    regrade()
