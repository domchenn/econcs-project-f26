# Dominic Chen — Individual Contributions

## Research and Project Development

- Researched NBA draft lottery mechanisms and their relationship to strategic tanking.
- Investigated academic literature on draft design, competitive balance, and strategic incentives.
- Contributed to developing the research question, project scope, and computational methodology.

## Game-Theoretic Modeling

- Contributed to developing the two-team strategic game of competing versus tanking.
- Developed the relationship between lottery probabilities, expected draft value, and team utility.
- Explored dominant strategies, Nash equilibria, and league-level objectives.

## 2019 NBA Draft Lottery

- Implemented weighted Monte Carlo simulation using 100,000 trials.
- Implemented exact probability calculations through enumeration of 24,024 ordered lottery outcomes.
- Validated the simulated results against exact probabilities.
- Generated probability matrices, CSV exports, and a probability heatmap.
- Documented methodology, validation, findings, and limitations.

## 2027 NBA Draft Lottery

- Implemented weighted sampling without replacement for all 16 draft picks.
- Implemented a modeled top-12 pick constraint for the three worst teams.
- Implemented historical draft eligibility restrictions.
- Developed unit tests and integration tests for lottery constraints.
- Generated and validated a 16 × 16 probability matrix using 100,000 simulations.
- Exported simulation results to CSV.
- Documented implementation assumptions and preliminary observations.
- Generated a probability heatmap to visualize draft-pick
  distributions across the four eligibility categories.
  - Developed a subset-based dynamic programming algorithm
  for exact 2027 lottery probabilities.
- Reduced the computational state space from 16! ordered
  outcomes to at most 2^16 subset states.
- Validated exact probabilities against Monte Carlo results.
- Exported exact probability distributions and generated
  an exact probability heatmap.
- Documented computational complexity, findings, and
  modeling limitations.

## Empirical Draft-Pick Valuation

- Acquired historical NBA draft and advanced player statistics.
- Implemented player-season matching and aggregate statistics handling to prevent double-counting traded players.
- Constructed and validated a historical valuation matrix containing 368 draft selections from 2000–2022.
- Estimated draft-pick values using four-year cumulative Win Shares.
- Implemented descriptive statistics and historical era comparisons.
- Implemented cohort-level bootstrap resampling with 10,000 samples and 95% confidence intervals.
- Implemented isotonic regression as an economically motivated alternative valuation.
- Exported valuation estimates, historical observations, and bootstrap samples.
- Generated and validated three draft valuation figures.
- Documented estimation methodology, modeling assumptions, limitations, and future research directions.

### Expected Draft Rewards and Marginal Incentives

- Integrated exact lottery probability matrices with four empirical draft-pick valuation specifications.
- Implemented expected draft reward calculations for both lottery mechanisms.
- Calculated marginal draft rewards across adjacent standings ranks and eligibility indices.
- Propagated 10,000 bootstrap valuation samples through both mechanisms.
- Calculated pointwise confidence intervals and bootstrap standard errors.
- Implemented mathematical and computational validation checks.
- Exported expected and marginal draft reward results into reusable CSV files.
- Generated comparative expected reward, marginal reward, and uncertainty figures.
- Analyzed the distinction between monotonic draft-pick valuations and expected lottery rewards.
- Documented preliminary strategic implications, modeling assumptions, and limitations.

### Computational Game-Theoretic Analysis

- Implemented the reusable two-team simultaneous-game engine.
- Incorporated normal performance shocks and an effort effectiveness parameter.
- Integrated empirical draft rewards into team utility functions.
- Implemented numerical payoff matrices, best responses, dominant strategies, and pure-strategy NE.
- Derived and implemented critical discount factors.
- Validated numerical predictions against analytical conditions across 6,720 configurations.
- Exported 1,680 strategic configurations and 132 representative payoff matrices.
- Propagated historical valuation uncertainty through 84,840,000 bootstrap strategy classifications.
- Implemented a normalized competitive effort metric.
- Generated strategic incentive, equilibrium uncertainty, and equilibrium effort figures.
- Documented results, theoretical implications, validation checks, and limitations.
