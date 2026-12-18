# Remaining Project Tasks

## Deadline Priorities

Presentation: tomorrow morning. Paper: Friday (updated by the user).

- [x] Extend matched mechanism comparison to all four strength pairs and eta through .30.
- [x] Prepare readable comparison figures and a presentation speaking outline.
- [x] Compare unequal-strength 35/43 and 43/50 pairs under both mechanisms and settings (note 13).
- [x] Test p_T=.10/.20/.30 for 43/43 and 35/43 under both mechanisms and settings (note 14).
- [ ] Assemble the actual slide deck and rehearse with the partner.
- [ ] Integrate the expanded results into the working LaTeX after the presentation.

See [presentation brief](presentation_brief.md) and [note 12](12_mechanism_strength_robustness.md).



## Current Scope

The completed revised analysis consists of two one-team preseason studies:

1. The Warriors base model calibrated to 43 expected competing wins.
2. The hypothetical team-strength base model with 25, 35, 43 and 50 expected competing wins.

Both use the eta-only playoff/draft utility and counterfactual 2019 lottery rules.
The revised two-team season model is now completed as an additional extension; see note 08. Historical single-game work remains a separate model.

## Warriors One-Team Base Model — Completed

- [x] Calibrate competing probability from the 43-win preseason projection.
- [x] Evaluate p_T=.10, .20 and .30, with implied tau documented.
- [x] Enumerate season win totals and joint Play-In outcomes.
- [x] Calculate playoff probabilities, all 30 pick probabilities and draft rewards.
- [x] Calculate break-even eta and illustrative utility comparisons.
- [x] Explain the 72.9% playoff calculation and assumptions.
- [x] Generate full pick-distribution plots (PDF).
- [x] Generate projected-standings and draft-outlook plots (PDF).
- [x] Document sources, input hashes, validation and limitations in note 06.

## Team-Strength One-Team Base Model — Completed

- [x] Evaluate 25, 35, 43 and 50 expected competing wins against three p_T values.
- [x] Export all 12 payoff comparisons and underlying pick distributions.
- [x] Validate thresholds and reproduce the Warriors case at 43 wins.
- [x] Document changing implied tau and the small action difference at 25 wins/p_T=.30.
- [x] Generate playoff-probability and break-even-threshold plots (PDF).
- [x] Document results and conditional interpretation in note 07.

## Dominant Strategies — Completed

- [x] Classify strict/weak dominance, indifference and opponent-dependent responses.
- [x] Export both payoff gaps and exact conditional threshold ranges.
- [x] Generate the dominance plot and explain existing two-team plots in note 09.
- [ ] Integrate dominant-strategy interpretation into the working writeup.

## Worked Matrices — Completed

- [x] Equal 43/43 and unequal 35/43 examples in both conference settings at eta=.10.
- [x] Export payoff components, mark best responses and Nash cells, and document in note 10.

## Matched Mechanism Comparison — Completed

- [x] Preserve opening 7/8 losers and joint postseason paths for 2027 categories.
- [x] Match physical outcomes and reproduce the existing 2019 results.
- [x] Compare 43/43 draft rewards, thresholds, best responses, dominance and equilibria.
- [x] Export category probabilities and playoff/lottery overlaps, figures and note 11.
- [x] Validate rule assignments and run all ten unit tests.
- [ ] Add the selected mechanism comparison to the working LaTeX writeup.

## Current Writeup and Review

- [ ] Incorporate the strength results and its new figure into the working Overleaf draft.
- [ ] Check the draft against notes 06 and 07; remove outdated statements about synthetic-only inputs, old utility weights and completed two-team analysis.
- [ ] Decide which explanatory plots to retain in the final paper versus the working writeup.
- [ ] Verify citations and acknowledge assumptions and generative AI assistance.
- [ ] Keep the final paper within the assignment's page limit.

## Completed Two-Team Extension

- [x] Same/different conference cases at all four matched strengths.
- [x] Four/two shared games with complementary outcomes and joint records.
- [x] Consistent joint Play-In and lottery exposure.
- [x] Four payoff profiles, conditional best responses, pure and interior mixed equilibria.
- [x] Export results, reproduce figures, document assumptions and validation in note 08.

## Remaining Extensions

- [x] Revised two-team season model, including shared games and joint standings.
- [x] Payoff profiles, best responses and Nash equilibria under the revised utility.
- [x] Selected 43/43 season-level modeled 2027 comparison in both conference settings.
- [x] Other strengths and wider preference grid for the mechanism comparison.
- [ ] History-dependent restriction robustness for the mechanism comparison.
- [ ] Valuation uncertainty, matched-tau experiments and other robustness extensions.

These are pending work, not completed results or authorization to implement them.
Midseason, late-season, dynamic switching and multi-season models are also outside
the completed preseason implementation.

## Historical Planning

The previous mixed task list is preserved in
[archive/TODO_before_one_team_cleanup.md](archive/TODO_before_one_team_cleanup.md).
It contains prior proposals and single-game milestones and is not the current checklist.
See [README.md](README.md) for the note index and model-status distinctions.

## Independent preferences

- [x] Separate eta_A/eta_B grids for 43/43 and 35/43 under both rules and settings.
- [x] Validate the diagonal against prior grids and export maps, dominance and mixed outcomes.
- [ ] Integrate a selected preference-heterogeneity example into the paper/presentation (existing ZIPs are unchanged).

- [x] Evaluate existing season equilibria for team efficiency and separate league objectives (note 16).
- [ ] Incorporate verified efficiency/objective findings into the paper after reviewing results; keep static conditional allocation distinct from equilibrium outcomes.
- [ ] Extend valuation and lottery-implementation robustness before interpreting these policy proxies as a general mechanism ranking.
- [x] Compute analytical crossings and alternative league-objective normalization (note 17). Baseline crossing shifts from .299936 to .226020; numerical league weights depend on scaling.
- [ ] Update paper Section 15 with normalization sensitivity and exact baseline crossings; distinguish pairwise roots from robust-ranking transitions.
- [x] Audit all30-pick valuation coverage and rerun saved outcomes under raw, monotone and era means (note18).
- [ ] Update paper to report modern-era exceptions and qualify baseline equilibrium/league-objective conclusions. No LaTeX changes yet.
- [x] Separate valuation level from relative shape using paired mean-matching controls (note18).
- [ ] Revise paper robustness section with level/shape diagnostic and historical-sample uncertainty; baseline contrast is not universally robust.

## Finalization status (supersedes exploratory extension priorities)

- [x] Consolidate final findings and model-choice rationale in note19.
- [x] Flag earlier baseline claims against valuation exceptions.
- [x] Prepare focused sourced related-work discussion (note20).
- [x] Run19-test season suite and independent headline/artifact audit (note21).
- [ ] Authors integrate final LaTeX, confirm requirements/contributions/disclosure, compile and inspect the submission. No further expansion planned.
- [x] Check institutional descriptions, reconstruct historical values from saved raw data and decompose exceptions (note22). Detailed official protection algorithm and external raw-data completeness remain explicitly unverified.
- [ ] Use 'first four post-draft seasons' rather than 'first four played seasons'; integrate note22's decomposition and validation boundaries into the final paper.
