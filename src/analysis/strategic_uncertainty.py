import csv
import numpy as np
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"

# Load bootstrap valuation samples
bootstrap_values = np.loadtxt(
    results_dir / "draft_value_bootstrap.csv",
    delimiter=",",
    skiprows=1
)

assert bootstrap_values.shape == (10000, 16)
assert np.all(np.isfinite(bootstrap_values))

num_bootstrap = len(bootstrap_values)

# Parameters for sensitivity analysis
discount_factors = np.linspace(0, 1, 101)
value_scales = [0.5, 1.0, 2.0]

tolerance = 1e-10

rows = []

for year in [2019, 2027]:

    # Load exact lottery probabilities
    lottery = np.loadtxt(
        results_dir / f"lottery_{year}_exact.csv",
        delimiter=",",
        skiprows=1
    )

    num_positions = lottery.shape[0]

    # Calculate expected rewards for every bootstrap sample
    bootstrap_expected = (
        bootstrap_values[:, :num_positions]
        @ lottery.T
    )

    # Calculate marginal rewards for every bootstrap sample
    bootstrap_marginal = (
        bootstrap_expected[:, :-1]
        - bootstrap_expected[:, 1:]
    )

    assert bootstrap_marginal.shape == (
        num_bootstrap, num_positions - 1
    )

    print(
        f"{year} bootstrap marginal matrix:",
        bootstrap_marginal.shape
    )

        # Evaluate strategic classifications
    for r in range(1, num_positions):

        marginal_samples = bootstrap_marginal[:, r - 1]

        for value_scale in value_scales:
            for delta in discount_factors:

                discounted_benefits = (
                    delta * value_scale * marginal_samples
                )

                # Classify each bootstrap sample
                tank = discounted_benefits > 1 + tolerance

                compete = discounted_benefits < 1 - tolerance

                indifferent = ~(tank | compete)

                tank_share = np.mean(tank)
                compete_share = np.mean(compete)
                indifferent_share = np.mean(indifferent)

                assert np.isclose(
                    tank_share
                    + compete_share
                    + indifferent_share,
                    1
                )

                rows.append({
                    "Mechanism": year,
                    "Losing_Position": r,
                    "Winning_Position": r + 1,
                    "Discount_Factor": round(float(delta), 2),
                    "Value_Scale": value_scale,
                    "Bootstrap_Tank_Share": tank_share,
                    "Bootstrap_Compete_Share": compete_share,
                    "Bootstrap_Indifferent_Share": indifferent_share
                })

# Validate structural properties
for row in rows:

    # Teams that ignore future rewards always compete
    if row["Discount_Factor"] == 0:
        assert row["Bootstrap_Compete_Share"] == 1

    # Within-category 2027 transitions
    if row["Mechanism"] == 2027:

        if row["Losing_Position"] not in [3, 10, 14]:

            assert row["Bootstrap_Compete_Share"] == 1
            assert row["Bootstrap_Tank_Share"] == 0

# Export strategic uncertainty results
output_path = results_dir / "strategic_uncertainty.csv"

with open(output_path, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=list(rows[0].keys())
    )

    writer.writeheader()
    writer.writerows(rows)

print("\nStrategic uncertainty validation passed.")
print(f"Parameter configurations: {len(rows)}")
print(f"Bootstrap classifications: {len(rows) * num_bootstrap:,}")
print(f"Exported: {output_path.name}")
