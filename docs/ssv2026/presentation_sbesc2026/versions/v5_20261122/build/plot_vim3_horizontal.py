"""Paper Fig. 2 (docs/ssv2026/plot_images.py) re-laid out as three panels side by side.

Same data, colours and panels as the paper figure; only the layout changes.
    python build/plot_vim3_horizontal.py   ->  figures/vim3_deployment_results_horizontal.{pdf,png}
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "figures"
plt.rcParams.update({"font.family": "serif", "font.size": 9, "pdf.fonttype": 42, "ps.fonttype": 42})

backends = ["Float32", "QNN\ncertified\n(int64)", "QNN\ncompact\n(int16)"]
accuracy = [90.36, 90.24, 90.24]
median_latency = [21.99, 31.68, 27.94]
p95_latency = [22.13, 31.85, 28.08]
rss = [1856, 3132, 1260]
colors = ["#4C78A8", "#E45756", "#72B7B2"]
x = np.arange(3)

fig, axes = plt.subplots(1, 3, figsize=(10, 2.9))

ax = axes[0]
bars = ax.bar(x, accuracy, color=colors, edgecolor="black", linewidth=0.6)
ax.set_ylim(89.5, 90.5)
ax.set_ylabel("Accuracy (%)")
for b, v in zip(bars, accuracy):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{v:.2f}%", ha="center", va="bottom", fontsize=8)
ax.set_title("(a) Classification accuracy", loc="left", fontsize=9)

ax = axes[1]
w = 0.34
b1 = ax.bar(x - w / 2, median_latency, w, label="Median", color="#4C78A8", edgecolor="black", linewidth=0.6)
b2 = ax.bar(x + w / 2, p95_latency, w, label="P95", color="#F2CF5B", edgecolor="black", linewidth=0.6, hatch="//")
ax.set_ylim(0, 42)
ax.set_ylabel("Latency (ms)")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.4, f"{b.get_height():.1f}", ha="center",
                va="bottom", fontsize=7)
ax.legend(frameon=False, loc="upper left", ncol=2, fontsize=8, handlelength=1.4)
ax.set_title("(b) Inference latency", loc="left", fontsize=9)

ax = axes[2]
bars = ax.bar(x, rss, color=colors, edgecolor="black", linewidth=0.6)
ax.set_ylim(0, 3600)
ax.set_ylabel("Peak RSS (KiB)")
for b, v in zip(bars, rss):
    ax.text(b.get_x() + b.get_width() / 2, v + 50, f"{v:,}", ha="center", va="bottom", fontsize=8)
ax.set_title("(c) Memory usage", loc="left", fontsize=9)

for ax in axes:
    ax.set_xticks(x)
    ax.set_xticklabels(backends, fontsize=8)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.0)
OUT.mkdir(exist_ok=True)
fig.savefig(OUT / "vim3_deployment_results_horizontal.pdf", bbox_inches="tight")
fig.savefig(OUT / "vim3_deployment_results_horizontal.png", dpi=300, bbox_inches="tight")
print("wrote", OUT / "vim3_deployment_results_horizontal.pdf")
