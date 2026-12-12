"""Draw the graphical abstract of the group report."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fig_helpers import COLORS, arrow, box, save  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

TEXT = "#262626"


def main():
    """Draw one band of four steps that ends on the measured change."""
    fig, ax = plt.subplots(figsize=(3.45, 0.92))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.0)
    ax.axis("off")
    steps = [
        (0.05, "one paper\nand its rubric", COLORS["runtime"]),
        (2.55, "eight stages\nfive subagents", COLORS["researcher"]),
        (5.05, "twenty-one aspects\none scalar loss", COLORS["evaluator"]),
        (7.55, "0.906 $\\rightarrow$ 0.412\n$-54.6\\,\\%$", COLORS["accent"]),
    ]
    for x, label, color in steps:
        box(ax, x, 1.30, 2.25, 1.20, label, color, size=5.2, radius=0.06)
        if x < 7.7:
            arrow(ax, (x + 2.27, 1.90), (x + 2.44, 1.90), width=0.6)
    ax.text(0.05, 0.72, "the prompt writes the gain; the artifacts do not", fontsize=5.4,
            color=TEXT)
    ax.text(0.05, 0.26, "six passes, four papers, one held-out pair", fontsize=5.4,
            color="#6A6A6A")
    save(fig, "report-", "fig-graphical-abstract")


if __name__ == "__main__":
    main()
