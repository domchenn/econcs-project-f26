# CSCI3369 Economics and Computation Final Project

## Current preseason analysis

**Completed:** (1) the Warriors one-team base model and (2) the hypothetical
team-strength one-team base model. **Not implemented:** the revised two-team
season game. That work is deferred until Dominic explicitly asks to begin it.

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
| `figures/season/` | PDF and PNG figures for the working writeup |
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

PNG previews accompany each PDF in `figures/season/`.
