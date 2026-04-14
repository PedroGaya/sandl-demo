import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

data = {
    100:  {"total": [89.75, 52.67, 30.89, 23.51], "avg": [0.846, 0.971, 0.862, 0.864]},
    765:  {"total": [136.16, 68.91, 47.10, 36.55], "avg": [0.169, 0.169, 0.174, 0.175]},
    1531: {"total": [185.02, 95.28, 70.30, 57.09], "avg": [0.115, 0.116, 0.118, 0.141]},
}

threads = [1, 2, 3, 4]
BLUE  = "#378ADD"
TEAL  = "#1D9E75"
CORAL = "#D85A30"
GRAY  = "#888780"

colors = {100: BLUE, 765: TEAL, 1531: CORAL}

def amdahl(p, n):
    return 1 / ((1 - p) + p / n)

P = 0.964
actual_speedup = [data[100]["total"][0] / data[100]["total"][n - 1] for n in threads]
theoretical_speedup = [amdahl(P, n) for n in threads]

fig = plt.figure(figsize=(13, 9))
fig.patch.set_facecolor("#FAFAFA")

gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.45, wspace=0.35)

ax1 = fig.add_subplot(gs[0, :])   # full-width top
ax2 = fig.add_subplot(gs[1, 0])   # bottom left
ax3 = fig.add_subplot(gs[1, 1])   # bottom right

def style_ax(ax, title, xlabel, ylabel):
    ax.set_facecolor("#F5F5F5")
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10, color="#2C2C2A")
    ax.set_xlabel(xlabel, fontsize=10, color="#5F5E5A")
    ax.set_ylabel(ylabel, fontsize=10, color="#5F5E5A")
    ax.tick_params(colors="#888780", labelsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#D3D1C7")
    ax.spines["bottom"].set_color("#D3D1C7")
    ax.grid(axis="y", color="#D3D1C7", linewidth=0.6, linestyle="--")
    ax.set_xticks(threads)

# --- Chart 1: Total runtime ---
for slices, color in colors.items():
    ax1.plot(threads, data[slices]["total"], marker="o", color=color,
             linewidth=2, markersize=6, label=f"{slices} slices")
    ax1.fill_between(threads, data[slices]["total"], alpha=0.07, color=color)

style_ax(ax1, "Total runtime vs threads", "Threads", "ms")
ax1.legend(frameon=False, fontsize=9, labelcolor="#5F5E5A")

# --- Chart 2: Avg slice time ---
for slices, color in colors.items():
    ax2.plot(threads, data[slices]["avg"], marker="o", color=color,
             linewidth=2, markersize=6, label=f"{slices} slices")
    ax2.fill_between(threads, data[slices]["avg"], alpha=0.07, color=color)

style_ax(ax2, "Avg slice time vs threads", "Threads", "ms")
ax2.legend(frameon=False, fontsize=9, labelcolor="#5F5E5A")

# --- Chart 3: Speedup vs Amdahl ---
ax3.plot(threads, actual_speedup, marker="o", color=BLUE,
         linewidth=2, markersize=6, label="Actual (100 slices)")
ax3.plot(threads, theoretical_speedup, color=GRAY, linewidth=1.5,
         linestyle="--", marker="s", markersize=5, label=f"Amdahl (p={P})")

style_ax(ax3, "Actual speedup vs Amdahl's law", "Threads", "Speedup ×")
ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.1f}×"))
ax3.legend(frameon=False, fontsize=9, labelcolor="#5F5E5A")

plt.savefig("benchmark.png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
plt.show()