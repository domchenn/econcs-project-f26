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
2026--27 expectations. A selected matched modeled-2027 comparison is now
completed for the 43/43 pair; see note 11.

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

## Matched 2019 versus Modeled 2027 Comparison

[Note 11](notes/11_mechanism_comparison.md) documents the 43/43 comparison in
both conference settings, including eligibility overlap, full Play-In paths,
conditional thresholds and equilibria. Season outcomes and playoff opportunities
are matched across mechanisms. Results are in `results/season/mechanism_comparison/`.

```bash
python3 -m src.season.mechanism_comparison
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison
python3 -m src.season.plot_mechanism_comparison
```

Plots: [equilibria](figures/season/mechanism_comparison_equilibria.pdf),
[thresholds](figures/season/mechanism_comparison_thresholds.pdf), and
[draft rewards](figures/season/mechanism_comparison_draft_rewards.pdf).
The 2027 matrix retains the repo's modeled top-12 procedure and nonbinding
historical restrictions. Results apply to these selected cases and eta grid,
not a universal conclusion that tanking is eliminated.

## Mechanism Robustness and Presentation

[Note 12](notes/12_mechanism_strength_robustness.md) compares both mechanisms at
25/25, 35/35, 43/43 and 50/50, with p_T=.20 and eta through .30. The modeled
reform reduces tanking incentives in these cases, but does not eliminate them:
at eta=.25 the 50-strength pairs have TT in both conference settings.

```bash
python3 -m src.season.mechanism_robustness
python3 -m src.season.check_2027_published_odds
python3 -m src.season.plot_mechanism_robustness
```

Plots: [expanded equilibria](figures/season/mechanism_robustness_equilibria.pdf)
and [draft gains](figures/season/mechanism_robustness_draft_gains.pdf).
Outputs are separate in `results/season/mechanism_robustness/`; earlier results
are preserved. Sixteen rounded category probabilities match published NBA values;
this coarse check does not verify the full drawing procedure or historical restrictions.

The [presentation brief](notes/presentation_brief.md) prioritizes tomorrow morning's
presentation; the paper is now due Friday. It is an outline, not a completed deck.

## Unequal-Strength Mechanism Comparison

[Note 13](notes/13_unequal_strength_mechanisms.md) compares 35/43 and 43/50 in
both settings under both mechanisms, with a worked payoff/deviation example.
See the [equilibrium figure](figures/season/mechanism_unequal_equilibria.pdf).
Outputs are in `results/season/mechanism_unequal/`; earlier outputs are unchanged.

```bash
python3 -m src.season.mechanism_unequal
python3 -m src.season.plot_mechanism_unequal
```

## Tanking-Probability Sensitivity

[Note 14](notes/14_tanking_probability_sensitivity.md) repeats 43/43 and 35/43
with p_T=.10/.20/.30 in both conference settings. All 48 paired conditional
comparisons, using the full-sample baseline valuation, have smaller draft gains and higher thresholds under modeled 2027;
exact high-eta equilibrium profiles can still vary. See the
[equilibrium sensitivity figure](figures/season/mechanism_tank_sensitivity_equilibria.pdf).

```bash
python3 -m src.season.mechanism_tank_sensitivity
python3 -m src.season.plot_mechanism_tank_sensitivity
```

Separate outputs: `results/season/mechanism_tank_sensitivity/`. Tanking probabilities
are assumed scenarios rather than empirical estimates.

## Independent Preference Weights

[Note 15](notes/15_heterogeneous_preferences.md) varies eta_A and eta_B independently
for 43/43 and 35/43 in both conference settings and under both mechanisms (p_T=.20).
All 2,408 diagonal cases reproduce the previous common-weight results.

```bash
python3 -m src.season.heterogeneous_preferences
python3 -m src.season.plot_heterogeneous_preferences
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison src.season.test_heterogeneous_preferences
```

[43/43 map](figures/season/heterogeneous_preferences_A43_B43.pdf),
[35/43 map](figures/season/heterogeneous_preferences_A35_B43.pdf).
Outputs: `results/season/heterogeneous_preferences/`; the complete grid is gzip
compressed and pure-equilibrium runs provide a compact lossless alternative.

### Equilibrium efficiency and league objectives

Run `python3 -m src.season.equilibrium_efficiency` followed by `python3 -m src.season.plot_equilibrium_efficiency`. Saved season games are evaluated for Pareto improvements, combined two-team utility, and separate competition/draft-assistance objectives. Outputs are in `results/season/equilibrium_efficiency/`; methodology and limits are in [note 16](notes/16_equilibrium_efficiency_and_league_objectives.md). These policy proxies do not estimate comprehensive NBA welfare. PDF-only figures are `figures/season/equilibrium_efficiency.pdf` and `figures/season/league_draft_assistance.pdf`.

Matched league policy sensitivity: `python3 -m src.season.league_objectives`; see [note 17](notes/17_matched_league_objectives.md). Competition and fixed-target draft assistance are scored at the same Nash outcomes, retaining equilibrium-selection bounds. League weights are assumptions, not revenue estimates.

Normalization check: `python3 -m src.season.league_normalization` computes analytical crossings and selection-aware ranking intervals under scenario-specific and fixed pick-value assistance scales. See note 17 and `figures/season/league_normalization_sensitivity.pdf`; numerical league-weight thresholds depend on scale.

Draft valuation sensitivity: `python3 -m src.season.valuation_robustness` and `python3 -m src.season.plot_valuation_robustness`. See [note18](notes/18_draft_valuation_robustness.md). Full-sample smoothing and early-era values retain the baseline contrast; modern-era values do not. Baseline findings must not be described as universal across valuations.

## Final paper handoff

Use [note19](notes/19_final_paper_handoff.md) for consolidated findings, replacement abstract/conclusion, modeling choices and claims audit; [note20](notes/20_related_work.md) for sourced related work; and [note21](notes/21_submission_readiness.md) for reproduction and remaining author tasks. Run `python3 scripts/check_final_research.py` for a read-only audit. Existing LaTeX and working-paper ZIPs are not updated final submissions.

Final input audit: `python3 -m src.season.final_input_audit`; [note22](notes/22_final_input_and_mechanism_audit.md) documents raw reconstruction, official-rule verification boundaries and pickwise draft-gain explanations. Figure: `figures/season/valuation_gain_decomposition.pdf`. Detailed official constraint enforcement and external data completeness remain limitations.
