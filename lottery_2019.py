import numpy as np

ranks = np.arange(1, 15)

weights = np.array([
    140, 140, 140, 125, 105, 90, 75,
    60, 45, 30, 20, 15, 10, 5
])

probabilities = weights / weights.sum()

print(probabilities)
print(probabilities.sum())

def simulate_lottery():
    top_four = np.random.choice(
        ranks,
        size=4,
        replace=False,
        p=probabilities
    )

    remaining = [r for r in ranks if r not in top_four]

    draft_order = np.concatenate((top_four, remaining))

    return draft_order

print(simulate_lottery())
