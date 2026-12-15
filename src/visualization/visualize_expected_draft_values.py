import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"
figures_dir = base_dir / "figures"

figures_dir.mkdir(exist_ok=True)

# Load expected and marginal draft rewards
expected = {}
marginal = {}

for year in [2019, 2027]:
    expected[year] = np.genfromtxt(
        results_dir / f"expected_draft_values_{year}.csv",
        delimiter=",",
        names=True
    )

    marginal[year] = np.genfromtxt(
        results_dir / f"marginal_draft_values_{year}.csv",
        delimiter=",",
        names=True
    )

# Valuation specifications
specifications = {
    "Empirical": "Full Sample",
    "Early_Era": "2000–2010",
    "Modern_Era": "2011–2022",
    "Isotonic": "Isotonic"
}

print("Expected and marginal draft reward data loaded.")

# Figure 1: Expected draft rewards
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

for ax, year in zip(axes, [2019, 2027]):
    data = expected[year]
    positions = data["Position"]

    for field, label in specifications.items():
        ax.plot(
            positions,
            data[field],
            marker="o",
            markersize=4,
            linewidth=2 if field == "Empirical" else 1.5,
            linestyle="-" if field == "Empirical" else "--",
            label=label
        )

    ax.set_title(f"{year} Lottery Mechanism")
    ax.set_xlabel(
        "Standings Rank" if year == 2019
        else "Eligibility Index"
    )
    ax.set_ylabel("Expected Draft Value (Win Shares)")
    ax.set_xticks(positions)
    ax.grid(alpha=0.25)
    ax.legend()

    if year == 2027:
        for boundary in [3.5, 10.5, 14.5]:
            ax.axvline(
                boundary,
                color="gray",
                linestyle=":",
                alpha=0.7
            )

# Use common vertical scale
lower = min(ax.get_ylim()[0] for ax in axes)
upper = max(ax.get_ylim()[1] for ax in axes)

for ax in axes:
    ax.set_ylim(lower, upper)

fig.suptitle("Expected Draft Rewards by Lottery Mechanism")
fig.tight_layout()

fig.savefig(
    figures_dir / "expected_draft_values.pdf",
    bbox_inches="tight"
)

plt.close(fig)

# Figure 2: Marginal draft rewards
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for ax, year in zip(axes, [2019, 2027]):
    data = marginal[year]
    positions = np.arange(len(data))

    labels = [
        f"{int(a)}/{int(b)}"
        for a, b in zip(
            data["Lower_Position"],
            data["Higher_Position"]
        )
    ]

    # Grouped bars for discrete standings transitions
    bar_width = 0.19

    for i, (field, label) in enumerate(specifications.items()):
        offset = (i - 1.5) * bar_width

        ax.bar(
            positions + offset,
            data[field],
            width=bar_width,
            label=label
        )

    ax.axhline(0, color="black", linewidth=1)

    ax.set_title(f"{year} Lottery Mechanism")
    ax.set_xlabel(
        "Standings Boundary" if year == 2019
        else "Eligibility Index Boundary"
    )
    ax.set_ylabel("Marginal Draft Reward (Win Shares)")
    ax.set_xticks(positions)
    ax.set_xticklabels(labels, rotation=45)
    ax.grid(alpha=0.25)
    ax.legend()

# Use common vertical scale
lower = min(ax.get_ylim()[0] for ax in axes)
upper = max(ax.get_ylim()[1] for ax in axes)

for ax in axes:
    ax.set_ylim(lower, upper)

fig.suptitle("Marginal Draft Rewards Across Adjacent Positions")
fig.tight_layout()

fig.savefig(
    figures_dir / "marginal_draft_values.pdf",
    bbox_inches="tight"
)

plt.close(fig)

# Figure 3: Marginal draft reward uncertainty
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for ax, year in zip(axes, [2019, 2027]):
    data = marginal[year]
    positions = np.arange(len(data))

    labels = [
        f"{int(a)}/{int(b)}"
        for a, b in zip(
            data["Lower_Position"],
            data["Higher_Position"]
        )
    ]

    estimates = data["Empirical"]
    lower = data["CI_Lower"]
    upper = data["CI_Upper"]

    # Pointwise bootstrap confidence intervals
    ax.vlines(
        positions,
        lower,
        upper,
        color="steelblue",
        linewidth=1.5
    )

    ax.scatter(
        positions,
        estimates,
        color="steelblue",
        s=30,
        zorder=3,
        label="Empirical Estimate"
    )

    ax.scatter(
        positions,
        lower,
        marker="_",
        color="steelblue"
    )

    ax.scatter(
        positions,
        upper,
        marker="_",
        color="steelblue"
    )

    ax.axhline(
        0,
        color="black",
        linewidth=1,
        label="Zero Marginal Reward"
    )

    ax.set_title(f"{year} Lottery Mechanism")
    ax.set_xlabel(
        "Standings Boundary" if year == 2019
        else "Eligibility Index Boundary"
    )
    ax.set_ylabel("Marginal Draft Reward (Win Shares)")
    ax.set_xticks(positions)
    ax.set_xticklabels(labels, rotation=45)
    ax.grid(alpha=0.25)
    ax.legend()

# Use common vertical scale
lower = min(ax.get_ylim()[0] for ax in axes)
upper = max(ax.get_ylim()[1] for ax in axes)

for ax in axes:
    ax.set_ylim(lower, upper)

fig.suptitle(
    "Marginal Draft Rewards with 95% Bootstrap Confidence Intervals"
)

fig.tight_layout()

fig.savefig(
    figures_dir / "marginal_draft_uncertainty.pdf",
    bbox_inches="tight"
)

plt.close(fig)

print("\nFigures generated successfully:")
print("expected_draft_values.pdf")
print("marginal_draft_values.pdf")
print("marginal_draft_uncertainty.pdf")
