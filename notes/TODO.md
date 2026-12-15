# Remaining Project Tasks

## Research Objective

Evaluate how NBA draft lottery mechanisms affect strategic incentives to tank and whether alternative mechanisms can improve incentives while preserving competitive balance.

**Deadline:** December 16, 5:00 PM.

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

## Priority 2 — Draft-Pick Valuation

- [ ] Select and justify a draft-pick valuation function using historical data or academic literature.
- [ ] Calculate expected draft values under both lottery mechanisms.
- [ ] Compare draft values across standings and eligibility boundaries.
- [ ] Export results and generate comparison figures.

Inputs:

- `results/lottery_2019_exact.csv`
- `results/lottery_2027_exact.csv`

## Priority 3 — Strategic Incentives and Nash Equilibria

- [ ] Integrate expected draft values into team utility functions.
- [ ] Construct numerical payoff matrices.
- [ ] Identify dominant strategies and NE under both mechanisms.
- [ ] Examine incentives near important eligibility boundaries.
- [ ] Perform sensitivity analysis over discount factors and draft valuations.

## Priority 4 — League Objectives and Mechanism Comparison

- [ ] Compare equilibrium effort across mechanisms.
- [ ] Evaluate the allocation of draft value to weaker teams.
- [ ] Analyze trade-offs between discouraging tanking and competitive balance.
- [ ] Evaluate a simple alternative lottery mechanism if time permits.

## Priority 5 — Final Paper and Presentation

- [ ] Integrate computational results into the LaTeX paper.
- [ ] Explain figures and economic implications.
- [ ] Document modeling assumptions and limitations.
- [ ] Verify citations.
- [ ] Consolidate individual contributions.
- [ ] Include generative AI disclosure.
- [ ] Ensure final paper does not exceed 10 pages.
- [ ] Prepare presentation.

## Optional Extensions

Only pursue if the core analysis is complete.

- Multi-season dynamic model
- Historical behavioral validation
- Machine learning for draft-pick valuation
- Heterogeneous team preferences
- Revenue and fan-demand modeling

## Collaboration Guidelines

- Communicate ongoing work to avoid duplication.
- Commit completed milestones separately.
- Document assumptions and results in `notes/`.
- Update individual contribution files in `contributions/`.
- Prioritize the central research question over additional extensions.
