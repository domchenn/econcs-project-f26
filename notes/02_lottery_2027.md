# 02 — 2027 NBA Draft Lottery

## Objective

Compute the full draft-pick probability distribution under the 2027 lottery mechanism and compare its implications for tanking with the 2019 mechanism.

## Methodology

- Assign lottery weights according to record and Play-In eligibility.
- Draw all 16 picks using weighted sampling without replacement.
- Use a fixed random seed of 42 for reproducibility.
- Enforce the restriction that the three worst teams cannot receive picks later than 12.
- Filter eligible teams before each draw based on historical draft positions.
- Renormalize lottery weights among currently eligible teams.
- Prevent consecutive first-overall picks and three consecutive top-five picks.

## Modeling Assumptions

The NBA specifies the top-12 restriction but does not fully describe its implementation in the official materials reviewed.

Our implementation restricts eligible teams when the number of remaining bottom-three teams equals the number of available slots through pick 12. This is a modeling assumption rather than a confirmed official drawing procedure.

Historical restrictions are represented using dictionaries containing
each team's own draft-pick positions from the previous two years.

The baseline simulation assumes no binding historical restrictions.
Hypothetical draft histories are used to test the restrictions separately.

The implementation has not yet been validated for every possible
historical configuration.

## Initial Validation

- Lottery weights sum to 37.
- Initial first-pick probabilities sum to 1.
- All 1,000 test lotteries satisfied the top-12 restriction.
- Every participating team received exactly one pick.
- Historical eligibility helper passed all unit tests.
- All 1,000 integrated test lotteries satisfied both the top-12
  constraint and the tested historical restriction.

## Monte Carlo Results

- Simulated 100,000 complete lotteries.
- Generated a 16 × 16 probability matrix.
- All row and column sums equal 1 within numerical tolerance.
- All impossible bottom-three outcomes have zero probability.
- Maximum first-pick probability error: 0.00161892
  (approximately 0.162 percentage points).
- Exported results to results/lottery_2027_monte_carlo.csv.
- Generated an annotated probability heatmap with horizontal
  boundaries separating the four eligibility categories.
- Saved visualization to figures/lottery_2027_heatmap.pdf.

## Preliminary Observations

- Teams 4–10 have higher first-overall probabilities than
  the three worst teams.
- Teams within the same eligibility category exhibit
  nearly identical probability distributions.
- The three worst teams have approximately a 25% chance
  of receiving pick 12 under the modeled drawing procedure.
- The concentration of probability at picks 11 and 12
  may depend on our implementation of the pick-floor rule.
- Lottery probabilities alone do not establish whether
  tanking is strategically optimal.

## Next Steps

- Generate a heatmap.
- Compare findings against the 2019 mechanism.

## Sources

- [Official NBA lottery reform announcement](https://pr.nba.com/nba-board-of-governors-approves-new-draft-lottery-system-to-address-tanking/)
