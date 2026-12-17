# Two-Team Single-Game Strategic Analysis

> Current update: the revised two-team preseason model is now implemented, alongside both completed one-team studies. See [note 08](08_two_team_season_model.md). Earlier statements below deferring the two-team model describe its previous status. The selected matched 43/43 modeled-2027 comparison is now completed in note 11.

This note records the earlier final-game model and its original notation.
The revised preseason playoff/draft utility and current one-team results are
documented in `notes/06_preseason_season_model.md` and
`notes/07_team_strength_sensitivity.md`. Season-level two-team equilibria
under that revised utility have not yet been computed.

## Objective

Evaluate strategic incentives to compete or tank under the 2019 and modeled 2027 NBA draft lottery mechanisms.

## Model Assumptions

- Two strategic teams playing their final regular-season game.
- Simultaneous effort decisions and complete information.
- Binary effort: compete = 1, tank = 0.
- Independent standard normal performance shocks.
- Team abilities and lottery consequences of winning and losing are fixed.
- Teams maximize expected current wins and discounted future draft rewards.
- Revenue and explicit effort costs are excluded from the baseline.
- Teams retain their own draft picks.

## Win Probability

Team performance:

Z_i = alpha_i + eta \* e_i + epsilon_i

Win probability:

p_i = Phi((alpha_i - alpha_j + eta \* (e_i - e_j)) / sqrt(2))

The parameter eta represents effort effectiveness.

Both teams choosing the same effort produces the same relative performance difference as long as their abilities remain fixed.

## Team Utility

U*i = w_i + p_i + delta_i * lambda \_ [p_i * D_W + (1 - p_i) * D_L]

where:

- w_i: Existing wins.
- p_i: Probability of winning.
- delta_i: Discount factor.
- lambda: Conversion of Win Shares into win-equivalent utility.
- D_W: Expected draft reward conditional on winning.
- D_L: Expected draft reward conditional on losing.

Define Delta_i = D_L - D_W.

## Analytical Equilibrium Conditions

The utility difference between competing and tanking is:

U*i(C, e_j) - U_i(T, e_j) = (p_C - p_T) * (1 - delta*i * lambda \* Delta_i)

For positive effort effectiveness:

- Competing is strictly dominant when delta*i * lambda \_ Delta_i < 1.
- Tanking is strictly dominant when delta*i * lambda \_ Delta_i > 1.
- Both actions are equally valuable when delta*i * lambda \_ Delta_i = 1.

For positive lambda \* Delta_i, the critical discount factor is:

delta* = 1 / (lambda * Delta_i)

Conditional on fixed draft outcomes, team abilities and positive effort effectiveness affect the magnitude of payoff differences but not their direction.

When eta = 0, effort does not affect utility, and both teams are indifferent.

## Computational Implementation

The reusable game engine implements:

- Win probabilities.
- Team utilities.
- Numerical payoff matrices.
- Best responses.
- Strictly and weakly dominant strategies.
- Pure-strategy NE.
- Analytical strategy classification.
- Critical discount factors.

When a team is indifferent between its actions in the baseline model, any mixture of those actions is also a best response.

## Validation

- Validated probability bounds and symmetry.
- Tested equal and unequal team abilities.
- Tested alternative effort effectiveness levels.
- Validated all four unique pure-strategy equilibrium types.
- Validated indifference and zero-effort-effect cases.
- Compared numerical and analytical strategy predictions across 6,720 parameter configurations.

All implemented validation checks passed.

## Strategic Experiments

- 780 strategic configurations under the 2019 mechanism.
- 900 strategic configurations under the 2027 mechanism.
- 132 representative hypothetical two-team games.
- 528 individual strategy profiles.
- Four alternative draft valuation specifications.
- Multiple discount factors and draft-value conversion scales.

## Bootstrap Strategic Sensitivity

Propagate the 10,000 cohort-bootstrap draft valuation samples into strategic classifications.

Evaluate:

- 28 adjacent lottery boundaries.
- 101 discount factors.
- Three draft-value conversion scales.
- 8,484 parameter configurations.
- 84,840,000 bootstrap strategy classifications.

The bootstrap tanking share measures the fraction of valuation samples supporting tanking as the strictly optimal strategy.

This is not an estimate of the probability that actual teams intentionally tank.

## Main Results

Using the empirical valuation and lambda = 1:

| Mechanism | Boundary | Critical Discount |
| --------- | -------- | ----------------: |
| 2019      | 9/10     |             0.777 |
| 2019      | 10/11    |             0.863 |
| 2027      | 10/11    |             0.929 |
| 2027      | 14/15    |             0.607 |

Under the modeled 2027 mechanism, competing is strictly dominant within eligibility categories for positive effort effectiveness.

The remaining tanking incentives are concentrated at particular eligibility boundaries.

The empirical point estimates suggest that the reform redistributes draft-related incentives rather than universally eliminating them.

## Competitive Effort

Define the normalized league effort metric:

Q = (e_i + e_j) / 2

Possible values:

- 1: Both compete.
- 0.5: One competes and one tanks.
- 0: Both tank.

The metric represents modeled strategic effort rather than empirically measured game quality.

## Limitations

- The model considers one final regular-season game.
- Lottery outcomes conditional on winning and losing are specified rather than reconstructed from actual standings.
- The representative scenarios are hypothetical.
- The 2019 standings ranks and 2027 eligibility indices are not directly equivalent.
- Some eligibility transitions require Play-In outcomes rather than a single regular-season result.
- Team abilities, effort effectiveness, discount factors, and draft-value conversion scales are not empirically calibrated.
- Win Shares are not necessarily incremental team wins.
- Revenue, postseason benefits, and effort costs are excluded.
- Historical draft eligibility restrictions are excluded from the 2027 baseline.
- The model does not establish whether actual teams intentionally tanked.

## Generated Files

Game engine:

- src/game/two_team_game.py

Analysis:

- src/analysis/strategic_incentives.py
- src/analysis/payoff_analysis.py
- src/analysis/strategic_uncertainty.py

Visualization:

- src/visualization/visualize_strategic_incentives.py

Results:

- results/strategic_incentives_2019.csv
- results/strategic_incentives_2027.csv
- results/payoff_matrices.csv
- results/strategic_uncertainty.csv

Figures:

- figures/strategic_incentives.pdf
- figures/equilibrium_uncertainty.pdf
- figures/equilibrium_effort.pdf

## Reproduction

Run from the repository root after generating the lottery and valuation results:

```bash
python3 src/game/two_team_game.py
python3 -m src.analysis.strategic_incentives
python3 -m src.analysis.payoff_analysis
python3 -m src.analysis.strategic_uncertainty
python3 -m src.visualization.visualize_strategic_incentives
```

## Next Steps

Extend the baseline by integrating season-level modeling:

1. One strategic team across an entire season with other records fixed.
2. Two strategic teams across an entire season.
3. League-wide simulation with consistent game outcomes.
4. Within-season strategic switching.
5. Multi-season roster development.

Incorporate historical NBA team data and year-by-year draft-pick valuations where appropriate.
