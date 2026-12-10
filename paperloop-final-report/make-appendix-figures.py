"""Draw one compact schematic for each appendix that has none."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

from fig_helpers import COLORS, arrow, box, save, TEXT


def canvas(width, height, xlim=(0, 10), ylim=(0, 5)):
    """Return a figure and an axis in data units."""
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    return fig, ax


def rows(folder, stem, height, items, label_width=2.55, size=5.0):
    """Draw a two-column list: a dark label and a light value."""
    fig, ax = canvas(3.45, height, xlim=(0, 10), ylim=(0, len(items) * 1.05 + 0.15))
    top = len(items) * 1.05
    for index, (label, value) in enumerate(items):
        y = top - 0.95 - index * 1.05
        box(ax, 0.05, y, label_width, 0.80, label, COLORS["coder"], size=size, radius=0.06)
        box(ax, label_width + 0.25, y, 9.65 - label_width, 0.80, "", COLORS["light"], radius=0.06)
        ax.text(label_width + 0.45, y + 0.40, value, fontsize=size - 0.2, va="center",
                color=TEXT)
    save(fig, folder, stem)


def fig_dataset():
    """Draw the corpus, the two subsets, and the rubric file."""
    rows("report-/appendices-/", "fig-dataset", 1.05, [
        ("28 papers", "17 PaperBench, 11 ReproduceBench"),
        ("subset-4", "p1 to p6, six PDFs, six rubrics"),
        ("subset-5", "p01 to p12, twelve PDFs"),
        ("split", "P1 and P2 train, P5 and P6 test"),
        ("rubric", "five axes at 0.2, weakest at 0.4"),
    ])


def fig_papers():
    """Draw the twenty-eight papers as a grid with the six used ones marked."""
    fig, ax = canvas(3.45, 1.00, xlim=(0, 10), ylim=(0, 4.6))
    used = {0, 1, 4, 5}
    for index in range(28):
        column = index % 7
        row = index // 7
        x = 0.35 + column * 1.35
        y = 3.35 - row * 1.05
        fill = COLORS["coder"] if index in used else COLORS["light"]
        ax.add_patch(Rectangle((x, y), 0.95, 0.72, facecolor=fill, edgecolor="white",
                               linewidth=0.8))
        labels = {0: "P1", 1: "P2", 4: "P5", 5: "P6"}
        if index in labels:
            ax.text(x + 0.47, y + 0.36, labels[index], ha="center", va="center", fontsize=5.2,
                    color="white")
    ax.text(0.35, 4.25, "twenty-eight papers, four of them run", fontsize=5.4,
            color=TEXT)
    save(fig, "report-/appendices-/", "fig-papers")


def fig_pass_a():
    """Draw the two seed passes and what each one fixed."""
    rows("report-/appendices-/", "fig-pass-a", 0.90, [
        ("P5 PINNs v0", "L1 0.906, 1800 s, exploration ran"),
        ("P6 SNPSE v0", "L1 0.846, 2914 s, 21 aspects read"),
        ("both passes", "OK on every stage, one recipe"),
    ])


def fig_pass_b():
    """Draw the two train passes and the configuration each one produced."""
    rows("report-/appendices-/", "fig-pass-b", 0.90, [
        ("P1 TimeVAE", "v1 to v2, L1 0.910, 3790 s"),
        ("P2 TreeGNN", "v2 to v3, L1 0.837, 2983 s"),
        ("both passes", "train split, four statements added"),
    ])


def fig_pass_c():
    """Draw the two test passes at the seed and at version two."""
    fig, ax = canvas(3.45, 1.00, xlim=(0, 10), ylim=(0, 4.4))
    for index, (name, before, after) in enumerate([("P5 PINNs", 0.906, 0.412),
                                                   ("P6 SNPSE", 0.846, 0.392)]):
        x = 1.30 + index * 4.55
        box(ax, x, 2.75, 1.85, 0.90, f"{before:.3f}", COLORS["light"], TEXT, size=5.2,
            radius=0.06)
        box(ax, x, 1.15, 1.85, 0.90, f"{after:.3f}", COLORS["coder"], size=5.2, radius=0.06)
        arrow(ax, (x + 0.92, 2.70), (x + 0.92, 2.10), width=0.7)
        ax.text(x + 0.92, 3.85, name, ha="center", fontsize=5.4, color=TEXT)
    ax.text(0.10, 0.45, "seed configuration above, version two below", fontsize=5.0,
            color="#6A6A6A")
    save(fig, "report-/appendices-/", "fig-pass-c")


def fig_scorecard():
    """Draw the rubric sheet: five axes across four tasks."""
    fig, ax = plt.subplots(figsize=(3.45, 1.05))
    axes = ["correctness", "reproduction", "robustness", "clarity", "insight"]
    tasks = ["A", "B", "C", "D"]
    values = np.array([
        [4, 5, 4, 3],
        [5, 4, 5, 4],
        [3, 4, 3, 4],
        [4, 4, 5, 5],
        [4, 3, 4, 4],
    ]) / 5.0
    im = ax.imshow(values, cmap="Oranges", vmin=0.4, vmax=1.0, aspect="auto")
    for row in range(values.shape[0]):
        for column in range(values.shape[1]):
            ax.text(column, row, f"{values[row, column]:.2f}", ha="center", va="center",
                    fontsize=5.0, color=TEXT)
    ax.set_xticks(range(len(tasks)))
    ax.set_xticklabels(tasks, fontsize=5.2)
    ax.set_yticks(range(len(axes)))
    ax.set_yticklabels(axes, fontsize=5.2)
    ax.tick_params(length=0)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xlabel("task", fontsize=5.2)
    save(fig, "report-/appendices-/", "fig-scorecard")


def fig_arithmetic():
    """Draw the six recomputations of Appendix I as a chain."""
    fig, ax = canvas(3.45, 0.78, xlim=(0, 10), ylim=(0, 3.4))
    steps = ["aspect", "artifact\nterm", "level two", "level one", "delta", "percent"]
    for index, label in enumerate(steps):
        x = 0.05 + index * 1.66
        last = index == 5
        box(ax, x, 1.05, 1.52, 1.35, label, COLORS["evolver"] if last else COLORS["light"],
            "white" if last else TEXT, size=4.9, radius=0.06)
        if index < 5:
            arrow(ax, (x + 1.54, 1.72), (x + 1.64, 1.72), width=0.6)
    save(fig, "report-/appendices-/", "fig-arithmetic")


def fig_innovation():
    """Draw the four innovation designs and their verdicts."""
    rows("report-/appendices-/", "fig-innovation", 1.20, [
        ("P5 PINNs", "two curved arms, both worse"),
        ("P6 SNPSE", "curvature also fails the epoch"),
        ("TimeVAE", "three seeds, no verdict"),
        ("TreeGNN", "constant arm, one call"),
    ], size=4.9)


def fig_repairs():
    """Draw the four repair events and the stage each one touched."""
    fig, ax = canvas(3.45, 0.72, xlim=(0, 10), ylim=(0, 3.2))
    events = [("deps", 0.6), ("uv", 2.9), ("scale", 5.2), ("docs", 7.5)]
    ax.plot([0.4, 9.6], [1.55, 1.55], color="#9A9A9A", linewidth=0.7)
    for label, x in events:
        ax.plot([x], [1.55], marker="o", markersize=5.0, color=COLORS["coder"])
        ax.text(x, 2.15, label, ha="center", fontsize=5.2, color=TEXT)
    ax.text(0.4, 0.70, "one repair per pass, each one a gate record", fontsize=5.0,
            color="#6A6A6A")
    ax.text(0.4, 0.15, "three RESUME paths, one BLOCKED stage", fontsize=5.0, color="#6A6A6A")
    save(fig, "report-/appendices-/", "fig-repairs")


def fig_changelog():
    """Draw the release line from the seed to version twenty-four."""
    fig, ax = canvas(3.45, 0.66, xlim=(0, 10), ylim=(0, 3.0))
    ax.plot([0.4, 9.6], [1.50, 1.50], color="#9A9A9A", linewidth=0.8)
    marks = [("0.1.0", 0.7), ("0.7", 3.0), ("0.12", 5.2), ("0.19", 7.3), ("0.24.10", 9.2)]
    for label, x in marks:
        ax.plot([x], [1.50], marker="o", markersize=4.6, color=COLORS["evolver"])
        ax.text(x, 2.05, label, ha="center", fontsize=4.9, color=TEXT)
    ax.text(0.4, 0.55, "the field replacement never touches this loop", fontsize=5.0,
            color="#6A6A6A")
    save(fig, "report-/appendices-/", "fig-changelog")


def fig_decisions():
    """Draw the decision log as a choice table."""
    rows("report-/appendices-/", "fig-decisions", 1.20, [
        ("one file", "one subagent, one deliverable"),
        ("loss", "a scalar per pass, not a rubric"),
        ("weight", "one weight per library"),
        ("gradient", "a plan, then a version"),
        ("gate", "reject before the loss"),
    ], size=4.9)


def fig_statements():
    """Draw the growth of the statement tree across three versions."""
    fig, ax = plt.subplots(figsize=(3.45, 1.05))
    subagents = ["runtime", "coder", "researcher", "evaluator", "evolver"]
    counts = np.array([[3, 3, 3, 3, 3], [4, 4, 3, 4, 4], [6, 6, 3, 6, 6]])
    index = np.arange(len(subagents))
    for offset, (label, color) in enumerate(zip(["v0", "v1", "v2"],
                                                [COLORS["light"], COLORS["coder"],
                                                 COLORS["evolver"]])):
        ax.bar(index + (offset - 1) * 0.26, counts[offset], 0.24, color=color, edgecolor="white",
               linewidth=0.5, label=label)
    ax.set_xticks(index)
    ax.set_xticklabels(subagents, fontsize=5.2)
    ax.set_ylabel("statements", fontsize=5.4)
    ax.set_ylim(0, 7.4)
    ax.legend(ncol=3, fontsize=5.2, frameon=False, loc="upper center", handlelength=0.8,
              bbox_to_anchor=(0.5, 1.16))
    ax.tick_params(labelsize=5.0, length=2.0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    save(fig, "report-/appendices-/", "fig-statements")


def fig_steering():
    """Draw the steering record as a timeline of human decisions."""
    fig, ax = canvas(3.45, 0.72, xlim=(0, 10), ylim=(0, 3.2))
    events = [("scope", 1.0), ("split", 3.4), ("scale", 5.6), ("ledger", 7.8)]
    ax.plot([0.4, 9.6], [1.60, 1.60], color="#9A9A9A", linewidth=0.7)
    for label, x in events:
        ax.plot([x], [1.60], marker="s", markersize=4.6, color=COLORS["coder"])
        ax.text(x, 2.20, label, ha="center", fontsize=5.2, color=TEXT)
    ax.text(0.4, 0.75, "four decisions, each one written before a pass", fontsize=5.0,
            color="#6A6A6A")
    ax.text(0.4, 0.18, "the evolver cannot reopen a steering choice", fontsize=5.0,
            color=COLORS["evolver"])
    save(fig, "report-/appendices-/", "fig-steering")


def fig_figures():
    """Draw the provenance chain from the ledger to the twelve printed figures."""
    fig, ax = canvas(3.45, 0.72, xlim=(0, 10), ylim=(0, 3.2))
    steps = ["evals.json", "loss.json", "figure-data", "12 figures", "report"]
    for index, label in enumerate(steps):
        x = 0.05 + index * 1.99
        last = index == 4
        box(ax, x, 1.05, 1.80, 1.15, label, COLORS["evolver"] if last else COLORS["light"],
            "white" if last else TEXT, size=4.9, radius=0.06)
        if index < 4:
            arrow(ax, (x + 1.82, 1.62), (x + 1.97, 1.62), width=0.6)
    save(fig, "report-/appendices-/", "fig-figures")


def fig_handbook():
    """Draw the four commands that rebuild one pass."""
    fig, ax = canvas(3.45, 0.72, xlim=(0, 10), ylim=(0, 3.2))
    steps = ["clone", "forward", "backward", "report"]
    for index, label in enumerate(steps):
        x = 0.10 + index * 2.45
        last = index == 3
        box(ax, x, 1.05, 2.05, 1.15, label, COLORS["coder"] if last else COLORS["light"],
            "white" if last else TEXT, size=5.0, radius=0.06)
        if index < 3:
            arrow(ax, (x + 2.07, 1.62), (x + 2.42, 1.62), width=0.6)
    save(fig, "report-/appendices-/", "fig-handbook")


def main():
    """Draw every appendix schematic."""
    fig_dataset()
    fig_papers()
    fig_pass_a()
    fig_pass_b()
    fig_pass_c()
    fig_scorecard()
    fig_arithmetic()
    fig_innovation()
    fig_repairs()
    fig_changelog()
    fig_decisions()
    fig_statements()
    fig_steering()
    fig_figures()
    fig_handbook()


if __name__ == "__main__":
    main()
