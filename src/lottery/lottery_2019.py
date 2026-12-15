from pathlib import Path
import numpy as np

base_dir = Path(__file__).resolve().parents[2]

np.random.seed(42)

ranks = np.arange(1, 15)

weights = np.array([
    140, 140, 140, 125, 105, 90, 75,
    60, 45, 30, 20, 15, 10, 5
])

probabilities = weights / weights.sum()


# Simulate one draft lottery
def simulate_lottery():
    top_four = np.random.choice(
        ranks,
        size=4,
        replace=False,
        p=probabilities
    )

    remaining_teams = [r for r in ranks if r not in top_four]

    draft_order = np.concatenate((top_four, remaining_teams))

    return draft_order


# Run Monte Carlo simulations
num_simulations = 100_000
counts = np.zeros((14, 14), dtype=int)

for i in range(num_simulations):
    draft_order = simulate_lottery()

    for pick, rank in enumerate(draft_order, start=1):
        counts[rank - 1, pick - 1] += 1


# Construct probability matrix
probability_matrix = counts / num_simulations

print("Draft-pick probability matrix (%):")
print(np.round(probability_matrix * 100, 1))


# Validate simulation results
print("Row sums:", probability_matrix.sum(axis=1))
print("Column sums:", probability_matrix.sum(axis=0))
print("Simulated first-pick odds:", probability_matrix[:, 0])
print("Official first-pick odds:", probabilities)

assert np.allclose(probability_matrix.sum(axis=1), 1)
assert np.allclose(probability_matrix.sum(axis=0), 1)
assert np.allclose(probability_matrix[:, 0], probabilities, atol=0.005)

print("All validation checks passed.")

# Save simulation results
results_dir = base_dir / "results"
results_dir.mkdir(exist_ok=True)

np.savetxt(
    results_dir / "lottery_2019_monte_carlo.csv",
    probability_matrix,
    delimiter=",",
    fmt="%.8f",
    header=",".join(f"Pick_{k}" for k in ranks),
    comments=""
)
