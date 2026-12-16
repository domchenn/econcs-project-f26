# Remaining Project Tasks

## Current Scope

The completed revised analysis consists of two one-team preseason studies:

1. The Warriors base model calibrated to 43 expected competing wins.
2. The hypothetical team-strength base model with 25, 35, 43 and 50 expected competing wins.

Both use the eta-only playoff/draft utility and counterfactual 2019 lottery rules.
The revised two-team season model has NOT been implemented. Do not start it
until Dominic explicitly asks. Historical single-game work is a separate model.

## Warriors One-Team Base Model — Completed

- [x] Calibrate competing probability from the 43-win preseason projection.
- [x] Evaluate p_T=.10, .20 and .30, with implied tau documented.
- [x] Enumerate season win totals and joint Play-In outcomes.
- [x] Calculate playoff probabilities, all 30 pick probabilities and draft rewards.
- [x] Calculate break-even eta and illustrative utility comparisons.
- [x] Explain the 72.9% playoff calculation and assumptions.
- [x] Generate full pick-distribution plots (PDF and PNG).
- [x] Generate projected-standings and draft-outlook plots (PDF and PNG).
- [x] Document sources, input hashes, validation and limitations in note 06.

## Team-Strength One-Team Base Model — Completed

- [x] Evaluate 25, 35, 43 and 50 expected competing wins against three p_T values.
- [x] Export all 12 payoff comparisons and underlying pick distributions.
- [x] Validate thresholds and reproduce the Warriors case at 43 wins.
- [x] Document changing implied tau and the small action difference at 25 wins/p_T=.30.
- [x] Generate playoff-probability and break-even-threshold plots (PDF and PNG).
- [x] Document results and conditional interpretation in note 07.

## Current Writeup and Review

- [ ] Incorporate the strength results and its new figure into the working Overleaf draft.
- [ ] Check the draft against notes 06 and 07; remove outdated statements about synthetic-only inputs, old utility weights and completed two-team analysis.
- [ ] Decide which explanatory plots to retain in the final paper versus the working writeup.
- [ ] Verify citations and acknowledge assumptions and generative AI assistance.
- [ ] Keep the final paper within the assignment's page limit.

## Deferred — Await Explicit Instruction

- [ ] Revised two-team season model, including shared games and joint standings.
- [ ] Payoff profiles, best responses and Nash equilibria under the revised utility.
- [ ] Season-level 2027 mechanism comparison.
- [ ] Valuation uncertainty, matched-tau experiments and other robustness extensions.

These are pending work, not completed results or authorization to implement them.
Midseason, late-season, dynamic switching and multi-season models are also outside
the completed preseason implementation.

## Historical Planning

The previous mixed task list is preserved in
[archive/TODO_before_one_team_cleanup.md](archive/TODO_before_one_team_cleanup.md).
It contains prior proposals and single-game milestones and is not the current checklist.
See [README.md](README.md) for the note index and model-status distinctions.
