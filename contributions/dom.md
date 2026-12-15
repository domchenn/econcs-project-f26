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
