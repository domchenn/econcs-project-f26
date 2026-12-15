import numpy as np
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"

# Load exact lottery probability matrices
lottery_2019 = np.loadtxt(
    results_dir / "lottery_2019_exact.csv",
    delimiter=",",
    skiprows=1
)

lottery_2027 = np.loadtxt(
    results_dir / "lottery_2027_exact.csv",
    delimiter=",",
    skiprows=1
)

# Validate lottery probability matrices
assert lottery_2019.shape == (14, 14)
assert lottery_2027.shape == (16, 16)

for lottery in [lottery_2019, lottery_2027]:
    assert np.all(np.isfinite(lottery))
    assert np.all(lottery >= 0)
    assert np.allclose(lottery.sum(axis=0), 1)
    assert np.allclose(lottery.sum(axis=1), 1)

print("2019 lottery matrix shape:", lottery_2019.shape)
print("2027 lottery matrix shape:", lottery_2027.shape)

# Load draft-pick valuation estimates
valuation_data = np.genfromtxt(
    results_dir / "draft_pick_values.csv",
    delimiter=",",
    names=True
)

picks = valuation_data["Pick"].astype(int)

assert np.array_equal(picks, np.arange(1, 17))

# Alternative valuation specifications
valuations = {
    "Empirical": valuation_data["Empirical_Mean"],
    "Early_Era": valuation_data["Early_Era_Mean"],
    "Modern_Era": valuation_data["Modern_Era_Mean"],
    "Isotonic": valuation_data["Isotonic_Value"]
}

for values in valuations.values():
    assert values.shape == (16,)
    assert np.all(np.isfinite(values))

print("\nValuation specifications:")

for name, values in valuations.items():
    print(name, np.round(values, 4))

# Calculate expected draft rewards under each mechanism
expected_2019 = {}
expected_2027 = {}

for name, values in valuations.items():
    expected_2019[name] = lottery_2019 @ values[:14]
    expected_2027[name] = lottery_2027 @ values

# Validate expected draft rewards
for name, values in valuations.items():

    assert expected_2019[name].shape == (14,)
    assert expected_2027[name].shape == (16,)

    assert np.isclose(
        expected_2019[name].sum(),
        values[:14].sum()
    )

    assert np.isclose(
        expected_2027[name].sum(),
        values.sum()
    )

print("\nExpected draft reward validation passed.")

# Display 2019 expected draft rewards
print("\n2019 Expected Draft Rewards:")

print(
    f"{'Rank':>4} "
    f"{'Empirical':>12} "
    f"{'Early Era':>12} "
    f"{'Modern Era':>12} "
    f"{'Isotonic':>12}"
)

for i in range(14):
    print(
        f"{i + 1:4d} "
        f"{expected_2019['Empirical'][i]:12.4f} "
        f"{expected_2019['Early_Era'][i]:12.4f} "
        f"{expected_2019['Modern_Era'][i]:12.4f} "
        f"{expected_2019['Isotonic'][i]:12.4f}"
    )

# Display 2027 expected draft rewards
print("\n2027 Expected Draft Rewards:")

print(
    f"{'Index':>5} "
    f"{'Empirical':>12} "
    f"{'Early Era':>12} "
    f"{'Modern Era':>12} "
    f"{'Isotonic':>12}"
)

for i in range(16):
    print(
        f"{i + 1:5d} "
        f"{expected_2027['Empirical'][i]:12.4f} "
        f"{expected_2027['Early_Era'][i]:12.4f} "
        f"{expected_2027['Modern_Era'][i]:12.4f} "
        f"{expected_2027['Isotonic'][i]:12.4f}"
    )

# Calculate marginal draft rewards across adjacent positions
marginal_2019 = {}
marginal_2027 = {}

for name in valuations:
    marginal_2019[name] = (
        expected_2019[name][:-1]
        - expected_2019[name][1:]
    )

    marginal_2027[name] = (
        expected_2027[name][:-1]
        - expected_2027[name][1:]
    )

# Validate dimensions and telescoping sums
for name in valuations:
    assert marginal_2019[name].shape == (13,)
    assert marginal_2027[name].shape == (15,)

    assert np.isclose(
        marginal_2019[name].sum(),
        expected_2019[name][0]
        - expected_2019[name][-1]
    )

    assert np.isclose(
        marginal_2027[name].sum(),
        expected_2027[name][0]
        - expected_2027[name][-1]
    )

# Display marginal rewards
for year, marginal_values in [
    (2019, marginal_2019),
    (2027, marginal_2027)
]:
    print(f"\n{year} Marginal Draft Rewards:")

    print(
        f"{'Boundary':>8} "
        f"{'Empirical':>12} "
        f"{'Early Era':>12} "
        f"{'Modern Era':>12} "
        f"{'Isotonic':>12}"
    )

    for i in range(len(marginal_values["Empirical"])):
        boundary = f"{i + 1}/{i + 2}"

        print(
            f"{boundary:>8} "
            f"{marginal_values['Empirical'][i]:12.4f} "
            f"{marginal_values['Early_Era'][i]:12.4f} "
            f"{marginal_values['Modern_Era'][i]:12.4f} "
            f"{marginal_values['Isotonic'][i]:12.4f}"
        )

# Load bootstrap draft-pick valuations
bootstrap_values = np.loadtxt(
    results_dir / "draft_value_bootstrap.csv",
    delimiter=",",
    skiprows=1
)

num_bootstrap = bootstrap_values.shape[0]

assert bootstrap_values.shape == (10000, 16)
assert np.all(np.isfinite(bootstrap_values))

print("\nBootstrap valuation matrix:",
      bootstrap_values.shape)

# Propagate valuation uncertainty through lottery matrices
bootstrap_expected_2019 = (
    bootstrap_values[:, :14] @ lottery_2019.T
)

bootstrap_expected_2027 = (
    bootstrap_values @ lottery_2027.T
)

# Validate dimensions
assert bootstrap_expected_2019.shape == (
    num_bootstrap, 14
)

assert bootstrap_expected_2027.shape == (
    num_bootstrap, 16
)

# Validate conservation of total draft value
assert np.allclose(
    bootstrap_expected_2019.sum(axis=1),
    bootstrap_values[:, :14].sum(axis=1)
)

assert np.allclose(
    bootstrap_expected_2027.sum(axis=1),
    bootstrap_values.sum(axis=1)
)

print("\nBootstrap expected reward matrices:")
print("2019:", bootstrap_expected_2019.shape)
print("2027:", bootstrap_expected_2027.shape)

# Calculate marginal rewards for every bootstrap sample
bootstrap_marginal_2019 = (
    bootstrap_expected_2019[:, :-1]
    - bootstrap_expected_2019[:, 1:]
)

bootstrap_marginal_2027 = (
    bootstrap_expected_2027[:, :-1]
    - bootstrap_expected_2027[:, 1:]
)

assert bootstrap_marginal_2019.shape == (
    num_bootstrap, 13
)

assert bootstrap_marginal_2027.shape == (
    num_bootstrap, 15
)

# Validate zero differences within 2027 categories
within_category_indices = [
    i for i in range(15)
    if i not in [2, 9, 13]
]

assert np.allclose(
    bootstrap_marginal_2027[:, within_category_indices],
    0
)

print("\nBootstrap marginal reward matrices:")
print("2019:", bootstrap_marginal_2019.shape)
print("2027:", bootstrap_marginal_2027.shape)

# Summarize bootstrap distributions
def summarize_bootstrap(samples):
    lower = np.percentile(samples, 2.5, axis=0)
    upper = np.percentile(samples, 97.5, axis=0)
    standard_error = np.std(samples, axis=0, ddof=1)

    return lower, upper, standard_error


# Expected reward uncertainty
expected_lower_2019, expected_upper_2019, expected_se_2019 = (
    summarize_bootstrap(bootstrap_expected_2019)
)

expected_lower_2027, expected_upper_2027, expected_se_2027 = (
    summarize_bootstrap(bootstrap_expected_2027)
)

# Marginal reward uncertainty
marginal_lower_2019, marginal_upper_2019, marginal_se_2019 = (
    summarize_bootstrap(bootstrap_marginal_2019)
)

marginal_lower_2027, marginal_upper_2027, marginal_se_2027 = (
    summarize_bootstrap(bootstrap_marginal_2027)
)

# Display bootstrap marginal reward uncertainty
for year, marginal, lower, upper, se in [
    (
        2019,
        marginal_2019["Empirical"],
        marginal_lower_2019,
        marginal_upper_2019,
        marginal_se_2019
    ),
    (
        2027,
        marginal_2027["Empirical"],
        marginal_lower_2027,
        marginal_upper_2027,
        marginal_se_2027
    )
]:
    print(f"\n{year} Bootstrap Marginal Draft Rewards:")

    print(
        f"{'Boundary':>8} "
        f"{'Estimate':>10} "
        f"{'Lower':>10} "
        f"{'Upper':>10} "
        f"{'Std Err':>10}"
    )

    for i in range(len(marginal)):
        boundary = f"{i + 1}/{i + 2}"

        print(
            f"{boundary:>8} "
            f"{marginal[i]:10.4f} "
            f"{lower[i]:10.4f} "
            f"{upper[i]:10.4f} "
            f"{se[i]:10.4f}"
        )

print("\nBootstrap uncertainty propagation completed.")

# Export expected draft rewards and marginal draft rewards
for (
    year,
    expected,
    marginal,
    expected_lower,
    expected_upper,
    expected_se,
    marginal_lower,
    marginal_upper,
    marginal_se
) in [
    (
        2019,
        expected_2019,
        marginal_2019,
        expected_lower_2019,
        expected_upper_2019,
        expected_se_2019,
        marginal_lower_2019,
        marginal_upper_2019,
        marginal_se_2019
    ),
    (
        2027,
        expected_2027,
        marginal_2027,
        expected_lower_2027,
        expected_upper_2027,
        expected_se_2027,
        marginal_lower_2027,
        marginal_upper_2027,
        marginal_se_2027
    )
]:

    num_positions = len(expected["Empirical"])
    positions = np.arange(1, num_positions + 1)

    # Expected draft rewards
    expected_results = np.column_stack((
        positions,
        expected["Empirical"],
        expected["Early_Era"],
        expected["Modern_Era"],
        expected["Isotonic"],
        expected_lower,
        expected_upper,
        expected_se
    ))

    expected_header = (
        "Position,"
        "Empirical,"
        "Early_Era,"
        "Modern_Era,"
        "Isotonic,"
        "CI_Lower,"
        "CI_Upper,"
        "Bootstrap_SE"
    )

    np.savetxt(
        results_dir / f"expected_draft_values_{year}.csv",
        expected_results,
        delimiter=",",
        header=expected_header,
        comments="",
        fmt=["%d"] + ["%.8f"] * 7
    )

    # Marginal draft rewards
    marginal_results = np.column_stack((
        positions[:-1],
        positions[1:],
        marginal["Empirical"],
        marginal["Early_Era"],
        marginal["Modern_Era"],
        marginal["Isotonic"],
        marginal_lower,
        marginal_upper,
        marginal_se
    ))

    marginal_header = (
        "Lower_Position,"
        "Higher_Position,"
        "Empirical,"
        "Early_Era,"
        "Modern_Era,"
        "Isotonic,"
        "CI_Lower,"
        "CI_Upper,"
        "Bootstrap_SE"
    )

    np.savetxt(
        results_dir / f"marginal_draft_values_{year}.csv",
        marginal_results,
        delimiter=",",
        header=marginal_header,
        comments="",
        fmt=["%d", "%d"] + ["%.8f"] * 7
    )

    print(f"\n{year} results exported successfully.")

print("\nAll expected and marginal draft rewards exported.")
