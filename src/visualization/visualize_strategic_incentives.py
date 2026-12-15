import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"
figures_dir = base_dir / "figures"

figures_dir.mkdir(exist_ok=True)

# Load strategic uncertainty results
uncertainty = np.genfromtxt(
    results_dir / "strategic_uncertainty.csv",
    delimiter=",",
    names=True
)

# Load expected draft rewards
expected = {}

for year in [2019, 2027]:

    expected[year] = np.genfromtxt(
        results_dir / f"expected_draft_values_{year}.csv",
        delimiter=",",
        names=True
    )

discount_factors = np.linspace(0, 1, 101)

print("Strategic analysis data loaded.")

# Figure 1: Optimal strategic decisions
fig, axes = plt.subplots(
    1, 2, figsize=(14, 6),
    sharey=True
)

strategy_colors = ListedColormap([
    "steelblue",
    "lightgray",
    "indianred"
])

for ax, year in zip(axes, [2019, 2027]):

    values = expected[year]["Empirical"]

    marginal = values[:-1] - values[1:]

    num_boundaries = len(marginal)

    # Calculate discounted marginal draft benefits
    incentives = (
        discount_factors[:, None]
        * marginal[None, :]
    )

    # 0 = Compete, 1 = Indifferent, 2 = Tank
    decisions = np.zeros_like(incentives)

    decisions[np.isclose(
        incentives, 1, atol=1e-10, rtol=0
    )] = 1

    decisions[incentives > 1 + 1e-10] = 2

    ax.imshow(
        decisions,
        origin="lower",
        aspect="auto",
        interpolation="nearest",
        cmap=strategy_colors,
        vmin=0,
        vmax=2,
        extent=[
            0.5, num_boundaries + 0.5,
            -0.005, 1.005
        ]
    )

    ax.set_xticks(
        np.arange(1, num_boundaries + 1)
    )

    ax.set_xticklabels([
        f"{r}/{r + 1}"
        for r in range(1, num_boundaries + 1)
    ], rotation=45)

    ax.set_xlabel(
        "Standings Boundary" if year == 2019
        else "Eligibility Index Boundary"
    )

    ax.set_title(f"{year} Lottery Mechanism")
    ax.set_ylim(0, 1)

axes[0].set_ylabel("Discount Factor")

legend_elements = [
    Patch(facecolor="steelblue", label="Compete"),
    Patch(facecolor="lightgray", label="Indifferent"),
    Patch(facecolor="indianred", label="Tank")
]

fig.legend(
    handles=legend_elements,
    loc="lower center",
    ncol=3
)

fig.suptitle(
    "Optimal Strategies Across Lottery Boundaries\n"
    "Empirical Valuation, Value Scale = 1"
)

fig.tight_layout(rect=[0, 0.07, 1, 0.93])

fig.savefig(
    figures_dir / "strategic_incentives.pdf",
    bbox_inches="tight"
)

plt.close(fig)

# Figure 2: Bootstrap strategic uncertainty
fig, axes = plt.subplots(
    1, 2, figsize=(14, 6),
    sharey=True
)

for ax, year in zip(axes, [2019, 2027]):

    data = uncertainty[
        (uncertainty["Mechanism"] == year)
        & (uncertainty["Value_Scale"] == 1.0)
    ]

    num_boundaries = (
        13 if year == 2019 else 15
    )

    heatmap = np.zeros((
        len(discount_factors),
        num_boundaries
    ))

    for r in range(1, num_boundaries + 1):

        boundary_data = data[
            data["Losing_Position"] == r
        ]

        boundary_data = np.sort(
            boundary_data,
            order="Discount_Factor"
        )

        assert len(boundary_data) == 101

        assert np.allclose(
            boundary_data["Discount_Factor"],
            discount_factors
        )

        heatmap[:, r - 1] = (
            boundary_data["Bootstrap_Tank_Share"]
        )

    image = ax.imshow(
        heatmap,
        origin="lower",
        aspect="auto",
        interpolation="nearest",
        cmap="YlOrRd",
        vmin=0,
        vmax=1,
        extent=[
            0.5, num_boundaries + 0.5,
            -0.005, 1.005
        ]
    )

    ax.set_xticks(
        np.arange(1, num_boundaries + 1)
    )

    ax.set_xticklabels([
        f"{r}/{r + 1}"
        for r in range(1, num_boundaries + 1)
    ], rotation=45)

    ax.set_xlabel(
        "Standings Boundary" if year == 2019
        else "Eligibility Index Boundary"
    )

    ax.set_title(f"{year} Lottery Mechanism")
    ax.set_ylim(0, 1)

axes[0].set_ylabel("Discount Factor")

fig.subplots_adjust(
    left=0.07,
    right=0.88,
    bottom=0.15,
    top=0.83,
    wspace=0.15
)

cbar = fig.colorbar(
    image,
    ax=axes,
    fraction=0.035,
    pad=0.03
)

cbar.set_label(
    "Bootstrap Share Supporting Tanking"
)

fig.suptitle(
    "Robustness of Tanking Incentives\n"
    "10,000 Bootstrap Valuation Samples, Value Scale = 1"
)

fig.savefig(
    figures_dir / "equilibrium_uncertainty.pdf",
    bbox_inches="tight"
)

plt.close(fig)

# Figure 3: Equilibrium competitive effort
import csv

with open(
    results_dir / "payoff_matrices.csv",
    newline=""
) as file:

    payoff_data = list(csv.DictReader(file))

# Use comparable scenario labels
scenarios = [
    "3/4 Boundary",
    "5/6 Boundary",
    "9/10 Boundary",
    "10/11 Boundary",
    "Asymmetric Incentives"
]

fig, axes = plt.subplots(
    1, 2, figsize=(13, 5),
    sharey=True
)

for ax, year in zip(axes, [2019, 2027]):

    positions = np.arange(len(scenarios))
    bar_width = 0.24

    for i, delta in enumerate([0.5, 0.8, 1.0]):

        efforts = []
        lower_errors = []
        upper_errors = []

        for scenario in scenarios:

            matches = [
                row for row in payoff_data
                if int(row["Mechanism"]) == year
                and row["Scenario"] == scenario
                and row["Valuation"] == "Empirical"
                and np.isclose(
                    float(row["Discount_Factor"]),
                    delta
                )
                and row["Is_NE"] == "True"
            ]

            assert len(matches) >= 1

            equilibrium_efforts = [
                float(row["League_Effort"])
                for row in matches
            ]

            lower = min(equilibrium_efforts)
            upper = max(equilibrium_efforts)

            midpoint = (lower + upper) / 2

            efforts.append(midpoint)
            lower_errors.append(midpoint - lower)
            upper_errors.append(upper - midpoint)

        ax.bar(
            positions + (i - 1) * bar_width,
            efforts,
            width=bar_width,
            yerr=[lower_errors, upper_errors],
            capsize=3,
            label=f"Discount = {delta}"
        )

    ax.set_xticks(positions)

    ax.set_xticklabels([
        "3/4", "5/6", "9/10",
        "10/11", "Asymmetric"
    ])

    ax.set_xlabel("Hypothetical Game Scenario")
    ax.set_title(f"{year} Lottery Mechanism")

    ax.set_ylim(0, 1.12)

    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])

    ax.grid(axis="y", alpha=0.25)
    ax.legend()

axes[0].set_ylabel("Equilibrium Competitive Effort")

fig.suptitle(
    "Equilibrium Effort in Representative Games\n"
    "Empirical Valuation, Value Scale = 1"
)

fig.tight_layout()

fig.savefig(
    figures_dir / "equilibrium_effort.pdf",
    bbox_inches="tight"
)

plt.close(fig)

print("\nFigures generated successfully:")
print("strategic_incentives.pdf")
print("equilibrium_uncertainty.pdf")
print("equilibrium_effort.pdf")
