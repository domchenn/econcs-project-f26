# Expected and Marginal Draft Rewards

This is the earlier draft-reward foundation. Its matrix/valuation calculations
remain reusable. The wins-based strategic condition later in this note belongs
to the original model; the current playoff/draft condition and completed
one-team experiments are in notes 06 and 07. No revised two-team season
analysis is completed.

## Objective

Combine the exact lottery probability matrices with the empirical draft-pick valuation functions to quantify the draft-related incentives created by the 2019 and 2027 lottery mechanisms.

## Methodology

For mechanism M, define the expected draft reward for position r as:

D_M(r) = sum_k q_M(k | r) v(k)

where q_M(k | r) is the probability of receiving pick k and v(k) is its estimated four-year Win Shares value.

Expected rewards are calculated through matrix multiplication using the exact lottery probability matrices.

Four valuation specifications are considered:

- Full-sample empirical valuation (2000–2022).
- Early-era empirical valuation (2000–2010).
- Modern-era empirical valuation (2011–2022).
- Monotonic isotonic valuation.

Define the marginal draft reward across adjacent positions as:

Delta_M(r) = D_M(r) - D_M(r+1)

Positive marginal rewards indicate that occupying the lower-numbered position provides greater expected draft value. Negative rewards indicate the opposite.

These differences become incentives to lose only when the corresponding positions are feasible consequences of winning or losing a game.

## Bootstrap Uncertainty

Propagate all 10,000 cohort-bootstrap valuation samples through both exact lottery probability matrices.

Calculate expected rewards and marginal rewards separately for each bootstrap sample.

Construct pointwise 95% percentile confidence intervals and bootstrap standard errors.

Marginal differences are calculated within each bootstrap sample to preserve dependence between adjacent expected rewards.

The intervals represent historical valuation sampling uncertainty, conditional on the modeled lottery rules and bootstrap assumptions.

## Validation

- Validated lottery matrix dimensions and probability sums.
- Validated valuation dimensions and finite values.
- Verified conservation of total expected draft value.
- Verified marginal reward dimensions and telescoping sums.
- Verified equal expected rewards within 2027 eligibility categories.
- Verified zero within-category marginal rewards across all 10,000 bootstrap samples.
- Verified CSV output dimensions.
- Visually inspected all generated figures.

All validation checks passed.

## 2019 Results

Expected draft rewards generally decline as standings improve.

The empirical valuation produces nonmonotonic expected rewards at some positions because historical draft-pick productivity is itself nonmonotonic.

The isotonic valuation produces monotonically declining expected rewards under the modeled 2019 mechanism.

The largest positive empirical adjacent-position rewards occur at:

- 9/10: 1.2866 WS.
- 10/11: 1.1592 WS.
- 6/7: 0.9676 WS.

Three boundaries have pointwise 95% bootstrap confidence intervals entirely above zero:

| Boundary | Estimate | Lower | Upper |
|---|---:|---:|---:|
| 4/5 | 0.6032 | 0.1626 | 1.0324 |
| 5/6 | 0.7831 | 0.2448 | 1.3279 |
| 6/7 | 0.9676 | 0.3757 | 1.5521 |

The 10/11 boundary is particularly sensitive to valuation assumptions:

- Full sample: 1.1592 WS.
- Early era: 4.6931 WS.
- Modern era: -2.0801 WS.
- Isotonic: 0.6962 WS.

## 2027 Results

Expected rewards are identical within each eligibility category under the modeled baseline without historical eligibility restrictions.

| Category | Empirical | Early Era | Modern Era | Isotonic |
|---|---:|---:|---:|---:|
| 1–3 | 11.4043 | 11.5553 | 11.2659 | 11.3199 |
| 4–10 | 12.0709 | 13.2133 | 11.0238 | 12.0982 |
| 11–14 | 10.9940 | 11.6260 | 10.4147 | 11.0076 |
| 15–16 | 9.3464 | 9.2776 | 9.4095 | 9.3502 |

All 12 within-category boundaries have exactly zero marginal draft reward.

The three between-category boundaries produce:

| Boundary | Estimate | 95% CI |
|---|---:|---|
| 3/4 | -0.6666 | [-1.4580, 0.1838] |
| 10/11 | 1.0769 | [0.7036, 1.4569] |
| 14/15 | 1.6476 | [0.9256, 2.3271] |

The direction of the marginal reward at the 3/4 boundary remains statistically uncertain.

The 10/11 and 14/15 boundaries have positive pointwise confidence intervals.

## Interpretation of Isotonic Valuation

Isotonic regression imposes monotonicity on the value of draft picks, not on the expected reward associated with lottery eligibility positions.

A monotonic draft-pick valuation does not necessarily produce monotonic expected lottery rewards.

Under the modeled 2027 mechanism, the worst three teams receive top-12 protection but have lower first-pick probabilities than teams in the next eligibility category.

The reversal between categories 1–3 and 4–10 persists under the isotonic valuation. Therefore, this reversal is not solely attributable to nonmonotonic empirical draft-pick valuations.

## Preliminary Strategic Implications

The modeled 2027 mechanism eliminates draft-related incentives to lose when winning and losing leave a team in the same eligibility category.

However, marginal draft reward differences persist between categories.

The mechanism may therefore redistribute draft-related incentives rather than eliminate them entirely.

Positive marginal rewards do not automatically imply that tanking is optimal.

The baseline strategic condition is:

delta * Delta > 1

assuming a one-for-one conversion of Win Shares into win-equivalent utility.

The appropriate conversion and discount factors will be investigated through sensitivity analysis.

## Limitations

- The 2019 mechanism uses standings ranks, while the 2027 mechanism uses eligibility indices.
- Adjacent indices are not necessarily feasible transitions caused by a single regular-season game.
- Play-In outcomes and postseason qualification require additional modeling.
- Historical eligibility restrictions are excluded from the 2027 baseline.
- Win Shares are a proxy for future player production, not necessarily incremental team wins.
- Bootstrap intervals are pointwise rather than simultaneous.
- Historical cohort resampling relies on exchangeability assumptions.
- Draft-pick ownership, trades, protections, and swaps are excluded.

## Generated Files

Analysis:
- src/analysis/expected_draft_values.py
- src/visualization/visualize_expected_draft_values.py

Results:
- results/expected_draft_values_2019.csv
- results/expected_draft_values_2027.csv
- results/marginal_draft_values_2019.csv
- results/marginal_draft_values_2027.csv

Figures:
- figures/expected_draft_values.pdf
- figures/marginal_draft_values.pdf
- figures/marginal_draft_uncertainty.pdf

## Reproduction

After generating the lottery matrices and draft-pick valuation samples, run:

```bash
python3 src/analysis/expected_draft_values.py
python3 src/visualization/visualize_expected_draft_values.py
```

## Next Steps

- Construct numerical two-team payoff matrices.
- Calculate best responses, dominant strategies, and NE.
- Derive critical discount factors.
- Propagate valuation uncertainty into strategic classifications.
- Evaluate league objectives and competitive incentives.
- Apply the model to historical team-specific scenarios.
- Consider extensions to season-long strategic decisions.
