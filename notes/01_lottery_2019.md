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
