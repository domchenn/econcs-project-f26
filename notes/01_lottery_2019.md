# 01 — 2019 NBA Draft Lottery

## Objective

Compute the full probability distribution of draft picks for each lottery rank under the 2019–2026 NBA draft lottery mechanism.

## Methodology

- Simulate 100,000 draft lotteries using weighted sampling without replacement.
- Randomly determine the first four picks.
- Assign the remaining picks in reverse standings order.
- Use a fixed random seed of 42 for reproducibility.
- Assume no tied-record adjustments.

## Results

All validation checks passed. Every row and column of the probability matrix sums to 1, and the simulated first-pick probabilities closely match the official odds.

## Observations

- The worst team has approximately a 14.05% probability of receiving the first pick but a 47.85% probability of receiving the fifth pick.
- Although the three worst teams have identical official first-pick odds, they have different distributions over later picks.
- The worst team cannot fall below pick 5, while the second-worst team cannot fall below pick 6.
- The tenth-worst team has approximately a 65.9% probability of retaining the tenth pick.
- The fourteenth-worst team has approximately a 97.6% probability of retaining the final lottery pick.

## Implications for Tanking

Identical first-pick probabilities do not necessarily imply identical expected draft values. Teams may still benefit from losing because a worse record provides protection against falling to later draft positions.

This motivates calculating expected draft value across the entire probability distribution rather than focusing exclusively on first-pick odds.

We cannot yet determine whether tanking is individually optimal because we have not assigned values to draft positions.

## Limitations

- Monte Carlo results contain sampling error.
- Tied standings are not yet modeled.
- Draft-pick values have not yet been estimated.

## Next Steps

- Calculate exact probabilities through enumeration.
- Compare exact and simulated probabilities.
- Visualize the probability matrix.
- Implement the 2027 lottery mechanism.

## Related Files

- `lottery_2019.py`
- `results/lottery_2019_monte_carlo.csv`

## Exact Enumeration

To validate the Monte Carlo simulation, we enumerated all 24,024 possible ordered outcomes of the first four lottery picks. For each outcome, we calculated its probability using conditional weighted probabilities and assigned the remaining ten picks according to record rank.

Unlike Monte Carlo simulation, exact enumeration is deterministic and does not introduce sampling error.

### Validation Results

All validation checks passed:

- Every row and column sums to 1.
- First-pick probabilities match the official lottery weights.
- Mean absolute error relative to Monte Carlo: 0.00027163 (0.02716 percentage points).
- Maximum absolute error: 0.00231724 (0.23172 percentage points).

### Exact Probabilities for the Three Worst Teams

| Draft pick | Rank 1 | Rank 2 | Rank 3 |
| ---------- | -----: | -----: | -----: |
| 1          | 14.00% | 14.00% | 14.00% |
| 2          | 13.42% | 13.42% | 13.42% |
| 3          | 12.75% | 12.75% | 12.75% |
| 4          | 11.97% | 11.97% | 11.97% |
| 5          | 47.86% | 27.84% | 14.84% |
| 6          |     0% | 20.02% | 26.00% |
| 7          |     0% |     0% |  7.02% |

### Research Implications

- Equalizing the top-four pick probabilities does not equalize expected draft value.
- The worst team has greater protection against receiving a later pick.
- Assuming earlier picks are more valuable, teams can still benefit from finishing with a worse record, even when their first-pick odds remain unchanged.
- Whether this benefit outweighs the utility of winning remains to be determined.

### Modeling Decision

Use the exact probability matrix for subsequent calculations under the 2019 mechanism, assuming no tied-record adjustments. Retain the Monte Carlo implementation as a validation benchmark and as preparation for more computationally demanding lottery mechanisms.

### Related Files

- `lottery_2019_exact.py`
- `results/lottery_2019_exact.csv`

### Next Steps

- Visualize the exact probability matrix.
- Implement the 2027 lottery mechanism.
- Estimate draft-pick values.
- Calculate expected draft value by record rank.

## Heatmap Analysis

[View the exact lottery probability heatmap](../figures/lottery_2019_heatmap.pdf)

The heatmap visualizes the complete probability distribution of draft picks conditional on record rank.

### Observations

- The three worst teams have identical probabilities of receiving each of the first four picks but different probabilities of receiving subsequent picks.
- The worst team receives greater protection against falling to later draft positions.
- Teams can only improve upon their original record rank by winning one of the first four lottery draws.
- Teams with better records are increasingly likely to retain their original draft positions, producing the darker diagonal toward the bottom-right corner.
- Blank cells represent impossible outcomes. Some cells labeled 0.0 represent small positive probabilities rounded to one decimal place.

### Research Implications

The 2019 lottery reform equalizes first-pick odds among the three worst teams without equalizing their full draft-pick distributions.

Consequently, incentives to lose may persist even between teams with identical first-pick odds. The magnitude of these incentives depends on the expected value of each draft position and the team's preference for future success.

We will compare this heatmap against the 2027 mechanism to investigate whether the new lottery rules eliminate or redistribute these incentives.

The heatmap describes allocation probabilities, not equilibrium behavior. Determining whether tanking is optimal requires the utility and equilibrium analysis.
