"""Line-plot template following the Princeton figure guide (Plots section).

Landscape shape, Arial (falls back to Helvetica, then DejaVu Sans), round tick
values set by hand, faint dashed grid, text sized close to caption size, vector
PDF with tight bounding box. Replace the data and labels; keep the conventions.

Usage: python3 plot_template.py  ->  plot_template.pdf (and .png preview)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Single-column width in a two-column template (e.g., CVPR) is about 3.25 in.
# Use about 6.75 in for full width. Keep width > height.
FIG_W, FIG_H = 3.25, 2.1
COLORS = ["#1b76d2", "#dc8969", "#483e8c"]  # recommended in the guide
TICK, LABEL, LEGEND = 8, 9, 8                # pt; close to a 9 pt caption

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "pdf.fonttype": 42,   # embed TrueType so text stays editable/selectable
    "ps.fonttype": 42,
})

x = [1, 2, 4, 8, 16, 32]
series = {
    "ours": [62.0, 68.5, 73.8, 77.6, 80.1, 81.4],
    "baseline": [55.2, 60.1, 65.0, 69.3, 73.0, 75.8],
}
markers = ["-^", "-v", "-o"]

fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
pos = range(len(x))  # evenly spaced categories for log-scaled x values
for (name, ys), c, mk in zip(series.items(), COLORS, markers):
    ax.plot(pos, ys, mk, color=c, lw=2.2, ms=6, label=name)

ax.set_xticks(list(pos), [str(v) for v in x])
ax.set_yticks([55, 60, 65, 70, 75, 80])  # round values, set by hand
ax.tick_params(labelsize=TICK)
ax.set_xlabel("training compute (GPU days)", fontsize=LABEL)
ax.set_ylabel("top-1 accuracy (%)", fontsize=LABEL)
ax.grid(True, ls="--", lw=0.6, color="#b0b0b0")
ax.set_axisbelow(True)
ax.legend(loc="lower right", fontsize=LEGEND, framealpha=1, edgecolor="#d0d0d0")

fig.tight_layout(pad=0.1)
fig.savefig("plot_template.pdf", bbox_inches="tight", pad_inches=0.01)
fig.savefig("plot_template.png", dpi=200, bbox_inches="tight", pad_inches=0.01)
print("wrote plot_template.pdf")
