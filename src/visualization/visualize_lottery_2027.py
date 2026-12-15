import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]

# Load probability matrix
probabilities = np.loadtxt(
    base_dir / "results" / "lottery_2027_exact.csv",
    delimiter=",",
    skiprows=1
)

percentages = probabilities * 100

# Create heatmap
fig, ax = plt.subplots(figsize=(13, 11))

im = ax.imshow(
    percentages,
    cmap="Blues",
    vmin=0,
    vmax=percentages.max()
)

# Axis labels
ax.set_xticks(np.arange(16))
ax.set_yticks(np.arange(16))

ax.set_xticklabels(np.arange(1, 17))
ax.set_yticklabels(np.arange(1, 17))

ax.set_xlabel("Draft Pick")
ax.set_ylabel("Team ID")
ax.set_title("2027 NBA Draft Lottery - Exact Baseline Probabilities")

# Annotate nonzero probabilities
for i in range(16):
    for j in range(16):
        value = percentages[i, j]

        if value > 0:
            ax.text(
                j, i, f"{value:.1f}",
                ha="center",
                va="center",
                fontsize=8,
                color="white" if value > percentages.max() / 2
                else "black"
            )

# Separate eligibility categories
for boundary in [2.5, 9.5, 13.5]:
    ax.axhline(boundary, color="black", linewidth=1.2)

fig.colorbar(im, ax=ax, label="Probability (%)")

fig.tight_layout()

# Export figure
figures_dir = base_dir / "figures"
figures_dir.mkdir(exist_ok=True)

fig.savefig(
    figures_dir / "lottery_2027_exact_heatmap.pdf",
    bbox_inches="tight"
)

plt.close(fig)

print("2027 lottery heatmap saved.")
