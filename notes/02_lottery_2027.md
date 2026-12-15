# 02 — 2027 NBA Draft Lottery

## Objective

Compute the full draft-pick probability distribution under the 2027 NBA draft lottery mechanism and compare its implications for strategic tanking and competitive balance with the 2019 mechanism.

## Lottery Structure

Unlike the 2019 mechanism, which draws the first four picks and assigns the remaining picks according to standings, the 2027 mechanism draws all 16 lottery picks.

The participating teams are divided into four eligibility categories:

| Team IDs | Eligibility Category    | Teams | Balls per Team | Initial First-Pick Probability |
| -------- | ----------------------- | ----: | -------------: | -----------------------------: |
| 1–3      | Three worst teams       |     3 |              2 |                          5.41% |
| 4–10     | Other non-Play-In teams |     7 |              3 |                          8.11% |
| 11–14    | 9–10 Play-In seeds      |     4 |              2 |                          5.41% |
| 15–16    | 7–8 Play-In game losers |     2 |              1 |                          2.70% |

There are 16 participating teams and 37 lottery balls in total.

Team IDs represent eligibility categories rather than specific NBA franchises or necessarily strict league-wide standings.

### Additional Restrictions

- The three worst teams cannot receive a pick later than 12.
- A team's own pick cannot receive the first overall selection in consecutive drafts.
- A team's own pick cannot receive a top-five selection in three consecutive drafts.

## Monte Carlo Methodology

Implemented in `src/lottery/lottery_2027.py`.

- Assign lottery weights according to record and Play-In eligibility.
- Draw all 16 picks using weighted sampling without replacement.
- Filter eligible teams before each draw.
- Enforce the top-12 restriction for the three worst teams.
- Filter teams according to historical draft eligibility restrictions.
- Renormalize lottery weights among currently eligible teams.
- Remove each selected team from the remaining pool.
- Repeat the lottery 100,000 times.
- Record the frequency of each team receiving each draft pick.
- Divide the resulting counts by the number of simulations to estimate probabilities.
- Use a fixed random seed of 42 for reproducibility.

The resulting probability matrix has dimensions 16 × 16, with rows representing team IDs and columns representing draft picks.

## Modeling Assumptions

### Top-12 Pick Constraint

The NBA specifies the top-12 restriction but does not fully describe its implementation in the official materials reviewed.

Our implementation restricts eligible teams when the number of remaining bottom-three teams equals the number of available slots through pick 12.

For example, if two bottom-three teams remain unselected before pick 11, only those teams are eligible for picks 11 and 12.

Until this constraint becomes binding, the simulation conducts ordinary weighted draws among eligible teams.

This is a modeling assumption rather than a confirmed official NBA drawing procedure. Alternative methods of enforcing the same restriction could produce different probability distributions.

### Historical Draft Restrictions

Historical restrictions are represented using dictionaries containing each team's own draft-pick positions from the previous two years:

- `previous_picks`
- `two_years_ago_picks`

The `is_eligible()` helper function determines whether a team can receive a particular pick based on its draft history.

The baseline simulation assumes no binding historical restrictions. Hypothetical draft histories are used to test the restrictions independently and in combination with the top-12 constraint.

The current implementation does not account for traded picks or establish feasibility for every possible historical configuration.

## Initial Validation

The following validation checks were completed:

- Lottery weights sum to 37.
- Initial lottery probabilities sum to 1.
- All 1,000 initial test lotteries satisfied the top-12 restriction.
- Every participating team received exactly one pick.
- Historical eligibility helper passed its unit tests.
- All 1,000 integrated test lotteries satisfied both the top-12 constraint and the tested historical restriction.

## Monte Carlo Results

- Number of simulations: 100,000.
- Probability matrix dimensions: 16 × 16.
- All row sums equal 1 within numerical tolerance.
- All column sums equal 1 within numerical tolerance.
- All impossible bottom-three outcomes have zero probability.
- Maximum first-pick probability error: 0.0016189189, approximately 0.162 percentage points.

The simulated probabilities are exported to `results/lottery_2027_monte_carlo.csv`.

An annotated heatmap was generated to visualize the probability distribution, with horizontal boundaries separating the four eligibility categories.

The Monte Carlo heatmap is saved to `figures/lottery_2027_heatmap.pdf`.

## Exact Probability Calculation

Implemented in `src/lottery/lottery_2027_exact.py`.

Direct enumeration of all unrestricted draft orders would require considering:

16! = 20,922,789,888,000 ordered outcomes.

Instead, subset-based dynamic programming is used to calculate the probability distribution without Monte Carlo sampling error.

### Dynamic Programming Approach

Each state represents the subset of teams that have already been selected.

The probability of the next draw depends only on:

- Which teams remain unselected.
- The current draft pick.
- The weights of the remaining eligible teams.
- Whether the top-12 restriction is binding.

The order in which previously selected teams were drawn does not affect subsequent transition probabilities under the baseline model.

Therefore, different draft orders reaching the same subset can be combined into a single state.

Each subset is represented using a binary bitmask, with one bit corresponding to each team.

The algorithm:

1. Initializes the empty subset with probability 1.
2. Iterates through all subset states.
3. Identifies the remaining eligible teams.
4. Determines whether the top-12 restriction is binding.
5. Calculates the conditional probability of selecting each eligible team.
6. Accumulates transition probabilities into subsequent subset states.
7. Accumulates the corresponding team-pick probabilities into the probability matrix.

The exact calculation uses the same lottery weights and modeled top-12 enforcement procedure as the Monte Carlo simulation.

It assumes no binding historical restrictions.

### Computational Complexity

For n participating teams:

- Direct enumeration: O(n!) possible ordered outcomes.
- Maximum dynamic programming states: O(2^n).
- Dynamic programming time complexity: O(n × 2^n).
- Space complexity: O(2^n + n²), including the probability matrix.

For 16 participating teams, the maximum number of subset states is:

2^16 = 65,536.

This substantially reduces the computational requirements compared with direct enumeration.

## Exact Probability Validation

The following validation checks passed:

- Final state probability: 1.0000000000000002.
- All row sums equal 1 within numerical tolerance.
- All column sums equal 1 within numerical tolerance.
- All impossible bottom-three outcomes have zero probability.
- First-pick probabilities match theoretical initial lottery probabilities.
- Teams within each eligibility category have identical probability distributions.

The small deviation of the final state probability from exactly 1 is attributable to floating-point precision.

## Monte Carlo versus Exact Probabilities

The exact probability matrix was compared against the results of 100,000 Monte Carlo simulations.

| Error Metric           | Probability Units | Percentage Points |
| ---------------------- | ----------------: | ----------------: |
| Mean absolute error    |      0.0006162695 |        0.06162695 |
| Maximum absolute error |      0.0020626994 |        0.20626994 |

All matrix entries agree within the specified tolerance of 0.5 percentage points.

The agreement between the two computational approaches supports the correctness of their implementations under the assumed mathematical model.

It does not independently establish that the modeled drawing procedure matches the NBA's official procedure.

## Exact Results

The exact probability matrix is exported to `results/lottery_2027_exact.csv`.

An annotated heatmap is saved to `figures/lottery_2027_exact_heatmap.pdf`.

### Selected Probabilities

| Eligibility Category    | Pick 1 | Pick 12 | Pick 16 |
| ----------------------- | -----: | ------: | ------: |
| Three worst teams       |  5.41% |  25.06% |   0.00% |
| Other non-Play-In teams |  8.11% |   1.84% |   2.54% |
| 9–10 Play-In seeds      |  5.41% |   2.13% |   7.29% |
| 7–8 Play-In game losers |  2.70% |   1.71% |  26.52% |

## Observations and Economic Implications

### Within-Category Symmetry

Teams within each eligibility category have identical exact probability distributions under the baseline model.

Small differences observed in the Monte Carlo results are attributable to sampling noise.

Unlike the 2019 mechanism, where lottery probabilities generally vary across standings, the modeled 2027 mechanism produces four distinct probability distributions.

This suggests that changes in standings within an eligibility category do not affect expected draft value under the baseline assumptions.

### Reduced First-Overall Incentive for the Worst Teams

Under the 2019 mechanism, each of the three worst teams has a 14% probability of receiving the first overall pick.

Under the 2027 baseline mechanism, this probability decreases to 5.41%.

The other seven non-Play-In teams instead have an 8.11% probability of receiving the first overall pick.

This creates a potentially important change in strategic incentives near the boundary between the third- and fourth-worst teams.

However, first-overall probabilities alone do not determine whether tanking is beneficial. The full distribution of possible draft picks must be considered.

### Effect of the Top-12 Constraint

The three worst teams have zero probability of receiving picks 13–16.

Under our modeled enforcement procedure, each of these teams has:

- A 14.41% probability of receiving pick 11.
- A 25.06% probability of receiving pick 12.

The concentration of probability at these picks is a consequence of the interaction between weighted sampling and the modeled pick-floor constraint.

The magnitude of this effect may differ under alternative implementations of the top-12 restriction.

### Eligibility Boundaries

The 2027 mechanism creates potentially important changes in incentives when teams transition between eligibility categories.

In particular:

- The boundary between teams 3 and 4 changes both lottery weight and top-12 protection.
- The boundary between teams 10 and 11 changes lottery weight.
- The boundary between teams 14 and 15 changes lottery weight.

These boundaries motivate subsequent analysis of how winning or losing affects expected draft value.

Transitions involving Play-In eligibility must account for the relevant standings and Play-In outcomes rather than treating team IDs as a simple league-wide ranking.

### Connection to Game Theory

Lottery probability distributions alone cannot establish whether competing or tanking is strategically optimal.

The next step is to combine these probabilities with a draft-pick valuation function.

Let v(k) denote the value of draft pick k, and let q_M(k | r) denote the probability that a team in eligibility category or standing r receives pick k under mechanism M.

Expected draft value is:

D_M(r) = Σ_k q_M(k | r) × v(k).

The difference between expected draft value after winning and losing can then be incorporated into team utility functions.

This allows subsequent analysis of:

- Strategic incentives to compete or tank.
- Dominant strategies.
- Nash equilibria.
- Sensitivity to draft valuations and discount factors.
- League-level objectives and competitive balance.

## Limitations

- The precise official procedure for enforcing the top-12 constraint has not been established in the materials reviewed.
- Baseline probability matrices assume no binding historical restrictions.
- Historical eligibility restrictions have been implemented and initially tested but are not incorporated into the exact baseline calculation.
- Historical restriction testing does not establish feasibility for every possible configuration.
- Traded picks and pick ownership complications are excluded.
- Team IDs represent eligibility categories rather than necessarily strict league-wide standings.
- The exact probabilities are exact under the assumed mathematical model, not necessarily the official NBA drawing algorithm.
- Agreement between Monte Carlo and dynamic programming validates computational consistency, not the empirical accuracy of the underlying assumptions.
- No conclusions about equilibrium tanking behavior can be drawn until draft-pick valuations and team utilities are incorporated.

## Output Files

### Implementation

- `src/lottery/lottery_2027.py`
- `src/lottery/lottery_2027_exact.py`
- `src/visualization/visualize_lottery_2027.py`

### Results

- `results/lottery_2027_monte_carlo.csv`
- `results/lottery_2027_exact.csv`

### Figures

- `figures/lottery_2027_heatmap.pdf`
- `figures/lottery_2027_exact_heatmap.pdf`

The exact probability matrix should be used for subsequent draft-pick valuation and game-theoretic analysis.

## Next Steps

- Select and justify a draft-pick valuation function.
- Calculate expected draft values under the 2019 and 2027 mechanisms.
- Examine changes in expected draft value across standings and eligibility categories.
- Incorporate expected draft values into team utility functions.
- Construct numerical payoff matrices.
- Analyze dominant strategies and Nash equilibria.
- Perform sensitivity analysis.
- Evaluate competitive balance and league-level objectives.
- Evaluate alternative lottery mechanisms if time permits.

See `notes/TODO.md` for the remaining project tasks.

## Sources

- [Official NBA lottery reform announcement](https://pr.nba.com/nba-board-of-governors-approves-new-draft-lottery-system-to-address-tanking/)
- [NBA Draft Lottery Explainer](https://www.nba.com/news/nba-draft-lottery-explainer)
