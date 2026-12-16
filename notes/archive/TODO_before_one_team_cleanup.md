# Archived task list before current one-team status cleanup

Historical planning record; not the current project status.

# Remaining Project Tasks

## Current Preseason Workflow — December 16

This is the current status of the revised playoff-versus-draft model. Older
priority lists below record earlier milestones and proposals, including the
single-game utility and the superseded consolidated model brief.

- [x] Use eta-only playoff/draft utility, with no ordinary-win reward.
- [x] Implement the preseason Warriors example under counterfactual 2019 rules.
- [x] Document direct p_T scenario choices, implied tau, and fair Play-In assumptions.
- [x] Integrate qualification and draft eligibility using the same postseason outcomes.
- [x] Generate complete pick distributions, expected draft rewards and break-even weights.
- [x] Generate standings-at-mean and draft distribution illustrations.
- [x] Run 12 comparisons across 25, 35, 43 and 50 expected competing wins.
- [x] Validate probabilities, payoff thresholds and reproduction of the Warriors case.
- [x] Bring the external study into reproducible repo code with notes and provenance.
- [ ] Add the strength-sensitivity results to the working Overleaf draft.
- [ ] Specify coherent two-team joint outcomes and shared-game assumptions.
- [ ] Implement revised season-level payoff profiles, best responses and Nash equilibria.
- [ ] Add selected matched season-level 2027 comparisons.
- [ ] Evaluate valuation uncertainty and other model assumptions.
- [ ] Reconcile the final paper with the current code and remove stale descriptions.

See `notes/06_preseason_season_model.md` and
`notes/07_team_strength_sensitivity.md` for current methods and results.

## Research Objective

Evaluate how NBA draft lottery mechanisms affect strategic incentives to tank and whether alternative mechanisms can improve incentives while preserving competitive balance.

**Deadline: December 16, 5:00 PM.

## Completed

- [x] Initial literature review and research question
- [x] Baseline two-team game-theoretic framework
- [x] 2019 Monte Carlo simulation
- [x] 2019 exact probability calculation
- [x] 2019 probability heatmap
- [x] 2027 Monte Carlo simulation
- [x] 2027 historical eligibility implementation and initial testing
- [x] 2027 Monte Carlo probability heatmap
- [x] 2027 exact probability calculation using subset DP

## Priority 1 — Finalize Lottery Calculations

- [x] Validate 2027 exact probabilities against Monte Carlo results.
- [x] Export exact probability matrix.
- [x] Generate exact 2027 probability heatmap.
- [x] Document methodology, results, and assumptions.

## Priority 2 — Empirical Draft-Pick Valuation

- [x] Acquire historical NBA draft and player statistics.
- [x] Select and justify four-year cumulative Win Shares as the valuation metric.
- [x] Implement player-season matching and handle aggregate statistics for traded players.
- [x] Construct and validate the historical valuation matrix.
- [x] Estimate empirical draft-pick values using 2000–2022 draft cohorts.
- [x] Calculate descriptive statistics.
- [x] Compare historical valuations across earlier and modern draft cohorts.
- [x] Implement cohort-level bootstrap resampling with 10,000 samples.
- [x] Calculate 95% bootstrap confidence intervals.
- [x] Estimate uncertainty in historical era differences.
- [x] Implement isotonic regression as an alternative monotonic valuation.
- [x] Export valuation results and bootstrap samples locally.
- [x] Generate and validate valuation figures.
- [x] Document methodology, results, assumptions, and limitations.
- [x] Finalize data reproducibility instructions and commit valuation milestone.

## Priority 3 — Expected Lottery Rewards

- [x] Integrate empirical draft-pick valuations with exact lottery probability matrices.
- [x] Calculate expected draft values under both lottery mechanisms.
- [x] Calculate marginal draft-value benefits of losing.
- [x] Compare expected values across standings and eligibility boundaries.
- [x] Compare results using empirical, historical era, and isotonic valuations.
- [x] Propagate bootstrap uncertainty into expected lottery rewards and marginal benefits of losing.
- [x] Export results and generate comparison figures.
- [x] Document methodology and findings.

Inputs:

- `results/lottery_2019_exact.csv`
- `results/lottery_2027_exact.csv`
- `results/draft_pick_values.csv`
- `results/draft_value_bootstrap.csv`

## Priority 4 — Strategic Incentives and Nash Equilibria

- [ ] Integrate expected draft values into team utility functions.
- [ ] Construct numerical payoff matrices.
- [ ] Identify dominant strategies and NE under both mechanisms.
- [ ] Examine incentives near important standings and eligibility boundaries, particularly 3/4 and 10/11.
- [ ] Distinguish within-category incentives from incentives to cross eligibility boundaries.
- [ ] Calculate critical discount factors for tanking incentives.
- [ ] Perform sensitivity analysis over discount factors and valuation assumptions.
- [ ] Evaluate robustness of equilibrium classifications using bootstrap valuation samples.
- [ ] Export results and generate strategic incentive figures.
- [ ] Document findings and economic implications.

## Priority 5 — League Objectives and Mechanism Comparison

- [ ] Compare equilibrium effort across mechanisms.
- [ ] Evaluate the allocation of draft value to weaker teams.
- [ ] Analyze trade-offs between discouraging tanking and competitive balance.
- [ ] Determine whether the 2027 mechanism eliminates or redistributes tanking incentives.
- [ ] Evaluate a simple alternative lottery mechanism if time permits.

## Priority 6 — Final Paper and Presentation

- [ ] Integrate computational results into the LaTeX paper.
- [ ] Explain figures and economic implications.
- [ ] Document modeling assumptions and limitations.
- [ ] Explain uncertainty and robustness of results.
- [ ] Discuss limitations of Win Shares as a valuation proxy.
- [ ] Discuss draft-pick trades, protections, and swaps as future research.
- [ ] Verify citations and data sources.
- [ ] Consolidate individual contributions.
- [ ] Include generative AI disclosure.
- [ ] Update README with project structure and reproduction instructions.
- [ ] Ensure final paper does not exceed 10 pages.
- [ ] Prepare presentation.

## Optional Extensions and Future Research

Only pursue additional implementation if the core analysis is complete.

- Multi-season dynamic model
- Historical behavioral validation
- Individual player forecasting using machine learning
- Heterogeneous team preferences
- Revenue and fan-demand modeling
- Draft-pick ownership and conditional protections
- Draft-pick swaps and interteam bargaining
- Alternative lottery mechanism design

## December 15 — Consolidated Model Discussion

- [x] Create a two-page LaTeX model brief defining variables, utility, data choices, checkpoints, and one-team versus two-team analysis: `output/pdf/project-consolidation/main.tex`.
- [ ] Agree on the proposed playoff-qualification payoff, ordinary-win weight, and draft-value horizon before implementation. The document records recommendations, not approved model changes.
- [ ] Agree on synthetic starting states, the postseason qualification approximation, and any historical illustration.
- [ ] Correct checkpoint accounting to include losses already recorded before supporting arbitrary remaining-game states.
- [ ] Specify shared head-to-head probabilities and joint ties before constructing two-team season payoffs.

## Collaboration Guidelines

- Communicate ongoing work to avoid duplication.
- Commit completed milestones separately.
- Document assumptions and results in `notes/`.
- Update individual contribution files in `contributions/`.
- Prioritize the central research question over additional extensions.
