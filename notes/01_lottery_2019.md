# 01 — 2019 NBA Draft Lottery

## Objective

Compute the full probability distribution of draft picks for each lottery rank under the 2019–2026 NBA draft lottery mechanism and investigate its implications for tanking incentives.

## Methodology

### Monte Carlo Simulation

- Simulate 100,000 draft lotteries using weighted sampling without replacement.
- Randomly determine the first four picks using official lottery weights.
- Assign the remaining picks in reverse standings order.
- Use a fixed random seed of 42 for reproducibility.

### Exact Enumeration

- Enumerate all 24,024 possible ordered outcomes of the first four lottery picks.
- Calculate each outcome's probability using conditional weighted probabilities.
- Assign the remaining ten picks according to record rank.
- Accumulate outcome probabilities into a 14 × 14 probability matrix.

Both methods assume no tied-record adjustments. Exact enumeration is deterministic and does not introduce sampling error.

## Validation

All validation checks passed:

- Every row and column of both probability matrices sums to 1.
- Exact first-pick probabilities match the official lottery weights.
- Simulated first-pick probabilities closely match the official odds.

| Monte Carlo Error      | Probability | Percentage Points |
| ---------------------- | ----------: | ----------------: |
| Mean absolute error    |  0.00027163 |           0.02716 |
| Maximum absolute error |  0.00231724 |           0.23172 |

The close agreement supports the accuracy of our Monte Carlo implementation.

## Results

[View the exact lottery probability heatmap](../figures/lottery_2019_heatmap.pdf)

### Exact Probabilities for the Three Worst Teams

| Draft Pick | Rank 1 | Rank 2 | Rank 3 |
| ---------- | -----: | -----: | -----: |
| 1          | 14.00% | 14.00% | 14.00% |
| 2          | 13.42% | 13.42% | 13.42% |
| 3          | 12.75% | 12.75% | 12.75% |
| 4          | 11.97% | 11.97% | 11.97% |
| 5          | 47.86% | 27.84% | 14.84% |
| 6          |     0% | 20.02% | 26.00% |
| 7          |     0% |     0% |  7.02% |

### Observations

- The three worst teams have identical probabilities of receiving each of the first four picks but different distributions over later picks.
- The worst team has a 47.86% probability of receiving pick 5 and cannot fall any further.
- The second- and third-worst teams can fall to picks 6 and 7, respectively.
- Teams can only improve upon their original record rank by winning one of the first four lottery draws.
- Teams with better records generally become increasingly likely to retain their original draft positions, producing the darker diagonal toward the bottom-right corner of the heatmap.
- The tenth-worst team has a 65.90% probability of retaining pick 10, while the fourteenth-worst team has a 97.59% probability of retaining pick 14.
- Blank heatmap cells represent impossible outcomes. Cells labeled 0.0 represent small positive probabilities rounded to one decimal place.

## Implications for Tanking

The 2019 lottery reform equalizes first-pick odds among the three worst teams without equalizing their full draft-pick distributions.

Assuming earlier picks are more valuable, teams may still benefit from finishing with a worse record because it provides greater protection against receiving later picks.

This demonstrates why our model must account for expected draft value across every possible pick rather than focusing exclusively on first-pick odds.

However, the probability distributions alone do not establish whether tanking is optimal. This depends on draft-pick valuations and how teams weigh current success against future success.

## Modeling Decisions and Limitations

- Use the exact probability matrix for subsequent calculations under the 2019 mechanism.
- Retain Monte Carlo simulation as a validation benchmark and as preparation for more computationally demanding mechanisms.
- Tied-record adjustments are not yet modeled.
- Draft-pick values have not yet been estimated.
- Equilibrium behavior has not yet been calculated.

## Next Steps

- Implement the 2027 lottery mechanism.
- Compare probability distributions across both mechanisms.
- Estimate draft-pick values.
- Calculate expected draft value by record rank.
- Evaluate tanking incentives and Nash equilibria.

## Related Files

- `src/lottery/lottery_2019.py`
- `src/lottery/lottery_2019_exact.py`
- `src/visualization/visualize_lottery_2019.py`
- `results/lottery_2019_monte_carlo.csv`
- `results/lottery_2019_exact.csv`
- `figures/lottery_2019_heatmap.pdf`

## Remaining external validation

The exact and Monte Carlo implementations agree under standard untied weights. External validation remains: compare the full exact matrix with official untied pick-probability tables, then test realized historical lotteries using the actual odds and tie rules for each year. Because each year produces only one joint lottery outcome, historical frequencies are a noisy check rather than a substitute for exact enumeration. These results validate allocation probabilities, not team effort or tanking behavior.

Next: implement and validate the 2027 mechanism, estimate historical draft-value curves with chronological holdout, then compare mechanisms in matched historical and synthetic states.
