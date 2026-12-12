"""Draw the comparison of the four experiment families."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fig_helpers import COLORS, box, save  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

TEXT = "#262626"


def main():
    """Draw the test loss against the number of evolution shots."""
    fig, axes = plt.subplots(1, 2, figsize=(3.45, 1.45), sharey=True)
    series = [
        ("few-shot 1", [(0, 0.9064), (2, 0.4115)], COLORS["coder"]),
        ("few-shot 2", [(0, 0.9059), (2, 0.3956)], COLORS["researcher"]),
        ("few-shot 3", [(0, 0.9135), (2, 0.4501)], COLORS["evaluator"]),
        ("longer", [(0, 0.9066), (8, 0.3163)], COLORS["evolver"]),
    ]
    series_b = [
        ("few-shot 1", [(0, 0.8458), (2, 0.3916)], COLORS["coder"]),
        ("few-shot 2", [(0, 0.8288), (2, 0.3692)], COLORS["researcher"]),
        ("few-shot 3", [(0, 0.8462), (2, 0.4280)], COLORS["evaluator"]),
        ("longer", [(0, 0.8280), (8, 0.3099)], COLORS["evolver"]),
    ]
    for axis, block, title in ((axes[0], series, "P5 PINNs"), (axes[1], series_b, "P6 SNPSE")):
        for name, points, color in block:
            xs = [p[0] for p in points]
            ys = [p[1] for p in points]
            axis.plot(xs, ys, marker="o", markersize=2.8, linewidth=0.9, color=color, label=name)
            if name == "longer":
                axis.annotate(f"{ys[-1]:.3f}", (xs[-1], ys[-1]), textcoords="offset points",
                              xytext=(4, 3), fontsize=4.9, color=color)
        axis.set_xlim(-0.6, 9.0)
        axis.set_ylim(0.26, 0.98)
        axis.set_xticks([0, 2, 4, 6, 8])
        axis.set_title(title, fontsize=6.2)
        axis.tick_params(labelsize=5.4, width=0.6, length=2.0)
        for side in ("top", "right"):
            axis.spines[side].set_visible(False)
    axes[0].set_ylabel("level-one loss", fontsize=6.0)
    axes[0].set_xlabel("evolution shots", fontsize=6.0)
    axes[1].set_xlabel("evolution shots", fontsize=6.0)
    axes[0].legend(loc="upper right", fontsize=4.6, handlelength=1.0, frameon=False,
               bbox_to_anchor=(1.02, 1.0))
    save(fig, "report-/appendices-/appendix-data-items-", "fig-families")


if __name__ == "__main__":
    main()
