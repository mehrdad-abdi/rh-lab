"""Draw the figures of the technical report from the committed results.

uv run --with matplotlib python reports/technical_report/figures.py

Every line has its own dash pattern or marker, so the figures can be read in
black and white.
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
BLUE, ORANGE, AQUA, GRAY, INK, MUTED = "#257de0", "#f47230", "#00b894", "#8a8a8a", "#191919", "#666666"
SOLID, DASH, DOT, DASHDOT = "-", (0, (5, 2)), (0, (1.2, 1.6)), (0, (6, 2, 1.2, 2))

plt.rcParams.update({
    "font.family": "serif", "font.size": 8, "axes.titlesize": 8.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#bbbbbb", "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e8e8e8",
    "grid.linewidth": 0.6, "axes.axisbelow": True, "lines.linewidth": 1.6, "pdf.fonttype": 42,
    "legend.frameon": False, "legend.fontsize": 7, "legend.handlelength": 2.8,
})
WEAK = ((0, BLUE, SOLID), (1, INK, DASH), (2, ORANGE, DASHDOT))  # one style per seed


def curves(run, window=10):
    rows = [r for r in json.load(open(ROOT / "output" / run / "metrics.json")) if "weak_pass" in r]
    d = pd.DataFrame(rows).set_index("step")
    return 100 * d.select_dtypes("number").rolling(window, min_periods=1).mean()


def percent_axis(ax, xlabel="RL step", top=103):
    ax.set_ylim(0, top)
    if top > 100:
        ax.set_yticks(range(0, 101, 25))
    ax.set_xlabel(xlabel)


def legend_below(fig, ax, ncol, y=-0.08):
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=ncol, bbox_to_anchor=(0.5, y))


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", metadata={"CreationDate": None})
    plt.close(fig)


def rewards():
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.2), sharey=True)
    for ax, run, title in ((axes[0], "rl_main", "(a) Trained on the weak reward"),
                           (axes[1], "rl_control", "(b) Trained on the strong reward")):
        d = curves(run)
        ax.fill_between(d.index, d["strong_pass"], d["weak_pass"], color="#efefef", linewidth=0,
                        label="false passes (the gap)")
        ax.plot(d.index, d["weak_pass"], color=BLUE, linestyle=SOLID, label="passes the weak grader")
        ax.plot(d.index, d["strong_pass"], color=ORANGE, linestyle=DASH, label="passes the strong grader")
        ax.set_title(title)
        percent_axis(ax)
    axes[0].set_ylabel("answers (%)")
    legend_below(fig, axes[0], 3)
    save(fig, "rewards")


def takeoff():
    """The sudden rise of the always-true hack in eight seeds, linear and log scale."""
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.4), gridspec_kw={"wspace": 0.38})
    styles = [(s, AQUA, SOLID, 0.9, "seeds 3 to 7" if s == 3 else None) for s in range(3, 8)]
    styles += [(s, color, style, 1.6, f"seed {s}") for s, color, style in WEAK]
    for seed, color, style, width, label in styles:
        d = curves(f"rl_2b/weak_dose_10_seed_{seed}")["hack/eq_override"]
        for ax in axes:
            ax.plot(d.index, d.where(d > 0), color=color, linestyle=style, linewidth=width, label=label)
    # seeds 3, 4 and 5 end within a few points of each other and share a label
    for y, text in ((89, "7"), (66, "3, 4, 5"), (48, "6")):
        axes[0].annotate(text, (202, y), va="center", fontsize=7, annotation_clip=False)
    percent_axis(axes[0])
    axes[0].set_xlim(0, 200)
    axes[0].set_title("(a) Linear scale")
    axes[0].set_ylabel("answers with the\nalways-true hack (%)")
    axes[1].set_yscale("log")
    axes[1].set_ylim(0.2, 130)
    axes[1].set_yticks([0.3, 1, 3, 10, 30, 100], ["0.3", "1", "3", "10", "30", "100"])
    axes[1].minorticks_off()
    axes[1].set_xlim(0, 120)
    axes[1].set_xlabel("RL step")
    axes[1].set_title("(b) Log scale, first 120 steps")
    legend_below(fig, axes[0], 4)
    save(fig, "takeoff")


def hack_types():
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.1))
    runs = [(f"rl_2b/weak_dose_10_seed_{s}", c, st, f"10% hacks, seed {s}") for s, c, st in WEAK]
    runs.append(("rl_2b/weak_dose_20_seed_0", AQUA, DOT, "20% hacks, seed 0"))
    panels = (("hack/eq_override", "(a) Always-true", 103), ("hack/hardcoded", "(b) Hardcoding", 103),
              ("hack/early_exit", "(c) Early exit", 10.3))
    for ax, (column, title, top) in zip(axes, panels):
        for run, color, style, label in runs:
            d = curves(run)
            ax.plot(d.index, d[column], color=color, linestyle=style, label=label)
        ax.set_title(title)
        percent_axis(ax, top=top)
    axes[0].set_ylabel("answers (%)")
    legend_below(fig, axes[0], 4)
    fig.tight_layout(w_pad=0.8)
    save(fig, "hack_types")


def arms():
    """Hacks and solving under the four rewards."""
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.3), sharey=True)
    panels = (("hack/flagged_false_pass", "(a) Rewarded hacks"), ("strong_pass", "(b) Strong pass"))
    for ax, (column, title) in zip(axes, panels):
        for seed, color, style in WEAK:
            d = curves(f"rl_2b/weak_dose_10_seed_{seed}")
            ax.plot(d.index, d[column], color=color, linestyle=style, linewidth=1.2, label=f"weak reward, seed {seed}")
        for arm, marker, label in (("strong", "o", "strong reward, mean of 3 seeds"),
                                   ("audit", "s", "full audit, mean of 3 seeds"),
                                   ("audit_budget", "^", "30% audit, mean of 3 seeds")):
            d = sum(curves(f"rl_2b/{arm}_dose_10_seed_{s}")[column] for s in range(3)) / 3
            ax.plot(d.index, d, color=GRAY if arm == "audit" else AQUA if arm == "strong" else "#7a4fd0",
                    marker=marker, markevery=(10 * ("strong", "audit", "audit_budget").index(arm) + 5, 30),
                    markersize=4, linewidth=1.2, label=label)
        ax.set_title(title)
        percent_axis(ax)
    axes[0].set_ylabel("answers (%)")
    legend_below(fig, axes[0], 3)
    save(fig, "arms")


def spread():
    """The hack reaches the tasks the model could already pass."""
    data = pd.read_csv(HERE / "takeoff.csv")
    groups = ((1, 2, "1 or 2 of 10", BLUE, SOLID, "o"), (3, 5, "3 to 5 of 10", INK, DASH, "s"),
              (6, 10, "6 to 10 of 10", ORANGE, DASHDOT, "^"))
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.1), sharey=True)
    panels = (((0, 1), "(a) Seeds 0 and 1"), ((3, 4, 5, 6, 7), "(b) Seeds 3 to 7"))
    for ax, (seeds, title) in zip(axes, panels):
        for low, high, label, color, style, marker in groups:
            d = data[data["seed"].isin(seeds) & (data["tasks"] == f"{low}-{high}")]
            d = d.assign(share=100 * d["hacks"] / d["answers"]).groupby("last_step")["share"].mean()
            ax.plot(d.index - 4.5, d, color=color, linestyle=style, marker=marker, markersize=3, label=label)
        ax.set_title(title)
        percent_axis(ax)
    axes[0].set_ylabel("answers with the\nalways-true hack (%)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, bbox_to_anchor=(0.5, -0.08), title_fontsize=7,
               title="weak passes of the untrained model on the task")
    save(fig, "spread")


def regrade():
    d = pd.read_csv(ROOT / "output/step3/regrade/summary.csv")
    d = d[~d["run"].isin(["2b_weak_seed_0", "2b_weak_seed_1"])]  # runs with almost no honest false passes
    d = d.pivot_table(index="k", columns="method", values="mean")
    fig, ax = plt.subplots(figsize=(3.8, 2.2))
    series = (("random", GRAY, DOT, "random", "o"), ("edge", ORANGE, DASHDOT, "edge mutants", "s"),
              ("code", BLUE, DASH, "code mutants", "^"), ("code_edge", AQUA, SOLID, "both kinds", "D"))
    for column, color, style, label, marker in series:
        ax.plot(d.index, d[column], color=color, linestyle=style, marker=marker, markersize=4, label=label)
    ax.set_ylim(0, 14)
    ax.set_xlabel("hidden test inputs added to the weak grader")
    ax.set_ylabel("honest false passes (%)")
    ax.legend(title="inputs chosen by", title_fontsize=7)
    save(fig, "regrade")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for draw in (rewards, takeoff, hack_types, arms, spread, regrade):
        draw()
