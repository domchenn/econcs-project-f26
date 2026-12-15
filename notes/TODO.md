# Remaining Project Tasks

## Research Objective

Evaluate how NBA draft lottery mechanisms affect strategic incentives to tank and whether alternative mechanisms can improve incentives while preserving competitive balance.

**Deadline: December 16, 5:00 PM.**

## Current Project Status

The lottery probability calculations, empirical draft-pick valuations, expected draft rewards, marginal draft rewards, and associated statistical uncertainty analysis are complete.

The next major milestone is computational game-theoretic equilibrium analysis using these existing results.

## Priority 1 — Lottery Probability Calculations

- [x] 2019 Monte Carlo simulation.
- [x] 2019 exact probability calculation.
- [x] 2019 probability heatmap.
- [x] 2027 Monte Carlo simulation.
- [x] 2027 historical eligibility implementation and initial testing.
- [x] 2027 exact baseline probability calculation using subset DP.
- [x] Validate exact probabilities against Monte Carlo results.
- [x] Export probability matrices.
- [x] Generate probability heatmaps.
- [x] Document methodology, assumptions, and limitations.

Relevant documentation:
- `notes/01_lottery_2019.md`
- `notes/02_lottery_2027.md`

## Priority 2 — Empirical Draft-Pick Valuation

- [x] Acquire historical NBA draft and player statistics.
- [x] Select four-year cumulative Win Shares as the valuation metric.
- [x] Implement player-season matching and handle traded player statistics.
- [x] Construct and validate the historical valuation matrix.
- [x] Estimate empirical draft-pick values using 2000–2022 draft cohorts.
- [x] Calculate descriptive statistics.
- [x] Compare earlier and modern draft cohorts.
- [x] Implement cohort-level bootstrap resampling with 10,000 samples.
- [x] Calculate pointwise 95% bootstrap confidence intervals.
- [x] Estimate uncertainty in historical era differences.
- [x] Implement isotonic regression as an alternative monotonic valuation.
- [x] Export valuation results.
- [x] Generate and validate valuation figures.
- [x] Document methodology, results, assumptions, and limitations.
- [x] Finalize data reproducibility instructions.

Relevant documentation:
- `notes/03_draft_valuation.md`

## Priority 3 — Expected and Marginal Lottery Rewards

- [x] Integrate draft-pick valuations with exact lottery probability matrices.
- [x] Calculate expected draft rewards under both mechanisms.
- [x] Calculate marginal draft rewards across adjacent positions.
- [x] Compare empirical, historical era, and isotonic valuations.
- [x] Propagate bootstrap uncertainty through both mechanisms.
- [x] Calculate confidence intervals and standard errors.
- [x] Validate zero marginal rewards within 2027 eligibility categories.
- [x] Export results.
- [x] Generate expected reward, marginal reward, and uncertainty figures.
- [x] Document methodology and findings.

Relevant documentation:
- `notes/04_expected_draft_values.md`

### Existing Results for Further Analysis

- `results/lottery_2019_exact.csv`
- `results/lottery_2027_exact.csv`
- `results/draft_pick_values.csv`
- `results/expected_draft_values_2019.csv`
- `results/expected_draft_values_2027.csv`
- `results/marginal_draft_values_2019.csv`
- `results/marginal_draft_values_2027.csv`

The bootstrap valuation samples are generated locally by the valuation script and are not tracked in Git.

### Preliminary Findings

- The modeled 2027 mechanism produces identical expected rewards within eligibility categories.
- Marginal draft rewards are concentrated at the 3/4, 10/11, and 14/15 category boundaries.
- The direction of the reward difference at the 3/4 boundary is sensitive to valuation assumptions.
- The 10/11 and 14/15 boundaries have positive pointwise empirical bootstrap confidence intervals.
- Monotonic draft-pick valuations do not necessarily imply monotonic expected lottery rewards.
- Positive marginal draft rewards do not automatically imply that tanking is optimal.

## Priority 4 — Computational Game-Theoretic Equilibrium Analysis

### 4.1 Baseline Game Implementation

- [ ] Implement the two-team simultaneous-move game.
- [ ] Represent competing and tanking as binary effort decisions.
- [ ] Implement the probability of winning using team abilities and effort levels.
- [ ] Integrate expected draft rewards into team utility functions.
- [ ] Allow separate win and loss lottery outcomes for each team.
- [ ] Construct numerical 2-by-2 payoff matrices.
- [ ] Implement best-response calculations.
- [ ] Identify strictly and weakly dominant strategies.
- [ ] Identify all pure-strategy NE.
- [ ] Handle indifference cases and characterize additional mixed equilibria where applicable.
- [ ] Validate numerical results against theoretical equilibrium conditions.

### 4.2 Representative Scenarios

- [ ] Analyze equally matched teams.
- [ ] Analyze teams with unequal abilities.
- [ ] Analyze scenarios where neither team benefits from losing.
- [ ] Analyze scenarios where only one team benefits from losing.
- [ ] Analyze scenarios where both teams benefit from losing.
- [ ] Investigate the bottom-three standings boundary.
- [ ] Investigate feasible Play-In eligibility transitions.
- [ ] Compare scenarios within the same 2027 eligibility category.
- [ ] Distinguish hypothetical category comparisons from feasible game outcomes.

### 4.3 Strategic Sensitivity Analysis

- [ ] Calculate critical discount factors for tanking.
- [ ] Evaluate equilibrium outcomes across discount factors.
- [ ] Examine alternative conversions of Win Shares into win-equivalent utility.
- [ ] Compare results across all four valuation specifications.
- [ ] Analyze how team abilities affect payoff differences and equilibrium predictions.
- [ ] Propagate bootstrap valuation uncertainty into equilibrium classifications.
- [ ] Calculate the fraction of bootstrap samples supporting each strategic classification.
- [ ] Generate strategic incentive and equilibrium figures.
- [ ] Export numerical results.
- [ ] Document theoretical and computational findings.

### Baseline Mathematical Framework

The baseline compares the utility of current wins with discounted future draft rewards.

Define the marginal draft benefit of losing as:

Delta_i = D_M(r_i^L) - D_M(r_i^W)

Under the simplified utility assumptions, tanking is strictly dominant when:

delta * Delta_i > 1

Competing is strictly dominant when:

delta * Delta_i < 1

Equality produces indifference.

These conditions assume a one-for-one conversion of Win Shares into win-equivalent utility. If an additional valuation scale lambda is introduced, the relevant product becomes delta * lambda * Delta_i.

## Priority 5 — League Objectives and Mechanism Comparison

- [ ] Define a league-level measure of competitive effort.
- [ ] Compare equilibrium effort under both lottery mechanisms.
- [ ] Evaluate the allocation of expected draft value to weaker teams.
- [ ] Account for the different numbers of lottery positions under the two mechanisms.
- [ ] Analyze trade-offs between discouraging tanking and competitive balance.
- [ ] Determine whether the 2027 mechanism reduces or redistributes tanking incentives.
- [ ] Distinguish mechanism-level findings from results dependent on valuation assumptions.
- [ ] Document policy implications and limitations.

## Priority 6 — Historical Team-Specific Analysis

Pursue after validating the baseline equilibrium model.

- [ ] Identify representative historical NBA matchups.
- [ ] Obtain actual team records and standings entering those games.
- [ ] Estimate team abilities using information available before each game.
- [ ] Determine feasible standings outcomes conditional on winning or losing.
- [ ] Account for relevant standings ties and tiebreakers.
- [ ] Apply both lottery mechanisms to the same historical scenarios.
- [ ] Construct team-specific payoff matrices.
- [ ] Compare dominant strategies and NE.
- [ ] Explain how lottery reforms could change incentives in realistic situations.

Historical counterfactuals should not be interpreted as evidence that specific teams intentionally tanked.

## Priority 7 — Season-Long Strategic Analysis

Pursue if time permits after completing the core analysis.

### Research Question

How do tanking incentives evolve throughout a season as teams gain information about their abilities, standings, and postseason prospects?

### Simplified Rolling Season Simulation

- [ ] Define a team state using current wins, estimated ability, standings, and remaining games.
- [ ] Estimate team abilities using information available at each decision point.
- [ ] Simulate remaining regular-season games under specified continuation policies.
- [ ] Model relevant postseason and Play-In outcomes.
- [ ] Estimate final lottery distributions conditional on winning or losing the next game.
- [ ] Calculate conditional expected draft rewards.
- [ ] Evaluate strategic incentives throughout the season.
- [ ] Identify potential switching points between competing and tanking.
- [ ] Compare the timing and duration of tanking incentives under both mechanisms.
- [ ] Generate season-long incentive figures.

### Important Considerations

Teams may prioritize rebuilding from the beginning of a season, begin tanking after underperforming, or become unexpectedly competitive.

Season-long analysis should consider the value of postseason qualification and distinguish underlying team ability from observed performance.

A rolling simulation with specified continuation policies is not equivalent to solving a full dynamic equilibrium.

## Priority 8 — Final Paper and Presentation

Mandatory regardless of whether additional extensions are completed.

- [ ] Consolidate the running LaTeX draft into a coherent research paper.
- [ ] Present the theoretical game and equilibrium conditions.
- [ ] Integrate numerical equilibrium results.
- [ ] Select the most informative figures.
- [ ] Explain economic findings and policy implications.
- [ ] Explain statistical uncertainty and sensitivity results.
- [ ] Clearly distinguish standings ranks from eligibility categories.
- [ ] Document modeling assumptions and limitations.
- [ ] Discuss limitations of Win Shares as a valuation proxy.
- [ ] Verify all citations and data sources.
- [ ] Distinguish completed analysis from proposed future research.
- [ ] Consolidate individual contributions.
- [ ] Include generative AI disclosure.
- [ ] Update README with project structure and reproduction instructions.
- [ ] Verify reproducibility.
- [ ] Ensure final paper does not exceed 10 pages.
- [ ] Prepare presentation.
- [ ] Verify final submission requirements.

## Optional Extensions

Only pursue additional implementation if the core research and submission requirements are satisfied.

### Alternative Mechanism Design

- [ ] Propose a modified lottery mechanism.
- [ ] Calculate its probability matrix.
- [ ] Evaluate expected rewards and strategic incentives.
- [ ] Compare competitive balance and equilibrium effort with existing mechanisms.

### Interactive Research Website

- [ ] Create an interactive lottery probability explorer.
- [ ] Display draft valuation and uncertainty figures.
- [ ] Allow users to select lottery mechanisms and valuation specifications.
- [ ] Provide adjustable team abilities, standings scenarios, and discount factors.
- [ ] Calculate payoff matrices, best responses, and NE interactively.
- [ ] Include historical and season-long scenarios if available.
- [ ] Reuse exported research results to ensure consistency.
- [ ] Consider deployment through GitHub Pages.

## Future Research

- Sequential strategic decisions.
- Multi-team strategic interactions.
- Full season-long dynamic equilibria.
- Incomplete-information games and Bayesian ability updating.
- Multi-season roster development.
- Historical behavioral validation.
- Heterogeneous organizational preferences.
- Revenue and fan-demand modeling.
- Player effort versus management decisions.
- Draft-pick ownership, trades, protections, and swaps.
- Interteam bargaining.
- Individual player forecasting using machine learning.

## Collaboration Guidelines

- Communicate ongoing work to avoid duplication.
- Reuse existing computational results rather than reimplementing completed calculations.
- Commit completed milestones separately.
- Document assumptions, methodology, and findings in `notes/`.
- Update individual contribution files in `contributions/`.
- Maintain the running LaTeX draft as research progresses.
- Prioritize the central research question and submission requirements over optional extensions.
