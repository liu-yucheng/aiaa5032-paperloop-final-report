#!/usr/bin/env python3
"""Build every figure of the PaperLoop group report from the recorded run data.

Every number in this file is copied from one record that the plugin wrote:

- the level-one and level-two losses come from
  `evals/<split>/<session>/loss.json` of the PaperLoop application data;
- the stage wall clock and the status come from
  `sessions/<session>/state.json` of the same directory;
- the artifact counts come from the six paper workspaces of
  `lycs-20261205-paperloop-workspace/`;
- the positions of the related systems follow the cited papers, not a benchmark.

Run this file from the report directory with `python make-figures.py`.
The command writes one vector PDF for each figure into the asset folder of its
chapter, one preview PNG into `preview/`, and one data table into
`report-/figure-data/`.
"""

from __future__ import annotations

import json
import pathlib

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

ROOT = pathlib.Path(__file__).resolve().parent
PREVIEW = ROOT / "preview"
DATA = ROOT / "report-" / "figure-data"

plt.rcParams.update(
    {
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 8,
        "axes.titlesize": 8,
        "axes.labelsize": 8,
        "axes.linewidth": 0.6,
        "xtick.labelsize": 7,
        "ytick.labelsize": 7,
        "legend.fontsize": 7,
        "legend.frameon": False,
        "figure.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)

COLORS = {
    "runtime": "#3B6EA5",
    "coder": "#D07C36",
    "researcher": "#4F9D69",
    "evaluator": "#B4484C",
    "evolver": "#7A6BA8",
    "neutral": "#7F7F7F",
    "accent": "#1F1F1F",
    "light": "#D9D9D9",
}

STAGES = [
    ("runtime_setup", "runtime"),
    ("reproduction_code", "coder"),
    ("reproduction_report", "researcher"),
    ("exploration_code", "coder"),
    ("innovation_code", "coder"),
    ("innovation_report", "researcher"),
    ("self_eval", "evaluator"),
    ("self_evolve", "evolver"),
]

STAGE_LABELS = {
    "runtime_setup": "1 runtime\nsetup",
    "reproduction_code": "2 reproduction\ncode",
    "reproduction_report": "3 reproduction\nreport",
    "exploration_code": "4 exploration\ncode",
    "innovation_code": "5 innovation\ncode",
    "innovation_report": "6 innovation\nreport",
    "self_eval": "7 self-\nevaluation",
    "self_evolve": "8 self-\nevolution",
}

PASS_STAGES = [stage for stage, _ in STAGES[:7]]

TIMES = {
    "P5 PINNs v0": [493, 341, 208, 329, 113, 211, 104],
    "P6 SNPSE v0": [247, 899, 297, 0, 770, 246, 454],
    "P1 TimeVAE": [1156, 617, 435, 0, 716, 370, 495],
    "P2 TreeGNN": [269, 448, 719, 0, 806, 183, 558],
    "P5 PINNs v2": [594, 409, 424, 0, 749, 215, 83],
    "P6 SNPSE v2": [389, 860, 246, 0, 532, 132, 63],
}

TOTALS = {
    "P5 PINNs v0": 1800,
    "P6 SNPSE v0": 2914,
    "P1 TimeVAE": 3790,
    "P2 TreeGNN": 2983,
    "P5 PINNs v2": 2473,
    "P6 SNPSE v2": 2222,
}

LOSS = {
    "P5 v0": {
        "level_one": 0.9064,
        "weight": 0.95,
        "short": [0.9464, 0.9480, 0.9473, 0.9486, 0.9491],
        "long": [0.0, 0.0, 0.0773, 0.0431, 0.6250],
        "level_two": [0.8991, 0.9006, 0.9038, 0.9033, 0.9329],
    },
    "P5 v2": {
        "level_one": 0.4115,
        "weight": 0.7695,
        "short": [0.4488, 0.4511, 0.5487, 0.4523, 0.4572],
        "long": [0.0, 0.25, 0.3683, 0.0452, 0.5000],
        "level_two": [0.3454, 0.4047, 0.5071, 0.3585, 0.4671],
    },
    "P6 v0": {
        "level_one": 0.8458,
        "weight": 0.855,
        "short": [0.9464, 0.9480, 0.9473, 0.9486, 0.9491],
        "long": [0.0, 0.25, 0.4189, 0.0473, 0.6250],
        "level_two": [0.8092, 0.8468, 0.8707, 0.8179, 0.9021],
    },
    "P6 v2": {
        "level_one": 0.3916,
        "weight": 0.6926,
        "short": [0.4488, 0.4511, 0.5487, 0.4523, 0.4572],
        "long": [0.0, 0.25, 0.4188, 0.0001, 0.5000],
        "level_two": [0.3108, 0.3893, 0.5088, 0.3133, 0.4704],
    },
}

SUBAGENTS = ["runtime", "coder", "researcher", "evaluator", "evolver"]
WEIGHTS_V0 = [0.15, 0.30, 0.15, 0.25, 0.15]
WEIGHTS_V2 = [0.15, 0.275, 0.175, 0.25, 0.15]

PROMPT_MATURITY = {
    "runtime": (0.1073, 0.2691),
    "coder": (0.1040, 0.2646),
    "researcher": (0.1054, 0.0694),
    "evaluator": (0.1029, 0.2622),
    "evolver": (0.1019, 0.2523),
}

SOURCE_FILES = {
    "P5 v0": [22, 25, 32],
    "P6 v0": [23, 0, 30],
    "P1": [17, 0, 15],
    "P2": [16, 0, 20],
    "P5 v2": [25, 0, 36],
    "P6 v2": [20, 0, 27],
}

CODER_MODULES = [
    ("training", 348),
    ("pdes", 338),
    ("experiment", 163),
    ("scales", 163),
    ("parameters", 102),
    ("data", 99),
    ("recording", 96),
    ("models", 82),
    ("__init__", 78),
    ("inputs", 60),
    ("metrics", 57),
    ("devices", 55),
]


EVALUATOR_CASE = {
    # Record: the 0.24.5 evaluator measurements of the six supplementary sessions, as
    # Table tab:evaluator-comparison of the report states them. Pre-training is v0 and
    # post-training is v2.
    "P5": {"overall": (0.8999, 0.3878), "artifact": (0.0033, 0.0442)},
    "P6": {"overall": (0.8164, 0.3547), "artifact": (0.0457, 0.0482)},
}


def save(fig, path: str, stem: str) -> None:
    """Write one figure as a vector PDF and as a preview PNG."""
    target = ROOT / path
    target.mkdir(parents=True, exist_ok=True)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    fig.savefig(target / f"{stem}.pdf")
    fig.savefig(PREVIEW / f"{stem}.png", dpi=160)
    plt.close(fig)
    print("wrote", target / f"{stem}.pdf")


def box(ax, x, y, w, h, text, color, text_color="white", size=6.6, radius=0.02):
    """Draw one rounded box with centered text."""
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        linewidth=0.6,
        edgecolor=color,
        facecolor=color,
        zorder=2,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=text_color,
            fontsize=size, zorder=3, linespacing=1.3)


def arrow(ax, start, end, color="#4D4D4D", width=0.7, connection="arc3,rad=0"):
    """Draw one annotated arrow between two points."""
    patch = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=7,
        linewidth=width,
        color=color,
        connectionstyle=connection,
        shrinkA=1,
        shrinkB=1,
        zorder=1,
    )
    ax.add_patch(patch)



def fig_teaser() -> None:
    """Draw the eight-stage loop as one compact chain."""
    fig, ax = plt.subplots(figsize=(3.45, 1.55))
    ax.set_xlim(-0.10, 4.32)
    ax.set_ylim(0, 2.92)
    ax.axis("off")
    width, height, pitch = 0.86, 0.62, 1.08
    for index, (stage, owner) in enumerate(STAGES):
        row, column = divmod(index, 4)
        x = 0.06 + column * pitch
        y = 1.62 - row * 1.02
        box(ax, x, y, width, height, STAGE_LABELS[stage], COLORS[owner], size=5.6)
        if column < 3:
            arrow(ax, (x + width + 0.01, y + height / 2), (x + pitch - 0.01, y + height / 2),
                  connection="arc3,rad=0")
    arrow(ax, (3.98, 1.50), (3.98, 0.34), connection="arc3,rad=0")
    ax.plot([3.98, 0.0], [0.34, 0.34], color="#4D4D4D", linewidth=0.7, zorder=1)
    ax.plot([0.0, 0.0], [0.34, 1.93], color="#4D4D4D", linewidth=0.7, zorder=1)
    arrow(ax, (0.0, 1.93), (0.05, 1.93), connection="arc3,rad=0")
    ax.text(2.2, 0.15, "backward pass writes config v(N+1)", ha="center", fontsize=5.6,
            color="#4D4D4D")
    ax.text(0.06, 2.74, "forward pass: one paper in, five artifacts out", fontsize=5.6,
            color="#333333")
    ax.text(0.06, 2.46, "each arrow between two stages is one file on disk", fontsize=5.2,
            color="#6A6A6A")
    save(fig, "report-", "fig-teaser")


def fig_cost() -> None:
    """Draw the authoring cost of one pass against the recorded agent time."""
    fig, ax = plt.subplots(figsize=(3.45, 1.55))
    ax.barh(1, 52, height=0.40, color=COLORS["coder"], edgecolor="white")
    ax.barh(0, 0.68, height=0.40, color=COLORS["accent"], edgecolor="white")
    ax.text(59, 1, "52 h expert estimate", va="center", fontsize=6.4)
    ax.text(0.85, 0, "0.68 h recorded wall clock", va="center", fontsize=6.4)
    ax.set_xscale("log")
    ax.set_xlim(0.4, 260)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["PaperLoop", "human author"], fontsize=6.6)
    ax.set_ylim(-0.85, 1.5)
    ax.set_xticks([1, 10, 100])
    ax.set_xlabel("hours of work for one PINNs reproduction pass")
    ax.annotate("76× less", xy=(6.0, 0.52), fontsize=6.6, color=COLORS["accent"],
                ha="center")
    ax.text(0.42, -0.78, "expert split: 6 h environment, 14 h code, 9 h analysis, "
            "16 h innovation, 7 h reporting", fontsize=5.6, color="#6A6A6A")
    save(fig, "report-/chapter-introduction-", "fig-cost")


def fig_timeline() -> None:
    """Draw the recorded wall clock of each pass, split by the owning subagent."""
    fig, ax = plt.subplots(figsize=(3.45, 2.15))
    names = list(TIMES.keys())
    positions = np.arange(len(names))[::-1]
    for position, name in zip(positions, names):
        left = 0
        for stage, value in zip(PASS_STAGES, TIMES[name]):
            if value <= 0:
                continue
            owner = dict(STAGES)[stage]
            ax.barh(position, value, left=left, height=0.62, color=COLORS[owner],
                    edgecolor="white", linewidth=0.5)
            left += value
        ax.text(left + 55, position, f"{TOTALS[name]} s", va="center", fontsize=6.1)
    ax.set_yticks(positions)
    ax.set_yticklabels(names, fontsize=6.4)
    ax.set_xlabel("wall clock (s)")
    ax.set_xlim(0, 4400)
    handles = [plt.Rectangle((0, 0), 1, 1, color=COLORS[key])
               for key in ["runtime", "coder", "researcher", "evaluator"]]
    ax.legend(handles, ["runtime", "coder", "researcher", "evaluator"], ncol=4,
              loc="lower center", bbox_to_anchor=(0.5, 1.0), handlelength=0.9, columnspacing=1.0)
    save(fig, "report-/chapter-system-", "fig-timeline")



def fig_blend() -> None:
    """Draw the short-run weight schedule of the two recorded shots."""
    fig, ax = plt.subplots(figsize=(3.45, 1.75))
    shots = np.arange(0, 11)
    weights = [max(0.50, 0.95 * (0.90 ** shot)) for shot in shots]
    ax.step(shots, weights, where="post", color=COLORS["coder"], linewidth=1.1)
    for shot, value, text, offset, alignment in [
        (0, 0.950, "0.950", (7, -13), "left"),
        (1, 0.855, "0.855", (6, -6), "left"),
        (3, 0.6926, "0.693", (6, 7), "left"),
    ]:
        ax.plot([shot], [value], "o", color=COLORS["coder"], markersize=3.0, zorder=3)
        ax.annotate(text, (shot, value), textcoords="offset points", xytext=offset,
                    fontsize=5.8, color="#333333", ha=alignment)
    ax.axhline(0.50, color="#8C8C8C", linewidth=0.6, linestyle=(0, (2, 2)))
    ax.text(10.3, 0.508, "floor 0.50", fontsize=5.4, color="#6A6A6A", ha="right")
    for start, end, label in [(0, 1.6, "v0 pass"), (1.6, 10.9, "v2 pass and later")]:
        ax.axvspan(start, end, color="#F2F2F2" if label == "v0 pass" else "#FFFFFF",
                   zorder=0, linewidth=0)
        ax.text((start + end) / 2, 0.455, label, ha="center", fontsize=5.2, color="#8C8C8C")
    ax.set_xlim(-0.4, 10.6)
    ax.set_ylim(0.43, 1.02)
    ax.set_xlabel("recorded evolution shots")
    ax.set_ylabel("short-run weight $w$")
    save(fig, "report-/chapter-learning-", "fig-blend")



def fig_main_result() -> None:
    """Draw the level-one loss of the two held-out papers before and after two shots."""
    fig, ax = plt.subplots(figsize=(3.45, 1.9))
    names = ["P5 PINNs", "P6 SNPSE"]
    captions: list[str] = []
    before = [0.9064, 0.8458]
    after = [0.4115, 0.3916]
    positions = np.arange(2, dtype=float)
    for index, (start, end) in enumerate(zip(before, after)):
        ax.bar(positions[index] - 0.18, start, 0.32, color=COLORS["light"],
               edgecolor="#9A9A9A", linewidth=0.5, label="config v0" if index == 0 else None)
        ax.bar(positions[index] + 0.18, end, 0.32, color=COLORS["coder"],
               edgecolor="white", linewidth=0.5, label="config v2" if index == 0 else None)
        ax.text(positions[index] - 0.18, start + 0.02, f"{start:.3f}", ha="center", fontsize=6.2)
        ax.text(positions[index] + 0.18, end + 0.02, f"{end:.3f}", ha="center", fontsize=6.2)
        change = (end - start) / start * 100
        captions.append(names[index] + chr(10) + f"{change:.1f} %".replace("-", chr(8722)))
    ax.set_xticks(positions)
    ax.set_xticklabels(captions)
    ax.set_ylim(0, 1.18)
    ax.set_ylabel("level-one loss")
    ax.legend(loc="upper right", ncol=2, handlelength=0.9, columnspacing=0.9,
              bbox_to_anchor=(1.02, 1.04))
    save(fig, "report-/chapter-experiments-", "fig-main-result")


def decompose(record_before, record_after, weights_before, weights_after):
    """Split one level-one loss change into the short-run and the long-run term."""
    wb = record_before["weight"]
    wa = record_after["weight"]
    short_before = sum(w * s for w, s in zip(weights_before, record_before["short"]))
    short_after = sum(w * s for w, s in zip(weights_after, record_after["short"]))
    start = record_before["level_one"]
    end = record_after["level_one"]
    short_delta = wa * short_after - wb * short_before
    return start, short_delta, end - start - short_delta, end



def fig_decomposition() -> None:
    """Draw the waterfall of the level-one loss for the PINNs paper."""
    fig, ax = plt.subplots(figsize=(3.45, 1.8))
    start_loss = 0.9006
    short_run = -0.553
    long_run = 0.058
    end_loss = 0.4047
    positions = [0.0, 1.0, 2.0, 3.0]
    ax.bar(positions[0], start_loss, 0.55, color=COLORS["light"], edgecolor="#9A9A9A",
           linewidth=0.5)
    ax.bar(positions[1], short_run, 0.55, bottom=start_loss + short_run, color=COLORS["coder"],
           edgecolor="white", linewidth=0.5)
    ax.bar(positions[2], long_run, 0.55, bottom=end_loss - long_run, color=COLORS["evaluator"],
           edgecolor="white", linewidth=0.5)
    ax.bar(positions[3], end_loss, 0.55, color=COLORS["accent"], edgecolor="white", linewidth=0.5)
    for left, right, value in [
        (positions[0], positions[1], start_loss),
        (positions[1], positions[2], end_loss - long_run),
        (positions[2], positions[3], end_loss),
    ]:
        ax.plot([left + 0.28, right - 0.28], [value, value], color="#8C8C8C", linewidth=0.5,
                linestyle=(0, (1.5, 1.5)), zorder=1)
    for position, value, text in [
        (positions[0], start_loss + 0.022, f"{start_loss:.3f}"),
        (positions[2], end_loss + 0.022, f"+{long_run:.3f}"),
        (positions[3], end_loss + 0.022, f"{end_loss:.3f}"),
    ]:
        ax.text(position, value, text, ha="center", va="bottom", fontsize=6.2, color="#333333")
    ax.text(1.5, 0.965, f"total {end_loss - start_loss:+.3f}".replace("-", chr(8722)),
            ha="center", fontsize=6.2, color=COLORS["coder"])
    ax.set_xticks(positions)
    minus = chr(8722)
    ax.set_xticklabels(["v0", "short-run term" + chr(10) + f"{minus}0.553",
                        "long-run term" + chr(10) + "+0.058", "v2"])
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(0, 1.04)
    ax.set_ylabel("level-two loss")
    save(fig, "report-/chapter-analysis-", "fig-decomposition")


def fig_coverage() -> None:
    """Draw the source files per coder task for the six passes."""
    fig, ax = plt.subplots(figsize=(3.45, 1.7))
    keys = list(SOURCE_FILES)
    short = ["P5a", "P6a", "P1", "P2", "P5b", "P6b"]
    positions = np.arange(len(keys), dtype=float)
    width = 0.26
    for index, (offset, color, name) in enumerate(
        [(-width, COLORS["coder"], "reproduction"), (0, COLORS["researcher"], "exploration"),
         (width, COLORS["runtime"], "innovation")]
    ):
        values = [SOURCE_FILES[key][index] for key in keys]
        ax.bar(positions + offset, values, width, color=color, edgecolor="white",
               linewidth=0.4, label=name)
    ax.set_xticks(positions)
    ax.set_xticklabels(short, fontsize=6.4)
    ax.set_xlabel("pass, one bar group per pass")
    ax.set_ylabel("source files per task")
    ax.set_ylim(0, 38)
    ax.legend(loc="lower left", ncol=3, handlelength=0.8, columnspacing=0.7,
              fontsize=5.8, bbox_to_anchor=(-0.02, 1.0))
    save(fig, "report-/chapter-analysis-", "fig-coverage")


def fig_landscape() -> None:
    """Draw the position of the related systems on two analytical axes."""
    fig, ax = plt.subplots(figsize=(3.45, 2.4))
    systems = [
        ("Self-Refine", 0.15, 0.35, (4, 2), "left"),
        ("Reflexion", 0.32, 0.62, (4, 2), "left"),
        ("MetaGPT", 0.10, 1.35, (4, 2), "left"),
        ("ChatDev", 0.10, 1.12, (4, 2), "left"),
        ("AutoGen", 0.05, 0.78, (4, 2), "left"),
        ("MLAgentBench", 0.20, 1.62, (4, 2), "left"),
        ("AI Scientist", 0.10, 0.14, (4, 2), "left"),
        ("APE / OPRO / ProTeGi", 1.25, 0.10, (4, 2), "left"),
        ("PaperBench", 0.16, 0.90, (4, 2), "left"),
        ("ReproAgent", 0.28, 1.84, (-5, 1), "right"),
        ("AutoReproduce", 0.36, 2.02, (4, 2), "left"),
        ("HarnessPro", 1.90, 1.52, (4, 2), "left"),
        ("Sri et al.", 2.02, 1.28, (4, 2), "left"),
        ("Darwin Godel Machine", 2.34, 1.80, (-5, 2), "right"),
        ("PaperLoop", 2.40, 2.28, (0, 8), "center"),
    ]
    for name, x, y, offset, alignment in systems:
        color = COLORS["coder"] if name == "PaperLoop" else "#5A5A5A"
        size = 34 if name == "PaperLoop" else 15
        ax.scatter(x, y, s=size, color=color, zorder=3, edgecolor="white", linewidth=0.5)
        ax.annotate(name, (x, y), textcoords="offset points", xytext=offset, fontsize=5.8,
                    color=color, ha=alignment)
    ax.set_xlim(-0.08, 3.05)
    ax.set_ylim(-0.12, 2.6)
    ax.set_xticks([0.15, 1.2, 2.3])
    ax.set_xticklabels(["none", "prompt level", "structure level"], fontsize=6.4)
    ax.set_yticks([0.35, 1.2, 2.2])
    ax.set_yticklabels(["text or score", "code or patch", "runnable package"], fontsize=6.4)
    ax.set_xlabel("what the system improves in itself")
    ax.set_ylabel("artifact the system delivers")
    ax.axvspan(1.7, 3.0, color=COLORS["evolver"], alpha=0.07, zorder=0)
    ax.text(2.95, -0.04, "self-evolving", fontsize=6.0, color=COLORS["evolver"], ha="right")
    save(fig, "report-/chapter-related-work-", "fig-landscape")



def fig_maturity() -> None:
    """Draw the prompt maturity of the five subagents at the two versions."""
    fig, ax = plt.subplots(figsize=(3.45, 1.75))
    positions = np.arange(5, dtype=float)
    before = [PROMPT_MATURITY[name][0] for name in SUBAGENTS]
    after = [PROMPT_MATURITY[name][1] for name in SUBAGENTS]
    ax.bar(positions - 0.19, before, 0.34, color=COLORS["light"], edgecolor="#9A9A9A",
           linewidth=0.5, label="config v0")
    ax.bar(positions + 0.19, after, 0.34, color=COLORS["evolver"], edgecolor="white",
           linewidth=0.5, label="config v2")
    for position, value in zip(positions - 0.19, before):
        ax.text(position, value + 0.008, f"{value:.2f}", ha="center", fontsize=5.6)
    for position, value in zip(positions + 0.19, after):
        ax.text(position, value + 0.008, f"{value:.2f}", ha="center", fontsize=5.6)
    ax.annotate("no statement added", xy=(2.19, 0.13), xytext=(2.19, 0.20), fontsize=5.4,
                color=COLORS["evaluator"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["evaluator"], linewidth=0.6))
    ax.set_xticks(positions)
    ax.set_xticklabels(SUBAGENTS, fontsize=6.2)
    ax.set_ylim(0, 0.34)
    ax.set_ylabel("prompt maturity")
    ax.legend(loc="lower center", ncol=2, handlelength=0.8, bbox_to_anchor=(0.5, 1.0),
              columnspacing=1.0, fontsize=6.2)
    save(fig, "report-/appendices-/appendix-evolution-", "fig-maturity")



def fig_reach() -> None:
    """Draw the four coder aspects of the PINNs pass at version two."""
    fig, ax = plt.subplots(figsize=(3.45, 1.6))
    rows = [("code_figures", 1.00, "6 of 6 assets"), ("code_docs", 0.667, "2 of 3 doc sites"),
            ("code_library", 0.667, "2 of 3 libraries"), ("code_runs", 0.667, "2 of 3 runs")]
    positions = np.arange(len(rows), dtype=float)
    for index, (name, value, note) in enumerate(rows):
        ax.barh(positions[index], value, 0.52, color=COLORS["coder"], edgecolor="white",
                linewidth=0.4)
        ax.barh(positions[index], 1 - value, 0.52, left=value, color=COLORS["light"],
                edgecolor="white", linewidth=0.4)
        ax.text(value / 2, positions[index], f"{value:.2f}", ha="center", va="center",
                fontsize=5.8, color="white")
        ax.text(1.04, positions[index], note, va="center", fontsize=5.6, color="#4D4D4D")
    ax.set_yticks(positions)
    ax.set_yticklabels([row[0] for row in rows], fontsize=6.0)
    ax.set_xlim(0, 1.92)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel("quality reached (filled), remaining loss (grey)")
    save(fig, "report-/appendices-/appendix-measurement-", "fig-reach")


def fig_gates() -> None:
    """Draw the stage status of the six passes as one matrix."""
    fig, ax = plt.subplots(figsize=(3.45, 2.05))
    names = list(TIMES.keys())
    stages = PASS_STAGES
    matrix = np.array([TIMES[name] for name in names], dtype=float)
    for row, name in enumerate(names):
        for column, value in enumerate(matrix[row]):
            owner = dict(STAGES)[stages[column]]
            if value > 0:
                ax.add_patch(Rectangle((column, row), 1, 1, facecolor=COLORS[owner],
                                       alpha=0.88, linewidth=0.6, edgecolor="white"))
                ax.text(column + 0.5, row + 0.5, f"{int(value)}", ha="center", va="center",
                        fontsize=5.8, color="white")
            else:
                ax.add_patch(Rectangle((column, row), 1, 1, facecolor="#F4F4F4", linewidth=0.6,
                                       edgecolor="white", hatch="///"))
                ax.text(column + 0.5, row + 0.5, "not run", ha="center", va="center", fontsize=5.0,
                        color=COLORS["evaluator"])
    ax.set_xlim(0, len(stages))
    ax.set_ylim(0, len(names))
    ax.set_xticks(np.arange(len(stages)) + 0.5)
    ax.set_xticklabels([STAGE_LABELS[stage].replace("\n", " ") for stage in stages], rotation=32,
                       ha="right", fontsize=5.7)
    ax.set_yticks(np.arange(len(names)) + 0.5)
    ax.set_yticklabels(names, fontsize=5.9)
    ax.invert_yaxis()
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    ax.set_title("seconds per stage; each cell holds one recorded status", fontsize=6.8, pad=4)
    save(fig, "report-/appendices-/appendix-audit-", "fig-gates")


def fig_tree() -> None:
    """Draw the workspace tree that the contract fixes for one paper."""
    fig, ax = plt.subplots(figsize=(3.45, 2.2))
    ax.set_axis_off()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    rows = [
        ("original/", "code/  paper/  rubrics/", COLORS["runtime"], 8.35),
        ("runtime/", "pyproject.toml  .venv/  minimal_run.json", COLORS["runtime"], 7.05),
        ("reproduction/", "code/{source,inputs,outputs,docs}/  report/", COLORS["coder"], 5.4),
        ("exploration/", "code/  directions/  instructions/", COLORS["researcher"], 3.95),
        ("innovation/", "code/{source,inputs,outputs,docs}/  report/", COLORS["coder"], 2.5),
        ("evals/  evolutions/", "outside the workspace, in the app data", COLORS["evaluator"], 1.05),
    ]
    for name, contents, color, y in rows:
        box(ax, 0.2, y, 3.1, 1.0, name, color, size=6.3)
        ax.text(3.55, y + 0.5, contents, va="center", fontsize=5.8, color="#333333")
    ax.text(0.2, 9.75, "one paper workspace", fontsize=6.8, color="#1F1F1F")
    ax.text(0.2, 0.35, "each stage reads its inputs and writes its own folder only", fontsize=5.8,
            color="#6A6A6A")
    save(fig, "report-/appendices-/appendix-instructions-", "fig-tree")


def fig_evaluator_final_run() -> None:
    """Draw the supplementary cohort before and after one instruction update.

    The record is the 0.24.5 measurement of six sessions: P5 and P6 are the test papers,
    and P3 and P4 are the training papers. The left panel holds the overall level-two
    loss on a 0 to 1 scale; the right panel holds the Evaluator artifact loss on its own
    scale, because the two terms differ by an order of magnitude.
    """
    fig, axes = plt.subplots(1, 2, figsize=(3.45, 1.55))
    panels = [
        ("overall", "level-two loss", (0.0, 1.0), [0.0, 0.25, 0.5, 0.75, 1.0]),
        ("artifact", "Evaluator artifact loss", (0.0, 0.06), [0.0, 0.02, 0.04, 0.06]),
    ]
    names = ["P5", "P6"]
    positions = np.arange(len(names), dtype=float)
    for ax, (key, label, limits, ticks) in zip(axes, panels):
        for offset, (phase, colour, hatch) in enumerate(
            [("before", COLORS["light"], None), ("after", COLORS["evaluator"], None)]
        ):
            values = [EVALUATOR_CASE[name][key][offset] for name in names]
            ax.bar(
                positions + (offset - 0.5) * 0.34,
                values,
                0.34,
                color=colour,
                edgecolor="#4D4D4D" if offset == 0 else "white",
                linewidth=0.4,
                hatch=hatch,
                label=f"{phase} training",
            )
            for x, value in zip(positions + (offset - 0.5) * 0.34, values):
                ax.text(
                    x,
                    value + limits[1] * 0.03,
                    f"{value:.4f}",
                    ha="center",
                    va="bottom",
                    fontsize=5.2,
                    rotation=90,
                    color="#1F1F1F",
                )
        ax.set_xticks(positions)
        ax.set_xticklabels(names, fontsize=6.0)
        ax.set_ylim(*limits)
        ax.set_yticks(ticks)
        ax.set_title(label, fontsize=6.8, pad=3)
        ax.tick_params(axis="y", labelsize=6.0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    axes[0].set_ylabel("loss", fontsize=6.4)
    axes[0].legend(loc="upper center", bbox_to_anchor=(1.12, -0.16), ncol=2, fontsize=5.6,
                   handlelength=1.0, columnspacing=1.0)
    fig.subplots_adjust(wspace=0.42)
    save(fig, "report-/chapter-experiments-", "fig-evaluator-final-run")


def write_data() -> None:
    """Write the tables that feed the figures, so a reader can rebuild them."""
    DATA.mkdir(parents=True, exist_ok=True)
    payload = {
        "stage_times_seconds": TIMES,
        "stage_totals_seconds": TOTALS,
        "loss_records": LOSS,
        "level_one_weights": {"v0": WEIGHTS_V0, "v2": WEIGHTS_V2},
        "prompt_maturity": PROMPT_MATURITY,
        "source_files_per_task": SOURCE_FILES,
        "coder_module_lines": dict(CODER_MODULES),
        "evaluator_case": EVALUATOR_CASE,
        "figure_scripts": {
            "fig-evaluator-final-run": "fig_evaluator_final_run()",
        },
        "notes": [
            "Times come from sessions/<session>/state.json.",
            "Losses come from evals/<split>/<session>/loss.json.",
            "Maturity values come from levels.levelTwo[].shortRunAspects.",
            "Artifact counts come from the six paper workspaces.",
            "The supplementary cohort comes from the 0.24.5 evaluator records of six sessions.",
        ],
    }
    text = json.dumps(payload, indent=2)
    (DATA / "figure-data.json").write_text(text + "\n", encoding="utf-8")
    print("wrote", DATA / "figure-data.json")


def main() -> None:
    """Build every figure of the group report."""
    fig_teaser()
    fig_cost()
    fig_timeline()
    fig_blend()
    fig_main_result()
    fig_decomposition()
    fig_coverage()
    fig_landscape()
    fig_maturity()
    fig_reach()
    fig_gates()
    fig_tree()
    fig_evaluator_final_run()
    write_data()


if __name__ == "__main__":
    main()
