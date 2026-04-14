import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

data = {
    100:  {
        "threads": [1, 2, 3, 4, 256],
        "total":   [89.75, 52.67, 30.89, 23.51, 46.55],
        "avg":     [0.846, 0.971, 0.862, 0.864, 12.0],
    },
    765:  {
        "threads": [1, 2, 3, 4, 256],
        "total":   [136.16, 68.91, 47.10, 36.55, 55.38],
        "avg":     [0.169, 0.169, 0.174, 0.175, 4.0],
    },
    1531: {
        "threads": [1, 2, 3, 4, 256],
        "total":   [185.02, 95.28, 70.30, 57.09, 50.04],
        "avg":     [0.115, 0.116, 0.118, 0.141, 4.4],
    },
}

BLUE  = "#378ADD"
TEAL  = "#1D9E75"
CORAL = "#D85A30"
GRAY  = "#888780"
colors = {100: BLUE, 765: TEAL, 1531: CORAL}

def amdahl(p, n):
    return 1 / ((1 - p) + p / n)

P = 0.964
all_threads = [1, 2, 3, 4, 256]
actual_speedup      = [data[100]["total"][0] / t for t in data[100]["total"]]
theoretical_speedup = [amdahl(P, n) for n in all_threads]

def style_ax(ax, title, xlabel, ylabel):
    ax.set_facecolor("#F5F5F5")
    ax.set_title(title, fontsize=11, fontweight="bold", pad=10, color="#2C2C2A")
    ax.set_xlabel(xlabel, fontsize=9, color="#5F5E5A")
    ax.set_ylabel(ylabel, fontsize=9, color="#5F5E5A")
    ax.tick_params(colors="#888780", labelsize=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#D3D1C7")
    ax.spines["bottom"].set_color("#D3D1C7")
    ax.grid(axis="y", color="#D3D1C7", linewidth=0.6, linestyle="--")
    ax.grid(axis="x", color="#D3D1C7", linewidth=0.6, linestyle="--")
    ax.set_xscale("log", base=2)
    ax.set_xticks(all_threads)
    ax.get_xaxis().set_major_formatter(plt.ScalarFormatter())
    ax.axvspan(32, 512, color=CORAL, alpha=0.04, zorder=0)
    ax.axvline(x=256, color=CORAL, linewidth=0.8, linestyle=":", alpha=0.5)

fig = plt.figure(figsize=(14, 10))
fig.patch.set_facecolor("#FAFAFA")
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.48, wspace=0.35)

ax1 = fig.add_subplot(gs[0, :])
ax2 = fig.add_subplot(gs[1, 0])
ax3 = fig.add_subplot(gs[1, 1])

# --- Chart 1: Total runtime ---
for slices, color in colors.items():
    d = data[slices]
    ax1.plot(d["threads"], d["total"], marker="o", color=color,
             linewidth=2, markersize=6, label=f"{slices} slices")
    ax1.fill_between(d["threads"], d["total"], alpha=0.07, color=color)

style_ax(ax1, "Total runtime vs threads", "Threads (log scale)", "ms")
ax1.legend(frameon=False, fontsize=9, labelcolor="#5F5E5A")
ax1.annotate("threads > slices\n(over-parallelized)", xy=(256, 46.55),
             xytext=(60, 70), fontsize=8, color=CORAL,
             arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0))

# --- Chart 2: Avg slice time ---
for slices, color in colors.items():
    d = data[slices]
    ax2.plot(d["threads"], d["avg"], marker="o", color=color,
             linewidth=2, markersize=6, label=f"{slices} slices")
    ax2.fill_between(d["threads"], d["avg"], alpha=0.07, color=color)

style_ax(ax2, "Avg slice time vs threads", "Threads (log scale)", "ms")
ax2.legend(frameon=False, fontsize=9, labelcolor="#5F5E5A")

# --- Chart 3: Speedup vs Amdahl ---
ax3.plot(all_threads, actual_speedup, marker="o", color=BLUE,
         linewidth=2, markersize=6, label="Actual (100 slices)")
ax3.plot(all_threads, theoretical_speedup, color=GRAY, linewidth=1.5,
         linestyle="--", marker="s", markersize=4, label=f"Amdahl (p={P})")
ax3.annotate("regression:\nmore threads,\nslower runtime", xy=(256, actual_speedup[-1]),
             xytext=(20, 2.8), fontsize=8, color=CORAL,
             arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0))

style_ax(ax3, "Actual speedup vs Amdahl's law", "Threads (log scale)", "Speedup ×")
ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.1f}×"))
ax3.legend(frameon=False, fontsize=8, labelcolor="#5F5E5A")

plt.savefig("benchmark.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.show()