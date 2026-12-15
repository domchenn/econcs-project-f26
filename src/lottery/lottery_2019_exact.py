import numpy as np
from itertools import permutations
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]

ranks = np.arange(1, 15)

weights = np.array([
    140, 140, 140, 125, 105, 90, 75,
    60, 45, 30, 20, 15, 10, 5
])

probabilities = weights / weights.sum()

# Initialize exact probability matrix
exact_matrix = np.zeros((14, 14))

# Enumerate every possible ordered top-four outcome
for top_four in permutations(ranks, 4):
    outcome_probability = 1.0
    remaining_weight = weights.sum()

    # Calculate the probability of this specific outcome
    for rank in top_four:
        outcome_probability *= weights[rank - 1] / remaining_weight
        remaining_weight -= weights[rank - 1]

    # Assign remaining picks by record
    remaining = [r for r in ranks if r not in top_four]
    draft_order = list(top_four) + remaining

    # Accumulate probabilities
    for pick, rank in enumerate(draft_order, start=1):
        exact_matrix[rank - 1, pick - 1] += outcome_probability

# Display results
print("Exact draft-pick probability matrix (%):")
print(np.round(exact_matrix * 100, 2))

# Validate results
assert np.allclose(exact_matrix.sum(axis=1), 1)
assert np.allclose(exact_matrix.sum(axis=0), 1)
assert np.allclose(exact_matrix[:, 0], probabilities)

print("All exact enumeration validation checks passed.")

# Save results
results_dir = base_dir / "results"
results_dir.mkdir(exist_ok=True)

np.savetxt(
    results_dir / "lottery_2019_exact.csv",
    exact_matrix,
    delimiter=",",
    fmt="%.8f",
    header=",".join(f"Pick_{k}" for k in ranks),
    comments=""
)

# Compare exact and Monte Carlo probabilities
monte_carlo_matrix = np.loadtxt(
    results_dir / "lottery_2019_monte_carlo.csv",
    delimiter=",",
    skiprows=1
)

absolute_error = np.abs(exact_matrix - monte_carlo_matrix)

print("Mean absolute error:", absolute_error.mean())
print("Maximum absolute error:", absolute_error.max())
