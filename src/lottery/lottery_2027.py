import numpy as np
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]

np.random.seed(42)

teams = np.arange(1, 17)

weights = np.array([
    2, 2, 2,                # Three worst teams
    3, 3, 3, 3, 3, 3, 3,   # Other non-Play-In teams
    2, 2, 2, 2,             # 9-10 Play-In seeds
    1, 1                    # 7-8 Play-In game losers
])

probabilities = weights / weights.sum()

assert weights.sum() == 37
assert np.isclose(probabilities.sum(), 1)

print("Initial lottery probabilities:")
print(np.round(probabilities * 100, 2))

# Historical draft positions
previous_picks = {}
two_years_ago_picks = {}

def is_eligible(team, pick):
    previous = previous_picks.get(team, 17)
    two_years_ago = two_years_ago_picks.get(team, 17)

    # Cannot receive first overall in consecutive drafts
    if pick == 1 and previous == 1:
        return False

    # Cannot receive top-five picks in three consecutive drafts
    if pick <= 5 and previous <= 5 and two_years_ago <= 5:
        return False

    return True

# Simulate one constrained 2027 lottery
def simulate_lottery():
    remaining_teams = list(teams)
    draft_order = []
    relegated = {1, 2, 3}

    for pick in range(1, 17):

        # Identify unselected relegated teams
        remaining_teams_relegated = [
            team for team in remaining_teams
            if team in relegated
        ]
        
        eligible = [
            team for team in remaining_teams
            if is_eligible(team, pick)
        ]

        # Enforce the top-12 restriction
        if pick <= 12:
            slots_left = 13 - pick

            if len(remaining_teams_relegated) == slots_left:
                eligible = [
                    team for team in remaining_teams_relegated
                    if is_eligible(team, pick)
                ]
                
        if not eligible:
            raise ValueError(f"No eligible teams for pick {pick}")

        # Calculate probabilities among eligible teams
        eligible_weights = np.array([
            weights[team - 1] for team in eligible
        ])

        eligible_probabilities = (
            eligible_weights / eligible_weights.sum()
        )

        # Draw the next team
        selected = np.random.choice(
            eligible,
            p=eligible_probabilities
        )

        draft_order.append(selected)
        remaining_teams.remove(selected)

    return np.array(draft_order)


# Test the pick-floor restriction
for i in range(1000):
    draft_order = simulate_lottery()

    assert len(set(draft_order)) == 16
    assert all(team in draft_order[:12] for team in [1, 2, 3])

print("All pick-floor validation checks passed.")


draft_order = simulate_lottery()

print("Draft order:", draft_order)

# Check positions of the three worst teams
for team in [1, 2, 3]:
    pick = np.where(draft_order == team)[0][0] + 1
    print(f"Team {team} received pick {pick}")

# Test historical draft restrictions
previous_picks[1] = 1
two_years_ago_picks[1] = 3

assert not is_eligible(1, 1)
assert not is_eligible(1, 5)
assert is_eligible(1, 6)
assert is_eligible(2, 1)

print("All historical eligibility checks passed.")

# Reset hypothetical draft history after testing
previous_picks.clear()
two_years_ago_picks.clear()

# Test integrated lottery restrictions
previous_picks[1] = 1
two_years_ago_picks[1] = 3

for i in range(1000):
    draft_order = simulate_lottery()

    assert len(set(draft_order)) == 16
    assert all(team in draft_order[:12] for team in [1, 2, 3])

    # Team 1 cannot receive a top-five pick
    assert 1 not in draft_order[:5]

print("All combined restriction checks passed.")

previous_picks.clear()
two_years_ago_picks.clear()

# Monte Carlo simulation
num_simulations = 100_000
counts = np.zeros((16, 16), dtype=int)

np.random.seed(42)

for i in range(num_simulations):
    draft_order = simulate_lottery()

    for pick, team in enumerate(draft_order):
        counts[team - 1, pick] += 1

probability_matrix = counts / num_simulations

print("\n2027 lottery probability matrix (%):")
print(np.round(probability_matrix * 100, 2))

# Validate the probability matrix
assert np.allclose(probability_matrix.sum(axis=1), 1)
assert np.allclose(probability_matrix.sum(axis=0), 1)
assert np.all(probability_matrix[:3, 12:] == 0)

# Compare simulated first-pick probabilities to theoretical values
first_pick_error = np.abs(
    probability_matrix[:, 0] - probabilities
)

assert np.all(first_pick_error < 0.005)

print("\nAll probability matrix validation checks passed.")
print("Maximum first-pick probability error:",
      first_pick_error.max())

# Export probability matrix
results_dir = base_dir / "results"
results_dir.mkdir(exist_ok=True)

header = ",".join(
    f"Pick_{pick}" for pick in range(1, 17)
)

np.savetxt(
    results_dir / "lottery_2027_monte_carlo.csv",
    probability_matrix,
    delimiter=",",
    header=header,
    comments="",
    fmt="%.8f"
)

print("2027 probability matrix saved to CSV.")
