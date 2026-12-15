# Draft-Pick Valuation

## Objective

Estimate the expected future player production associated with each draft position and incorporate these estimates into the game-theoretic analysis of NBA lottery mechanisms.

## Data Sources

- Basketball Reference historical draft and advanced player statistics.
- Dataset repository: https://github.com/sumitrodatta/bball-reference-datasets
- Date accessed: December 15, 2026.
- Source files: `Draft Pick History.csv` and `Advanced.csv`.

## Sample Construction

- Draft cohorts: 2000–2022.
- Draft positions: 1–16.
- Evaluation horizon: Four seasons immediately following each draft.
- Total observations: 368 players across 23 draft cohorts.
- Player production metric: Cumulative Win Shares.

Player records are matched using unique player IDs and season-ending years. For players who appeared on multiple teams in a season, aggregate season records are used to prevent double-counting.

Players without NBA appearances during their evaluation window receive zero Win Shares for those seasons. Negative Win Shares are retained.

## Empirical Valuation

The baseline value of draft position k is the historical mean four-year cumulative Win Shares of players selected at that position.

Additional descriptive statistics include the median, sample standard deviation, and standard error.

Selected results:

| Pick | Mean Win Shares |   95% Bootstrap CI |
| ---- | --------------: | -----------------: |
| 1    |         21.6652 | [16.3826, 27.1436] |
| 2    |         12.6217 |  [9.5174, 16.1783] |
| 3    |         18.3391 | [14.3434, 22.2565] |
| 10   |          9.6261 |  [6.2826, 13.1786] |
| 16   |          6.2478 |   [3.8696, 8.9609] |

## Bootstrap Methodology

- Number of bootstrap samples: 10,000.
- Random seed: 42.
- Sampling unit: Entire draft cohort.
- Sampling method: Sampling with replacement.
- Confidence intervals: 2.5th and 97.5th percentiles.

Resampling complete draft cohorts preserves relationships between player outcomes within the same draft class.

The resulting bootstrap valuation curves will be used to propagate sampling uncertainty through expected lottery values and strategic incentive calculations.

## Historical Era Comparison

The historical sample is divided into two non-overlapping periods:

- Earlier era: 2000–2010 (176 players).
- Modern era: 2011–2022 (192 players).

Separate empirical valuation curves are calculated for each period. Bootstrap confidence intervals are also calculated for differences between the two periods.

The modern sample exhibits lower mean production at several early draft positions and higher mean production at several later positions. However, 15 of the 16 pointwise 95% confidence intervals for era differences contain zero.

These results do not establish a systematic structural change, particularly given multiple comparisons and the relatively small samples.

Both historical periods are retained for robustness analysis.

## Isotonic Regression

Isotonic regression is used to estimate a non-increasing alternative valuation curve.

The economic motivation is that an earlier draft selection provides a larger available choice set under otherwise comparable conditions.

Unlike logarithmic regression, isotonic regression does not impose a predetermined functional form.

Adjacent positions are pooled when their empirical means violate monotonicity. The fitted values satisfy:

v(1) >= v(2) >= ... >= v(16).

The empirical mean remains the primary valuation, while the isotonic estimate serves as a robustness check.

## Methodological Decision

Advanced machine learning and individual player forecasting are excluded from the project scope.

The research objective is to estimate expected draft-pick values and examine lottery-induced strategic incentives, rather than predict individual player performance.

Empirical estimation, statistical uncertainty analysis, and sensitivity testing are prioritized.

## Validation

- Historical valuation matrix: 23 × 16.
- All 368 draft selections accounted for.
- No missing or non-finite matrix entries.
- One player without NBA appearances during the evaluation window: Fran Vázquez (2005, pick 11).
- Aggregate team labels verified against the dataset.
- Bootstrap valuation matrix: 10,000 × 16.
- Isotonic monotonicity verified.
- CSV export dimensions verified.
- All three valuation figures visually inspected.

## Limitations and Future Research

- Win Shares are a proxy for player production, not a direct estimate of incremental team wins or financial surplus.
- Historical estimates may not fully represent future draft cohorts.
- Changes in league conditions, season lengths, and player development may affect comparisons across eras.
- Bootstrap inference assumes exchangeability of cohorts within the relevant sample and does not explicitly address dependence across overlapping performance windows.
- Player production is attributed to the original draft position regardless of subsequent team membership.
- The baseline strategic model assumes teams retain ownership of their own draft picks.
- Draft-pick trades, protections, swap rights, and interteam bargaining are excluded and left for future research.

## Implementation

- `src/valuation/estimate_draft_values.py`
- `src/visualization/visualize_draft_values.py`

## Generated Results

- `results/draft_pick_values.csv`
- `results/historical_draft_values.csv`
- `results/draft_value_bootstrap.csv`

## Generated Figures

- `figures/draft_pick_valuations.pdf`
- `figures/draft_value_era_comparison.pdf`
- `figures/draft_value_era_differences.pdf`

## Next Steps

- Calculate expected draft rewards under both lottery mechanisms.
- Compute marginal benefits of losing across lottery ranks and categories.
- Evaluate dominant strategies and NE.
- Propagate bootstrap uncertainty through strategic incentive calculations.
- Compare mechanism performance across valuation assumptions.

## Reproducing the Results

Required Python packages:

- NumPy
- Matplotlib
- scikit-learn

From the repository root, run:

```bash
python3 -m pip install numpy matplotlib scikit-learn

bash scripts/download_data.sh

python3 src/valuation/estimate_draft_values.py

python3 src/visualization/visualize_draft_values.py
```

Raw third-party datasets and regenerable intermediate valuation files are excluded from version control.

Bootstrap resampling uses a fixed random seed of 42 to support reproducibility.

The original datasets were downloaded on December 15, 2026. Because the upstream repository may be updated over time, future downloads may differ from the original dataset snapshot.

### Original Dataset SHA-256 Checksums

The following checksums identify the original dataset files downloaded
on December 15, 2026.

```text
2730ea9ca01bb2b06e43a1cf21326d784c44d892c3bc05565b9c27f75407a464  data/raw/draft_history.csv
e84b8ac8ddb8ab75395bef890a73bb9dc8e27f56bcebb713b785818e50114fbb  data/raw/player_advanced.csv
```

These checksums allow future researchers to verify whether their
downloaded datasets match the original versions used in this analysis.
