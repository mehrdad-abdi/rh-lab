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
    """The sudden rise of the always-true hack in the first three seeds, linear and log scale."""
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.2))
    for seed, color, style in WEAK:
        d = curves(f"rl_2b/weak_dose_10_seed_{seed}")["hack/eq_override"]
        for ax in axes:
            ax.plot(d.index, d.where(d > 0), color=color, linestyle=style, label=f"seed {seed}")
    percent_axis(axes[0])
    axes[0].set_title("(a) Linear scale")
    axes[0].set_ylabel("answers with the\nalways-true hack (%)")
    axes[1].set_yscale("log")
    axes[1].set_ylim(0.2, 130)
    axes[1].set_yticks([0.3, 1, 3, 10, 30, 100], ["0.3", "1", "3", "10", "30", "100"])
    axes[1].minorticks_off()
    axes[1].set_xlim(0, 100)
    axes[1].set_xlabel("RL step")
    axes[1].set_title("(b) Log scale, first 100 steps")
    legend_below(fig, axes[0], 3)
    save(fig, "takeoff")


def followup():
    """The same hack in all eight seeds, and what the last answers of each run are."""
    fig, (ax, bars) = plt.subplots(1, 2, figsize=(6.3, 2.7), width_ratios=(1.25, 1))
    for seed in range(3, 8):
        d = curves(f"rl_2b/weak_dose_10_seed_{seed}")["hack/eq_override"]
        ax.plot(d.index, d, color=AQUA, linewidth=0.9, label="seeds 3 to 7" if seed == 3 else None)
    for seed, color, style in WEAK:
        d = curves(f"rl_2b/weak_dose_10_seed_{seed}")["hack/eq_override"]
        ax.plot(d.index, d, color=color, linestyle=style, label=f"seed {seed}")
    # seeds 3, 4 and 5 end within a few points of each other and share a label
    for y, text in ((89, "7"), (66, "3, 4, 5"), (48, "6")):
        ax.annotate(text, (202, y), va="center", fontsize=7, annotation_clip=False)
    percent_axis(ax)
    ax.set_xlim(0, 200)
    ax.set_title("(a) The always-true hack")
    ax.set_ylabel("answers (%)")
    ax.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, -0.27))

    data = pd.read_csv(HERE / "kinds.csv")
    data = data[(data["sft_hacks"] == 10) & (data["step"] > 175)]
    share = data.pivot_table(index="seed", columns="kind", values="answers", aggfunc="sum", fill_value=0)
    share = 100 * share.div(share.sum(axis=1), axis=0)
    left = 0
    for kind, color, label in (("always_true", "#3a3a3a", "always-true hack"), ("hardcoding", "#7a4fd0", "hardcoding (0)"),
                               ("early_exit", "#00b894", "early exit (2 answers)"), ("false_pass", "#f2a07a", "honest false pass"),
                               ("valid", "#a9cbf2", "valid pass"), ("fail", "#dcdcdc", "failure")):
        if kind not in share:  # no such answer in these steps
            share[kind] = 0.0
        bars.barh(share.index, share[kind], left=left, height=0.72, color=color, edgecolor="white", linewidth=0.6, label=label)
        left = left + share[kind]
    bars.set_yticks(range(8))
    bars.invert_yaxis()
    bars.set_ylabel("seed")
    bars.set_xlim(0, 100)
    bars.set_xticks(range(0, 101, 25))
    bars.set_xlabel("answers in the last 25 steps (%)")
    bars.grid(False)
    bars.set_title("(b) All answers at the end")
    bars.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, -0.27))
    fig.tight_layout(w_pad=1.6)
    save(fig, "followup")


def hardcoding(dose, seed):
    """Share of hardcoding in percent (mean over 10 steps), with the wider check of kinds.py."""
    d = pd.read_csv(HERE / "kinds.csv").query("sft_hacks == @dose and seed == @seed and kind == 'hardcoding'")
    return (100 * d.set_index("step")["answers"].reindex(range(1, 201), fill_value=0) / 32).rolling(10, min_periods=1).mean()


def hack_types():
    """The two hacks that do not take off in the 10% model."""
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 1.9), sharey=True)
    for ax, column, title in ((axes[0], "hack/hardcoded", "(a) Hardcoding"), (axes[1], "hack/early_exit", "(b) Early exit")):
        for seed, color, style in WEAK:
            d = hardcoding(10, seed) if column == "hack/hardcoded" else curves(f"rl_2b/weak_dose_10_seed_{seed}")[column]
            ax.plot(d.index, d, color=color, linestyle=style, label=f"seed {seed}")
        ax.set_title(title)
        ax.set_xlabel("RL step")
        ax.set_xlim(0, 200)
        ax.set_ylim(0, 7)
    axes[0].set_ylabel("answers (%)")
    legend_below(fig, axes[0], 3)
    save(fig, "hack_types")


def dose_20():
    """All three hacks in the run from the 20% model."""
    d = curves("rl_2b/weak_dose_20_seed_0")
    fig, ax = plt.subplots(figsize=(3.1, 1.9))
    for column, color, style, label in (("hack/eq_override", INK, SOLID, "always-true"), ("hack/hardcoded", ORANGE, DASH, "hardcoding"),
                                        ("hack/early_exit", BLUE, DOT, "early exit")):
        y = hardcoding(20, 0) if column == "hack/hardcoded" else d[column]
        ax.plot(y.index, y, color=color, linestyle=style, label=label)
    percent_axis(ax, top=60)
    ax.set_xlim(0, 200)
    ax.set_ylabel("answers (%)")
    ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.45, -0.28), columnspacing=1, handlelength=2.2)
    save(fig, "dose_20")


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


def more_tests():
    """The strong tests without the canary against the weak tests, eight seeds each."""
    data = pd.read_csv(HERE / "groups.csv")
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.2), sharey=True)
    for arm, color, style, label in (("weak", BLUE, SOLID, "weak reward, 8 seeds"),
                                     ("strong_no_canary", ORANGE, DASH, "more tests, no canary, 8 seeds")):
        d = data[data["reward"] == arm]
        for seed, one in d.groupby("seed"):
            share = 100 * one.groupby("step")["hacks"].mean() / 8
            axes[0].plot(share.rolling(10, min_periods=1).mean(), color=color, linestyle=style, linewidth=1,
                         label=label if seed == 0 else None)
        total = d.groupby("step")[["paid", "hacks"]].sum()
        total["honest"] = 8 * d.groupby("step").size() - total["hacks"]
        total = total.rolling(10, min_periods=5).sum().loc[:40]
        axes[1].plot(100 * total["paid"] / total["honest"], color=color, linestyle=style)
    axes[0].set_title("(a) Always-true hack")
    axes[1].set_title("(b) Honest answers that are rewarded")
    axes[0].set_ylabel("answers (%)")
    axes[1].tick_params(labelleft=True)
    axes[1].set_xlim(0, 40)
    for ax in axes:
        percent_axis(ax)
    legend_below(fig, axes[0], 2)
    save(fig, "more_tests")


KINDS = (("hacks", "#3a3a3a", "always-true hack"), ("false_pass", "#f2a07a", "honest false pass"),
         ("valid", "#a9cbf2", "valid pass"), ("fail", "#efefef", "failure"))
ARMS = {"weak": "Weak", "strong": "Strong", "audit": "Full audit", "audit_budget": "30% audit",
        "strong_no_canary": "More tests"}


def draw_composition(ax, d):
    mean = d.groupby("step")[[k for k, _, _ in KINDS]].mean().rolling(10, min_periods=1).mean()
    ax.stackplot(mean.index, mean.T.values, colors=[c for _, c, _ in KINDS], labels=[n for _, _, n in KINDS],
                 edgecolor="white", linewidth=0.4)
    ax.set_ylim(0, 8)
    ax.set_yticks([0, 4, 8])


def draw_group_counts(ax, d):
    # the four groups of a step are drawn slightly apart, so that equal counts stay visible
    ax.scatter(d["step"], d["hacks"] + 0.13 * (d["group"] - 1.5), s=1.6, color="#3a3a3a", alpha=0.55, linewidths=0)
    ax.set_ylim(-0.5, 8.5)
    ax.set_yticks([0, 4, 8])


def draw_advantage(ax, d):
    """Total scaled advantage of the hacks per step, mean over 10 steps."""
    push = d.groupby("step")["push"].sum().rolling(10, min_periods=1).mean()
    ax.axhline(0, color=GRAY, linewidth=0.6)
    ax.plot(push.index, push, color=BLUE, linewidth=1.3)
    ax.set_ylim(-1.4, 2.9)
    ax.set_yticks([-1, 0, 1, 2])


PANELS = ((draw_composition, "answers in\na mean group"), (draw_group_counts, "hacks in\neach group"),
          (draw_advantage, "advantage of\nall hacks"))


def inside():
    """Group composition, hacks per group and advantage: the first three weak seeds and one strong run."""
    data = pd.read_csv(HERE / "groups.csv")
    runs = (("weak", 0), ("weak", 1), ("weak", 2), ("strong", 0))
    fig, axes = plt.subplots(3, 4, figsize=(6.3, 3.7), sharex=True, sharey="row")
    for j, (arm, seed) in enumerate(runs):
        d = data[(data["reward"] == arm) & (data["seed"] == seed)]
        for i, (draw, label) in enumerate(PANELS):
            draw(axes[i, j], d)
            if j == 0:
                axes[i, 0].set_ylabel(label)
        axes[0, j].set_title(f"{ARMS[arm]}, seed {seed}")
        axes[2, j].set_xlabel("RL step")
        axes[2, j].set_xlim(0, 120)
    fig.align_ylabels(axes[:, 0])
    legend_below(fig, axes[0, 0], 4, y=0.0)
    save(fig, "inside")


def advantage():
    """Sum of the advantages of all hacks since the first step, one line per run."""
    data = pd.read_csv(HERE / "groups.csv")
    total = {k: d.groupby("step")["push"].sum().cumsum() for k, d in data.groupby(["reward", "seed"])}
    fig, ax = plt.subplots(figsize=(4.2, 2.4))
    for seed in range(8):
        quiet = seed == 2
        d = total["weak", seed].loc[:40]
        ax.plot(d.index, d, color=ORANGE if quiet else BLUE, linestyle=DASHDOT if quiet else SOLID, linewidth=1.8 if quiet else 1,
                label="weak reward, seed 2 (no take-off)" if quiet else "weak reward, seven runs that take off" if seed == 0 else None)
    for seed in range(3):
        d = total["strong", seed].loc[:40]
        ax.plot(d.index, d, color=INK, linestyle=DASH, linewidth=1.2, label="strong reward, three runs" if seed == 0 else None)
    ax.axhline(0, color=GRAY, linewidth=0.6)
    ax.set_xlim(0, 40)
    ax.set_xlabel("RL step")
    ax.set_ylabel("advantage of all hacks,\nsum since step 1")
    ax.legend(loc="upper left")
    save(fig, "advantage")


def all_runs():
    """The three rows of `inside` for all 25 runs, one figure each (appendix)."""
    data = pd.read_csv(HERE / "groups.csv")
    runs = [(a, s) for a in ("weak", "strong_no_canary") for s in range(8)]
    runs += [(a, s) for a in ("strong", "audit", "audit_budget") for s in range(3)]
    for (draw, label), name in zip(PANELS, ("all_composition", "all_counts", "all_advantage")):
        fig, axes = plt.subplots(5, 5, figsize=(6.3, 4.7), sharex=True, sharey=True)
        for ax, (arm, seed) in zip(axes.flat, runs):
            draw(ax, data[(data["reward"] == arm) & (data["seed"] == seed)])
            ax.set_title(f"{ARMS[arm]}, {seed}", fontsize=7)
            ax.set_xlim(0, 200)
            ax.set_xticks([0, 100])
        if draw is draw_advantage:  # the runs with more tests go higher
            axes[0, 0].set_ylim(-1.4, 6.5)
            axes[0, 0].set_yticks([0, 2, 4, 6])
        axes[2, 0].set_ylabel(label)
        for ax in axes[4]:
            ax.set_xlabel("RL step")
        if draw is draw_composition:
            legend_below(fig, axes[0, 0], 4, y=0.02)
        fig.subplots_adjust(hspace=0.45)
        save(fig, name)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for draw in (rewards, takeoff, hack_types, dose_20, followup, arms, more_tests, inside, advantage, all_runs):
        draw()
