import csv
import re
import numpy as np
from pathlib import Path
from collections import defaultdict
from sklearn.isotonic import IsotonicRegression

base_dir = Path(__file__).resolve().parents[2]

# Historical draft cohorts
start_year = 2000
end_year = 2022

# Number of seasons following each draft
horizon = 4

# Number of draft positions to evaluate
num_picks = 16

# Bootstrap parameters
num_bootstrap = 10000
rng = np.random.default_rng(42)

# Load draft history
with open(base_dir / "data/raw/draft_history.csv") as file:
    draft_history = list(csv.DictReader(file))

# Load advanced player statistics
with open(base_dir / "data/raw/player_advanced.csv") as file:
    player_stats = list(csv.DictReader(file))

print("Draft records:", len(draft_history))
print("Player statistics records:", len(player_stats))

# Group NBA statistics by player and season
season_stats = defaultdict(list)

for row in player_stats:
    if row["lg"] != "NBA":
        continue

    player_id = row["player_id"]
    season = int(row["season"])

    season_stats[(player_id, season)].append(row)

print("Unique player-season combinations:", len(season_stats))

# Inspect historical season coverage
season_counts = defaultdict(int)

for player_id, season in season_stats:
    season_counts[season] += 1

print("\nRecent season coverage:")

for season in range(2020, 2028):
    print(season, season_counts[season])


# Calculate a player's Win Shares for one season
def get_season_ws(player_id, season):
    rows = season_stats.get((player_id, season), [])

    # No NBA appearances during this season
    if not rows:
        return 0.0

    # Only one statistics record
    if len(rows) == 1:
        return float(rows[0]["ws"])

    # Identify combined statistics for traded players
    aggregate_rows = [
        row for row in rows
        if row["team"] == "TOT"
        or re.fullmatch(r"\d+TM", row["team"])
    ]

    # Use combined statistics when available
    if aggregate_rows:
        assert len(aggregate_rows) == 1
        return float(aggregate_rows[0]["ws"])

    # Otherwise, sum individual team records
    assert len({row["team"] for row in rows}) == len(rows)

    return sum(float(row["ws"]) for row in rows)


# Construct historical valuation matrix
num_years = end_year - start_year + 1

# Rows represent draft years
# Columns represent draft positions
historical_values = np.full(
    (num_years, num_picks),
    np.nan
)

players_without_appearances = 0

for row in draft_history:
    if row["lg"] != "NBA":
        continue

    draft_year = int(row["season"])

    if not start_year <= draft_year <= end_year:
        continue

    pick = int(row["overall_pick"])
    player_id = row["player_id"]

    if not 1 <= pick <= num_picks:
        continue

    assert player_id

    seasons = range(
        draft_year + 1,
        draft_year + horizon + 1
    )

    total_ws = sum(
        get_season_ws(player_id, season)
        for season in seasons
    )

    if not any(
        (player_id, season) in season_stats
        for season in seasons
    ):
        players_without_appearances += 1

    year_index = draft_year - start_year
    pick_index = pick - 1

    # Ensure each draft selection appears only once
    assert np.isnan(
        historical_values[year_index, pick_index]
    )

    historical_values[year_index, pick_index] = total_ws

# Validate the completed matrix
assert historical_values.shape == (23, 16)
assert np.all(np.isfinite(historical_values))

print("\nHistorical valuation matrix shape:",
      historical_values.shape)

print("Total draft selections:",
      historical_values.size)

print("Players without NBA appearances:",
      players_without_appearances)

print("\nHistorical valuation matrix:")
print(np.round(historical_values, 2))

# Additional data validation
print("\nPlayers with no NBA appearances in evaluation window:")

for row in draft_history:
    if row["lg"] != "NBA":
        continue

    draft_year = int(row["season"])

    if not start_year <= draft_year <= end_year:
        continue

    pick = int(row["overall_pick"])

    if not 1 <= pick <= num_picks:
        continue

    player_id = row["player_id"]

    seasons = range(
        draft_year + 1,
        draft_year + horizon + 1
    )

    if not any(
        (player_id, season) in season_stats
        for season in seasons
    ):
        print(draft_year, pick, row["player"], player_id)

# Inspect team labels for players with multiple records
multiple_team_labels = set()

for rows in season_stats.values():
    if len(rows) > 1:
        for row in rows:
            multiple_team_labels.add(row["team"])

print("\nTeam labels in multi-record seasons:")
print(sorted(multiple_team_labels))

# Calculate descriptive statistics
picks = np.arange(1, num_picks + 1)

mean_values = np.mean(historical_values, axis=0)
median_values = np.median(historical_values, axis=0)

std_values = np.std(
    historical_values,
    axis=0,
    ddof=1
)

standard_errors = std_values / np.sqrt(num_years)

print("\nDraft-pick descriptive statistics:")

print(
    f"{'Pick':>4} "
    f"{'Mean':>8} "
    f"{'Median':>8} "
    f"{'Std Dev':>8} "
    f"{'Std Err':>8}"
)

for i in range(num_picks):
    print(
        f"{picks[i]:4d} "
        f"{mean_values[i]:8.4f} "
        f"{median_values[i]:8.4f} "
        f"{std_values[i]:8.4f} "
        f"{standard_errors[i]:8.4f}"
    )

# Compare non-overlapping historical periods
draft_years = np.arange(start_year, end_year + 1)

early_era = historical_values[draft_years <= 2010]
modern_era = historical_values[draft_years >= 2011]

assert early_era.shape == (11, 16)
assert modern_era.shape == (12, 16)

early_mean = np.mean(early_era, axis=0)
modern_mean = np.mean(modern_era, axis=0)

era_difference = modern_mean - early_mean

print("\nHistorical era comparison:")

print(
    f"{'Pick':>4} "
    f"{'2000-2022':>10} "
    f"{'2000-2010':>10} "
    f"{'2011-2022':>10} "
    f"{'Difference':>10}"
)

for i in range(num_picks):
    print(
        f"{picks[i]:4d} "
        f"{mean_values[i]:10.4f} "
        f"{early_mean[i]:10.4f} "
        f"{modern_mean[i]:10.4f} "
        f"{era_difference[i]:10.4f}"
    )

# Bootstrap confidence intervals for expected draft values

# Sample entire draft cohorts with replacement
bootstrap_indices = rng.integers(
    0,
    num_years,
    size=(num_bootstrap, num_years)
)

# Calculate mean draft values for each bootstrap sample
bootstrap_values = np.mean(
    historical_values[bootstrap_indices],
    axis=1
)

assert bootstrap_values.shape == (
    num_bootstrap,
    num_picks
)

# Calculate 95% percentile confidence intervals
ci_lower = np.percentile(
    bootstrap_values,
    2.5,
    axis=0
)

ci_upper = np.percentile(
    bootstrap_values,
    97.5,
    axis=0
)

bootstrap_se = np.std(
    bootstrap_values,
    axis=0,
    ddof=1
)

print("\nBootstrap confidence intervals:")

print(
    f"{'Pick':>4} "
    f"{'Mean':>8} "
    f"{'Lower':>8} "
    f"{'Upper':>8} "
    f"{'Boot SE':>8}"
)

for i in range(num_picks):
    print(
        f"{picks[i]:4d} "
        f"{mean_values[i]:8.4f} "
        f"{ci_lower[i]:8.4f} "
        f"{ci_upper[i]:8.4f} "
        f"{bootstrap_se[i]:8.4f}"
    )

print("\nBootstrap matrix shape:",
      bootstrap_values.shape)

# Bootstrap historical era comparisons
early_indices = rng.integers(
    0,
    len(early_era),
    size=(num_bootstrap, len(early_era))
)

modern_indices = rng.integers(
    0,
    len(modern_era),
    size=(num_bootstrap, len(modern_era))
)

early_bootstrap = np.mean(
    early_era[early_indices],
    axis=1
)

modern_bootstrap = np.mean(
    modern_era[modern_indices],
    axis=1
)

# Difference in estimated draft values
bootstrap_difference = (
    modern_bootstrap - early_bootstrap
)

difference_lower = np.percentile(
    bootstrap_difference,
    2.5,
    axis=0
)

difference_upper = np.percentile(
    bootstrap_difference,
    97.5,
    axis=0
)

print("\nBootstrap era differences:")

print(
    f"{'Pick':>4} "
    f"{'Difference':>12} "
    f"{'Lower':>10} "
    f"{'Upper':>10}"
)

for i in range(num_picks):
    print(
        f"{picks[i]:4d} "
        f"{era_difference[i]:12.4f} "
        f"{difference_lower[i]:10.4f} "
        f"{difference_upper[i]:10.4f}"
    )

# Monotonic draft-pick valuation
isotonic_model = IsotonicRegression(
    increasing=False
)

isotonic_values = isotonic_model.fit_transform(
    picks,
    mean_values
)

# Validate non-increasing draft values
assert np.all(
    np.diff(isotonic_values) <= 1e-10
)

print("\nIsotonic draft-pick valuations:")

print(
    f"{'Pick':>4} "
    f"{'Empirical':>10} "
    f"{'Isotonic':>10}"
)

for i in range(num_picks):
    print(
        f"{picks[i]:4d} "
        f"{mean_values[i]:10.4f} "
        f"{isotonic_values[i]:10.4f}"
    )

# Export valuation results
results_dir = base_dir / "results"
results_dir.mkdir(parents=True, exist_ok=True)

valuation_results = np.column_stack((
    picks,
    mean_values,
    median_values,
    std_values,
    standard_errors,
    ci_lower,
    ci_upper,
    bootstrap_se,
    early_mean,
    modern_mean,
    era_difference,
    difference_lower,
    difference_upper,
    isotonic_values
))

valuation_header = (
    "Pick,"
    "Empirical_Mean,"
    "Median,"
    "Std_Dev,"
    "Std_Error,"
    "CI_Lower,"
    "CI_Upper,"
    "Bootstrap_SE,"
    "Early_Era_Mean,"
    "Modern_Era_Mean,"
    "Era_Difference,"
    "Era_Difference_CI_Lower,"
    "Era_Difference_CI_Upper,"
    "Isotonic_Value"
)

np.savetxt(
    results_dir / "draft_pick_values.csv",
    valuation_results,
    delimiter=",",
    header=valuation_header,
    comments="",
    fmt=["%d"] + ["%.8f"] * 13
)

# Export individual historical observations
historical_results = np.column_stack((
    draft_years,
    historical_values
))

historical_header = "Draft_Year," + ",".join(
    f"Pick_{pick}" for pick in picks
)

np.savetxt(
    results_dir / "historical_draft_values.csv",
    historical_results,
    delimiter=",",
    header=historical_header,
    comments="",
    fmt=["%d"] + ["%.8f"] * num_picks
)

# Export bootstrap valuation samples
bootstrap_header = ",".join(
    f"Pick_{pick}" for pick in picks
)

np.savetxt(
    results_dir / "draft_value_bootstrap.csv",
    bootstrap_values,
    delimiter=",",
    header=bootstrap_header,
    comments="",
    fmt="%.8f"
)

print("\nValuation results exported successfully.")
print("draft_pick_values.csv")
print("historical_draft_values.csv")
print("draft_value_bootstrap.csv")
