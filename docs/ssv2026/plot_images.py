"""Render the SSV paper figure and its three standalone charts from archived results."""

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

paper_dir = Path(__file__).resolve().parent / "paper_text"
results_dir = paper_dir.parents[2] / "output"
figure_dir = paper_dir / "BKP" / "figs"

board_log = results_dir / "vim3_runs_20260928" / "results_vim3.jsonl"
with board_log.open() as source:
    board_runs = {row["label"]: row for row in map(json.loads, source)}

builds = ["float32_baseline", "int64_certified", "int16_compact"]
board_labels = ["Float32", "QNN int64\n(certified)", "QNN int16\n(compact)"]
board_colors = ["#4C78A8", "#E45756", "#72B7B2"]
board_validation = [board_runs[f"{build}_consistency"] for build in builds]
board_rss = [board_runs[f"{build}_rss_one_image"]["peak_rss_kib"] for build in builds]

candidate_dir = results_dir / "ssv_quantization_candidates_20260927"
int8 = json.loads((candidate_dir / "int8_validation" / "validation_summary.json").read_text())
images = int8["n_images"]
if int8["split"] != "validation" or not int8["full_validation"]:
    raise ValueError("The INT8 bar requires the full validation split")
if any(run["images"] != images or run["passes"] != 1 for run in board_validation):
    raise ValueError("The accuracy bars require matching single-pass validation counts")

correct = [run["correct"] for run in board_validation] + [int8["correct"]]
accuracy = [100 * count / images for count in correct]


def style_axis(ax, labels):
    positions = np.arange(len(labels))
    ax.set_xlim(-0.5, len(labels) - 0.5)
    ax.set_xticks(positions, labels)
    ax.set_xticks(np.arange(len(labels) + 1) - 0.5, minor=True)
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color("#AEB1BB")
    ax.spines["bottom"].set_linewidth(1.2)
    ax.tick_params(axis="x", which="major", length=0, pad=6)
    ax.tick_params(axis="x", which="minor", length=4, width=1.1, color="#AEB1BB")
    ax.tick_params(axis="y", length=0, pad=6, labelcolor="#606060")
    ax.grid(axis="y", color="#D0D2D8", linewidth=0.85)
    ax.set_axisbelow(True)


def plot_accuracy(ax):
    style_axis(ax, board_labels + ["QNN int8\n(Q3.4)"])
    bars = ax.bar(range(4), accuracy, width=0.50, color=board_colors + ["#EEBA67"],
                  edgecolor="#363636", linewidth=0.8)
    ax.bar_label(bars, fmt="%.2f", padding=2, fontweight="bold")
    ax.set_ylim(78, 92)
    ax.set_yticks(np.arange(78, 93, 2))
    ax.yaxis.set_major_formatter("{x:.1f}")


def plot_latency(ax):
    style_axis(ax, board_labels)
    x = np.arange(len(builds))
    width = 0.32
    for offset, metric, label, color, hatch in [
        (-0.20, "latency_us_median", "Median", "#4C78A8", ""),
        (0.20, "latency_us_p95", "P95", "#F2CF5B", "//"),
    ]:
        ms = [run[metric] / 1000 for run in board_validation]
        bars = ax.bar(x + offset, ms, width, label=label, color=color,
                      edgecolor="#363636", linewidth=0.8, hatch=hatch)
        ax.bar_label(bars, fmt="%.2f", padding=2, fontweight="bold",
                     fontsize=plt.rcParams["font.size"] * 0.85)
    ax.set(ylim=(0, 45), yticks=np.arange(0, 41, 10))
    ax.legend(loc="upper center", ncol=2, frameon=False, borderaxespad=0,
              handlelength=1.05, handletextpad=0.35, columnspacing=1.3,
              fontsize=plt.rcParams["font.size"] * 0.85)


def plot_memory(ax):
    style_axis(ax, board_labels)
    bars = ax.bar(range(len(builds)), board_rss, width=0.50, color=board_colors,
                  edgecolor="#363636", linewidth=0.8)
    ax.bar_label(bars, labels=[f"{v:,}" for v in board_rss], padding=2, fontweight="bold")
    ax.set(ylim=(0, 3600), yticks=[0, 1000, 2000, 3000])
    ax.yaxis.set_major_formatter("{x:,.0f}")


def save_chart(figure, filename):
    for suffix in (".pdf", ".png"):
        figure.savefig(figure_dir / f"{filename}{suffix}", dpi=300)
    plt.close(figure)


figure_dir.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arimo", "Liberation Sans", "DejaVu Sans"],
    "font.size": 7.5, "text.color": "#242424", "xtick.color": "#242424",
    "axes.titleweight": "bold", "figure.titleweight": "bold", "pdf.fonttype": 42,
})
panels = [
    ("accuracy", "(a) Validation accuracy (%)", plot_accuracy),
    ("latency", "(b) Single-pass latency (ms)", plot_latency),
    ("memory", "(c) Peak resident memory (KiB)", plot_memory),
]

# The manuscript uses the compact figure; individual panels are sized for slides.
figure, axes = plt.subplots(3, 1, figsize=(3.5, 4.4), layout="constrained")
figure.get_layout_engine().set(w_pad=0.05, h_pad=0.04, hspace=0.07)
for ax, (_, title, draw) in zip(axes, panels):
    draw(ax)
    ax.set_title(title, fontsize=9.2, pad=3)
save_chart(figure, "vim3_deployment_results_v3")

with plt.rc_context({"font.size": 16}):
    for name, title, draw in panels:
        figure, ax = plt.subplots(figsize=(5.5, 5.15))
        figure.subplots_adjust(left=0.13 if name != "memory" else 0.16, right=0.985,
                               top=0.875, bottom=0.19)
        figure.suptitle(title, y=0.991, fontsize=21)
        draw(ax)
        save_chart(figure, f"vim3_{name}")
