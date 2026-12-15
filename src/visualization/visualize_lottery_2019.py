import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]

# Load exact probabilities
matrix = np.loadtxt(
    base_dir / "results" / "lottery_2019_exact.csv",
    delimiter=",",
    skiprows=1
)

# Create figures directory
figures_dir = base_dir / "figures"
figures_dir.mkdir(exist_ok=True)

# Create heatmap
fig, ax = plt.subplots(figsize=(10, 8))

image = ax.imshow(matrix * 100, cmap="Blues")

ax.set_xticks(range(14), labels=range(1, 15))
ax.set_yticks(range(14), labels=range(1, 15))

ax.set_xlabel("Draft Pick")
ax.set_ylabel("Record Rank (1 = Worst)")
ax.set_title("2019 NBA Draft Lottery Probabilities")

# Display probabilities inside cells
for i in range(14):
    for j in range(14):
        value = matrix[i, j] * 100

        if value > 0:
            ax.text(
                j, i, f"{value:.1f}",
                ha="center",
                va="center",
                fontsize=8,
                color="white" if value > 50 else "black"
            )

fig.colorbar(image, ax=ax, label="Probability (%)")

plt.tight_layout()

# Save figures for the research paper
plt.savefig(figures_dir / "lottery_2019_heatmap.pdf")
plt.show()
