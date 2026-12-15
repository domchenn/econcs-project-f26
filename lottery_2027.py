import numpy as np
from pathlib import Path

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

# Simulate one constrained 2027 lottery
def simulate_lottery():
    remaining = list(teams)
    draft_order = []
    relegated = {1, 2, 3}

    for pick in range(1, 17):

        # Identify unselected relegated teams
        remaining_relegated = [
            team for team in remaining
            if team in relegated
        ]

        eligible = remaining.copy()

        # Enforce the top-12 restriction
        if pick <= 12:
            slots_left = 13 - pick

            if len(remaining_relegated) == slots_left:
                eligible = remaining_relegated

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
        remaining.remove(selected)

    return np.array(draft_order)


# Test the pick-floor restriction
for _ in range(1000):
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
