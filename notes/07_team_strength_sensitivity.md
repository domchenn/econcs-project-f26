# One-Team Sensitivity to Competitive Strength

> Current update: the revised two-team preseason model is now implemented, alongside both completed one-team studies. See [note 08](08_two_team_season_model.md). Earlier statements below deferring the two-team model describe its previous status. The selected matched 43/43 modeled-2027 comparison is now completed in note 11.

## Objective

Broaden the Warriors worked example to hypothetical teams with different
prospects when competing. Ask how much emphasis on future draft production
is required to justify sacrificing current playoff opportunity.

## Experimental Design

- Expected competing wins: 25, 35, 43 and 50, with p_C = expected wins / 82.
- Tanking probabilities: .10, .20 and .30.
- Twelve separate binary C-versus-T comparisons, not a choice among intensities.
- The same Western Conference slot and other 29 projections in every case.
- The same 2019 lottery matrix, 30-pick valuations, postseason and tie assumptions.
- Only 43 expected wins corresponds to the Warriors forecast; other cases are hypothetical.

Each action uses the existing binomial-season, joint Play-In and draft engine
from `src/season/run_warriors.py`. The tanking probability is selected directly,
and its implied relative effect is tau=1-p_T/p_C.

## Results

| Expected competing wins | Compete playoff chance | Compete draft WS | eta* at p_T=.10 | eta* at p_T=.20 | eta* at p_T=.30 |
|---:|---:|---:|---:|---:|---:|
| 25 | .1857% | 14.635474 | .008701 | .008720 | .012647 |
| 35 | 18.0342% | 11.155311 | .048827 | .048833 | .050884 |
| 43 | 72.9061% | 7.832105 | .103903 | .103910 | .106384 |
| 50 | 98.0065% | 6.392203 | .115893 | .115899 | .118199 |

Eta* equals playoff probability lost divided by expected draft WS gained.
Every comparison has a positive draft gain. Tank above the threshold,
compete below it, and be indifferent at equality.

For 35 expected competing wins and p_T=.30:

```text
eta* = (0.180342 - 0.001393) / (14.672089 - 11.155311) = 0.050884
```

The team sacrifices about 17.895 percentage points of playoff probability
and gains 3.516778 expected draft WS. This threshold is lower than .106384
in the matched 43-win Warriors example.

## Interpretation

Within this grid and fixed environment, stronger competing teams have higher
break-even weights. At eta=.10, the 25- and 35-win teams tank in all three
scenarios, while the 43- and 50-win teams compete. At eta=.20, all comparisons
favor tanking. These are conditional preferences, not actual team behavior.

The result supports a broader pattern in this particular model: weaker teams
need less weight on future draft production to justify sacrificing current
playoff opportunity. It is not a general monotonicity theorem. The utility
also omits championship and seeding benefits for strong teams.

## Important Parameter Qualification

Holding p_T fixed does not hold tau fixed. For the 25-win case, p_T=.30
means 24.6 expected tanking wins: only .4 fewer wins and tau=.016. For
the 50-win case, the same p_T sacrifices 25.4 expected wins and tau=.508.
Thus the grid compares strengths against common low-win outcomes; it is
not a controlled comparison with constant proportional effort effects.
The very small change in the 25-win/.30 cell should be interpreted as such,
despite the binary tank label. A separate fixed-tau experiment could investigate
whether the pattern holds when proportional effects are matched.

Because p_T and the environment are fixed, tanking outcomes repeat across
strengths; competing outcomes and the threshold change. No actual NBA team
other than the calibrated Warriors case is being reconstructed.

## Validation

- All win and pick probabilities sum to one at the saved numerical precision.
- Playoff probability matches the mass on picks 15-30.
- All tested draft gains are positive and playoff sacrifices nonnegative.
- Utilities are equal at each threshold and select the expected action above/below it.
- The 43-win cases reproduce the earlier Warriors thresholds and rewards.

All checks passed for 12 comparisons. Model limitations in
`notes/06_preseason_season_model.md` still apply.

## Generated Files and Reproduction

```bash
python3 -m src.season.run_warriors
python3 -m src.season.run_strength_sensitivity
```

- `config/season/strength_sensitivity.json`: parameter grid and interpretation.
- `results/season/strength_sensitivity.csv`: all twelve comparisons and action choices.
- `results/season/strength_pick_distributions.csv`: full pick exposures per comparison.
- `results/season/strength_summary.md`: generated readable table.
- `results/season/strength_validation.json`: check report.
- `figures/season/team_strength_sensitivity.pdf`: competing playoff
  probabilities and a heatmap of the twelve break-even weights.

Generate the figure after the computation:

```bash
python3 -m src.season.plot_strength_sensitivity
```

## Next Steps

The revised two-team season model has not been started. It is deferred
until Dominic explicitly asks to begin it; the items below are possible
later work, not current implementation tasks.

- Integrate this table and its qualification into the working writeup.
- Specify two-team joint standings and shared-game accounting before solving payoffs.
- Evaluate C/C, C/T, T/C and T/T profiles and identify best responses and equilibria.
- Carry out a selected, matched season-level 2027 comparison only after joint rules are specified.
- Examine valuation uncertainty and alternative postseason/strength assumptions as time permits.

Implementation and explanatory notes were developed with Codex assistance.
