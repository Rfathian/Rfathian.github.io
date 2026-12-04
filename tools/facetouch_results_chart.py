"""Results chart for the face-touch project page (PLOS ONE 2023, Table 2).

Plots only aggregate numbers printed in the paper. Usage:
    python tools/facetouch_results_chart.py OUT.png
"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SURF, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8984", "#e4e3df"
COL = {"Sensitivity": "#2a78d6", "Precision": "#eb6834", "Accuracy": "#1baf7a"}
K = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21]
# Table 2: leave-one-subject-out averages, per k.
CONTROLLED = {"Sensitivity": [87, 83, 88, 94, 87, 82, 76, 75, 75, 71],
              "Precision": [86, 78, 91, 93, 90, 95, 94, 96, 96, 95],
              "Accuracy": [80, 82, 83, 88, 87, 87, 87, 88, 88, 85]}
NATURAL = {"Sensitivity": [95, 92, 90, 86, 85, 92, 84, 82, 81, 77],
           "Precision": [94, 94, 94, 94, 94, 95, 95, 95, 95, 96],
           "Accuracy": [95, 92, 90, 86, 85, 92, 84, 82, 81, 77]}

plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": MUTED, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False, "font.family": "DejaVu Sans"})
fig, axes = plt.subplots(1, 2, figsize=(11, 3.9), sharey=True, gridspec_kw=dict(wspace=0.08))
for ax, (title, tab) in zip(axes, (("Controlled trials (six gestures, lab)", CONTROLLED),
                                   ("Natural trials (20 min of daily life)", NATURAL))):
    same = tab["Sensitivity"] == tab["Accuracy"]
    for name, vals in tab.items():
        ls = "--" if (same and name == "Sensitivity") else "-"
        ax.plot(K, vals, ls, marker="o", color=COL[name], lw=2, ms=6, mec=SURF, mew=1.5, label=name,
                zorder=3 if name == "Sensitivity" else 2)
        if same and name == "Accuracy":
            continue
        label = "Sensitivity = Accuracy" if (same and name == "Sensitivity") else name
        ax.text(K[-1] + 0.5, vals[-1], f"{label} {vals[-1]}%", va="center", fontsize=8.5, color=INK)
    if same:
        ax.text(3, 67, "Table 2 reports identical sensitivity and accuracy here.", fontsize=8,
                color=INK2)
    ax.set_title(title, color=INK, fontsize=11.5)
    ax.set_xticks(K)
    ax.set_xlabel("k (number of neighbours)")
    ax.set_xlim(2, 27)
    ax.set_ylim(65, 100)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("% (leave-one-participant-out average)")
axes[0].legend(loc="lower left", ncol=3)
fig.text(0.995, -0.05, "Values as reported in Fathian et al., PLOS ONE 2023, Table 2 (11 participants).",
         ha="right", fontsize=7.5, color=MUTED)
fig.savefig(sys.argv[1], dpi=200, bbox_inches="tight")
