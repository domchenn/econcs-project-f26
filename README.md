# CSCI3369 Economics and Computation Final Project


## Current preseason analysis

**Completed:** Warriors one-team base model, hypothetical team-strength one-team
analysis, and the revised two-team preseason model in both conference settings.

See the [note index and model status](notes/README.md) for current versus
historical work. Earlier single-game equilibria are not results of this season model.

The current one-team experiment compares current-season playoff opportunity
with future draft production:

```text
U(a) = Pr(current-season playoffs | a) + eta * E[draft player WS | a]
```

Start with [the season-model notes](notes/06_preseason_season_model.md), then
[the team-strength sensitivity](notes/07_team_strength_sensitivity.md).
These document the parameter choices, calculations, results and limitations.

Run from the repository root with Python's standard library:

```bash
python3 -m src.season.run_warriors
python3 -m src.season.run_strength_sensitivity
```

To regenerate the figures, install Matplotlib in your Python environment and run:

```bash
python3 -m src.season.plot_pick_distributions
python3 -m src.season.plot_standings_comparison
python3 -m src.season.plot_strength_sensitivity
```

| Location | Contents |
|---|---|
| `src/season/` | Preseason computation, payoff and plots |
| `config/season/` | Forecast inputs and assumed sensitivity grids |
| `data/processed/season/` | Snapshot of the existing 30-pick valuation input and provenance |
| `results/season/` | Action comparisons, all pick probabilities, standings illustrations and validation reports |
| `figures/season/` | PDF figures for the working writeup |
| `notes/06_preseason_season_model.md` | One-team model and Warriors example |
| `notes/07_team_strength_sensitivity.md` | Twelve hypothetical strength comparisons |

The 2019 lottery matrix is reused from `results/lottery_2019_exact.csv`.
Only the 43-win case is calibrated to the Warriors forecast. Tanking effects
are assumed scenarios. The 2019 rules are applied counterfactually to
2026--27 expectations; there is no season-level 2027 comparison yet.

The existing [Level 1 workflow](level1/README.md) and the earlier
[single-game strategic analysis](notes/05_two_team_game.md) remain separate
implementations with different utility specifications. Their numerical
results should not be presented as results of the revised playoff utility.
The current Overleaf working draft is edited separately; this update does
not overwrite `FinalProjectWriteup.tex` or `level1results.tex`.

## Completed One-Team Plots

- Warriors: [pick distributions](figures/season/warriors_pick_distributions.pdf)
  and [standings and draft outlook](figures/season/warriors_standings_and_draft.pdf).
- Hypothetical team strengths: [playoff opportunities and break-even weights](figures/season/team_strength_sensitivity.pdf).

## Two-Team Preseason Extension

Read [note 08](notes/08_two_team_season_model.md). Eight environments cover four
matched strength levels in same/different conferences, all four action profiles,
conditional best responses and Nash equilibria. Results are in
`results/season/two_team/`; configs in `config/season/two_team.json`.

```bash
python3 -m src.season.run_two_team
python3 -m unittest src.season.test_two_team
python3 -m src.season.plot_two_team
```

Plots: [equilibria](figures/season/two_team_equilibria.pdf),
[conditional thresholds](figures/season/two_team_thresholds.pdf),
[pick distributions](figures/season/two_team_pick_distributions.pdf).
The comparison changes conference backgrounds and shared-game counts together;
it does not isolate a causal conference effect. Computation is standard-library;
figures require Matplotlib. One-team outputs and legacy code are unchanged.

## Dominant Strategies

[Note 09](notes/09_dominant_strategies.md) distinguishes dominance from Nash
best responses and explains the two-team threshold and pick-distribution plots.

```bash
python3 -m src.season.dominant_strategies
python3 -m src.season.plot_dominant_strategies
```

See [the dominance plot](figures/season/two_team_dominant_strategies.pdf) and
`results/season/two_team/dominance_summary.md`. These are derived from the
existing payoff matrices; rerun them if those matrices change.

## Worked Payoff Matrices

[Note 10](notes/10_worked_payoff_matrices.md) explains four example matrices,
including unequal-strength teams. See [the annotated matrices](figures/season/two_team_payoff_examples.pdf).

```bash
python3 -m src.season.payoff_examples
python3 -m src.season.plot_payoff_examples
```

Full utility components and best responses are in
`results/season/two_team/payoff_examples.csv`.

Preference interpretation: [hypothetical eta examples](figures/season/eta_hypothetical_examples.pdf).
Regenerate with `python3 -m src.season.plot_eta_examples`. Values and team stories
are illustrative preferences, not fitted parameters or strategic classifications.
