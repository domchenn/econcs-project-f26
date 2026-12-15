import numpy as np
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]

num_teams = 16

weights = np.array([
    2, 2, 2,
    3, 3, 3, 3, 3, 3, 3,
    2, 2, 2, 2,
    1, 1
])

num_states = 2 ** num_teams

# Probability of reaching each subset of selected teams
dp = np.zeros(num_states)
dp[0] = 1.0

# Exact team-pick probability matrix
probability_matrix = np.zeros((16, 16))

print("Number of possible states:", num_states)
print("Initial state probability:", dp[0])

# Compute exact probabilities using subset DP
for mask in range(num_states):

    if dp[mask] == 0:
        continue

    # Identify teams that have not been selected
    remaining = [
        team for team in range(num_teams)
        if not (mask & (1 << team))
    ]

    if not remaining:
        continue

    # Determine the current draft pick
    pick = num_teams - len(remaining) + 1

    # Identify remaining bottom-three teams
    remaining_relegated = [
        team for team in remaining
        if team < 3
    ]

    eligible = remaining.copy()

    # Enforce the top-12 restriction
    if pick <= 12:
        slots_left = 13 - pick

        if len(remaining_relegated) == slots_left:
            eligible = remaining_relegated

    # Total weight of eligible teams
    total_weight = sum(weights[team] for team in eligible)

    for team in eligible:

        # Probability of this transition
        transition_probability = (
            dp[mask] * weights[team] / total_weight
        )

        # New state after selecting this team
        new_mask = mask | (1 << team)

        # Accumulate probability of reaching the new state
        dp[new_mask] += transition_probability

        # Accumulate team-pick probability
        probability_matrix[team, pick - 1] += transition_probability

print("\nExact 2027 lottery probability matrix (%):")
print(np.round(probability_matrix * 100, 2))

print("\nFinal state probability:", dp[-1])

# Validate exact probability matrix
assert np.isclose(dp[-1], 1)
assert np.allclose(probability_matrix.sum(axis=1), 1)
assert np.allclose(probability_matrix.sum(axis=0), 1)
assert np.all(probability_matrix[:3, 12:] == 0)
assert np.allclose(probability_matrix[:, 0],
                   weights / weights.sum())

# Validate symmetry within eligibility categories
for start, end in [(0, 3), (3, 10), (10, 14), (14, 16)]:
    assert np.allclose(
        probability_matrix[start:end],
        probability_matrix[start]
    )

print("All exact probability validation checks passed.")

# Compare exact and Monte Carlo probabilities
monte_carlo_matrix = np.loadtxt(
    base_dir / "results" / "lottery_2027_monte_carlo.csv",
    delimiter=",",
    skiprows=1
)

absolute_error = np.abs(
    probability_matrix - monte_carlo_matrix
)

print("\nMonte Carlo comparison:")
print("Mean absolute error:", absolute_error.mean())
print("Maximum absolute error:", absolute_error.max())

assert np.all(absolute_error < 0.005)

print("Monte Carlo comparison passed.")

# Export exact probability matrix
results_dir = base_dir / "results"
results_dir.mkdir(exist_ok=True)

header = ",".join(
    f"Pick_{pick}" for pick in range(1, 17)
)

np.savetxt(
    results_dir / "lottery_2027_exact.csv",
    probability_matrix,
    delimiter=",",
    header=header,
    comments="",
    fmt="%.8f"
)

print("2027 exact probability matrix saved to CSV.")
