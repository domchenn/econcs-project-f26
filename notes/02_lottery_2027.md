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

## Next Steps

- Construct the full probability matrix.
- Validate and export results.
- Generate a heatmap.
- Compare findings against the 2019 mechanism.

## Sources

- [Official NBA lottery reform announcement](https://pr.nba.com/nba-board-of-governors-approves-new-draft-lottery-system-to-address-tanking/)
