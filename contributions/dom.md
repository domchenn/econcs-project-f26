# Dominic Chen — Individual Contributions


## Current Model Status

Completed revised season work: the Warriors one-team preseason base model
and the hypothetical team-strength one-team base model, including results,
plots and notes. The revised two-team season game is now implemented (note 08). Earlier single-game
contributions below are historical; the new two-team implementation has its own entry.

## Research and Project Development

- Researched NBA draft lottery mechanisms and their relationship to strategic tanking.
- Investigated academic literature on draft design, competitive balance, and strategic incentives.
- Contributed to developing the research question, project scope, and computational methodology.

## Earlier Single-Game Modeling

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

### Historical Single-Game Computational Analysis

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

### Earlier Consolidated Model Discussion — Superseded Proposal

- Consolidated the research scope, variable definitions with delta for discounting, data interpretation, utility proposal, and checkpoint design in a two-page LaTeX model brief.
- Distinguished reusable lottery, valuation, and equilibrium components from proposed one-team and two-team season-model changes.
- Recorded open modeling decisions and validation requirements without changing the simulation implementation.

### Preseason Playoff and Draft Opportunity Analysis

- Developed the revised one-team decision model comparing current-season playoff probability with eta-weighted expected draft production.
- Integrated the existing exact 2019 lottery matrix and the Level 1 pipeline's 30-pick valuation estimates, retaining provenance for those reused inputs.
- Calibrated a Warriors preseason illustration from published expected-win projections, applying the 2019 mechanism counterfactually.
- Evaluated assumed tanking win probabilities of .10, .20 and .30 and documented their implied relative reductions.
- Enumerated possible season win totals and joint Play-In outcomes to calculate consistent playoff and draft exposure.
- Calculated complete first-round pick distributions, expected draft rewards, preference-weight sensitivity and break-even eta thresholds.
- Generated pick-distribution and standings-at-mean illustrations, distinguishing averaged probabilities from a single season realization.
- Extended the calculation to 12 hypothetical competitive-strength comparisons and documented the changing implied tanking effects.
- Generated a team-strength figure showing competing playoff probabilities and the twelve break-even weights.
- Validated probability mass, postseason/draft consistency, threshold indifference and reproduction of the initial Warriors results.
- Organized reproducible code, inputs, results, figures and numbered methodology notes in the repository.
- Developed the implementation and documentation with Codex assistance; the numerical results remain conditional on the stated assumptions.

### Revised Two-Team Preseason Implementation

- Implemented eight matched-strength conference environments and 32 joint action profiles.
- Modeled shared wins consistently with four/two head-to-head games and an assumed odds-based matchup rule.
- Integrated joint standings, tie permutations, fair Play-In outcomes and complete pick exposures.
- Exported conditional thresholds, payoff matrices, best responses, pure equilibria and strict interior mixed equilibria on an equal-preference grid.
- Generated three two-team result figures and note 08, preserving prior one-team results.
- Validated analytic record moments, symmetry, postseason consistency and equilibrium logic with runtime checks and five independent tests.
- Developed implementation and documentation with Codex assistance; results remain conditional on stated assumptions.

### Two-Team Dominant-Strategy Analysis

- Classified 3,216 team/grid cases from both unilateral payoff comparisons, distinguishing strict/weak dominance, indifference and opponent-dependent actions.
- Exported sixteen threshold-range summaries, added a dominance figure and note 09 explaining all strategic plots.
- Validated agreement with saved best responses and pure equilibria, and tested all dominance categories with Codex assistance.

### Worked Two-Team Payoff Matrices

- Computed four equal/unequal-strength conference examples at eta=.10 using the existing exact joint engine.
- Exported payoff components, individual best responses and Nash classifications; reproduced earlier equal-strength results.
- Created annotated payoff-matrix figures and note 10 with a worked numerical utility calculation, with Codex assistance.

### Selected Lottery-Mechanism Comparison

- Applied the 2019 and modeled 2027 matrices to identical 43/43 joint-season and full Play-In outcomes in both conference settings.
- Implemented category mapping with opening 7/8 losers, seed-9/10 entrants and simultaneous playoff/lottery eligibility.
- Compared draft rewards, preference thresholds, dominance and Nash equilibria while holding playoff opportunities fixed.
- Reproduced existing 2019 outcomes, exported provenance and three comparison figures, and documented conditional findings in note 11.
- Added four independent eligibility-path tests; all ten tests and runtime checks passed. Work developed with Codex assistance.

### Mechanism Strength Robustness and Presentation Preparation

- Extended the paired 2019/modeled 2027 comparison to four equal-strength pairs, both conference settings and eta through .30, preserving the original outputs.
- Exported 128 team outcomes and 4,816 equilibrium cases, with dominance and payoff checks including negative draft gains.
- Generated two summary figures and documented the weak-team incentive reversal and the return of TT at higher preferences for stronger teams.
- Checked sixteen rounded category probabilities against published NBA values, retaining explicit limits on this external check.
- Prepared note 12 and a presentation speaking outline for the revised deadlines, with Codex assistance.

### Unequal-Strength Mechanism Comparison

- Extended both mechanisms to 35/43 and 43/50 pairs in both conference settings and a common eta grid through .30.
- Exported 64 team outcomes, 2,408 equilibrium cases, full payoffs, dominance, category and pick probabilities without replacing earlier results.
- Reproduced prior 2019 35/43 outcomes and verified unilateral deviation inequalities for saved pure equilibria.
- Created the unequal-strength equilibrium figure, note 13 with a worked CT equilibrium, and presentation backup guidance, with Codex assistance.

### Tanking-Probability Robustness

- Repeated 43/43 and 35/43 comparisons at p_T=.10/.20/.30 under both mechanisms and conference settings.
- Exported 192 team outcomes, 7,224 equilibrium cases, full payoff and dominance outputs and 48 paired conditional threshold comparisons.
- Verified that the .20 results reproduce previous studies and documented stable reform effects alongside p_T-sensitive high-eta equilibria.
- Created note 14, the sensitivity figure and presentation backup guidance, with Codex assistance.

### Independent Team Preferences

- Extended the solver to optional separate team weights while preserving scalar callers.
- Evaluated 724,808 preference-pair cases using saved season outcomes for two strength pairs, both mechanisms and both settings.
- Reproduced all 2,408 diagonal pure/mixed results, checked deviations and mixed indifference, and added two analytical unit tests.
- Exported compressed grid results, dominance, selected examples, two-dimensional maps and note 15, with Codex assistance.

- Added equilibrium-efficiency and league-objective analysis with Codex assistance: pure and interior mixed Nash comparisons, Pareto improvements over feasible lotteries, combined two-team utility benchmarks, separate competition/assistance proxies, conditional bottom-three allocation, reproducible CSVs and PDF figures. See note 16; this is not an estimate of actual NBA welfare.
- Extended matched league-objective analysis with analytical score crossings, fixed pick-value normalization, selection-aware ranking intervals, tests and a PDF sensitivity plot (Codex-assisted; note 17).
- Added Codex-assisted full30-pick valuation robustness, provenance/coverage audit, saved-exposure reweighting, equilibrium/threshold and league-crossing exports, PDF and independent monotone-fit check. Modern-era sample changes the headline result (note18).
- Extended valuation robustness with paired multiplicative mean-matching diagnostics, exported factors/selected equilibria, and a PDF explaining why lower modern mean alone does not explain changed incentives (Codex-assisted).
- Prepared Codex-assisted final research handoff: consolidated conditional findings and modeling rationale, baseline claim audit, focused sourced related work, read-only19-test audit and submission checklist. Final author contribution approval and LaTeX integration remain pending.
