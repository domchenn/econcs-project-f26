import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]

results_dir = base_dir / "results"
figures_dir = base_dir / "figures"

figures_dir.mkdir(parents=True, exist_ok=True)

# Load estimated draft-pick valuations
data = np.genfromtxt(
    results_dir / "draft_pick_values.csv",
    delimiter=",",
    names=True
)

picks = data["Pick"].astype(int)

mean_values = data["Empirical_Mean"]
isotonic_values = data["Isotonic_Value"]

ci_lower = data["CI_Lower"]
ci_upper = data["CI_Upper"]

early_mean = data["Early_Era_Mean"]
modern_mean = data["Modern_Era_Mean"]

era_difference = data["Era_Difference"]
difference_lower = data["Era_Difference_CI_Lower"]
difference_upper = data["Era_Difference_CI_Upper"]

# Validate loaded data
assert np.array_equal(picks, np.arange(1, 17))

assert np.all(ci_lower <= mean_values)
assert np.all(mean_values <= ci_upper)

assert np.all(np.diff(isotonic_values) <= 1e-8)

assert np.allclose(
    era_difference,
    modern_mean - early_mean
)


# Figure 1: Empirical and isotonic draft valuations
fig, ax = plt.subplots(figsize=(9, 5))

ax.errorbar(
    picks,
    mean_values,
    yerr=[
        mean_values - ci_lower,
        ci_upper - mean_values
    ],
    fmt="o",
    capsize=4,
    label="Empirical mean (95% bootstrap CI)"
)

ax.plot(
    picks,
    isotonic_values,
    linestyle="--",
    linewidth=2,
    label="Isotonic valuation"
)

ax.set_title("NBA Draft-Pick Valuations (2000–2022)")
ax.set_xlabel("Draft Position")
ax.set_ylabel("Four-Year Cumulative Win Shares")
ax.set_xticks(picks)

ax.legend()
ax.grid(alpha=0.25)

fig.tight_layout()

fig.savefig(
    figures_dir / "draft_pick_valuations.pdf",
    bbox_inches="tight"
)

plt.close(fig)


# Figure 2: Historical era comparison
fig, ax = plt.subplots(figsize=(9, 5))

ax.plot(
    picks,
    early_mean,
    marker="o",
    label="2000–2010"
)

ax.plot(
    picks,
    modern_mean,
    marker="s",
    label="2011–2022"
)

ax.plot(
    picks,
    mean_values,
    linestyle="--",
    linewidth=1.5,
    label="Full sample (2000–2022)"
)

ax.set_title("NBA Draft-Pick Values Across Historical Eras")
ax.set_xlabel("Draft Position")
ax.set_ylabel("Mean Four-Year Win Shares")
ax.set_xticks(picks)

ax.legend()
ax.grid(alpha=0.25)

fig.tight_layout()

fig.savefig(
    figures_dir / "draft_value_era_comparison.pdf",
    bbox_inches="tight"
)

plt.close(fig)


# Figure 3: Differences between historical eras
fig, ax = plt.subplots(figsize=(9, 5))

ax.errorbar(
    picks,
    era_difference,
    yerr=[
        era_difference - difference_lower,
        difference_upper - era_difference
    ],
    fmt="o",
    capsize=4,
    label="Mean difference (95% bootstrap CI)"
)

ax.axhline(
    y=0,
    linestyle="--",
    linewidth=1
)

ax.set_title("Changes in Draft-Pick Values Across Eras")
ax.set_xlabel("Draft Position")
ax.set_ylabel("Difference in Mean Win Shares")
ax.set_xticks(picks)

ax.legend()
ax.grid(alpha=0.25)

fig.tight_layout()

fig.savefig(
    figures_dir / "draft_value_era_differences.pdf",
    bbox_inches="tight"
)

plt.close(fig)

print("Draft valuation figures generated successfully.")
print("draft_pick_valuations.pdf")
print("draft_value_era_comparison.pdf")
print("draft_value_era_differences.pdf")
