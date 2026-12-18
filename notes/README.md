# Notes and Current Model Status


## Completed Current One-Team Analysis

| Note | Scope | Results and plots |
|---|---|---|
| [06: Warriors one-team base model](06_preseason_season_model.md) | Preseason 43-win calibration, assumed p_T values, playoff/draft utility | `results/season/preseason_comparison.csv`; `figures/season/warriors_pick_distributions.pdf`; `figures/season/warriors_standings_and_draft.pdf` |
| [07: Team-strength one-team base model](07_team_strength_sensitivity.md) | Twelve hypothetical comparisons with fixed opponents | `results/season/strength_sensitivity.csv`; `figures/season/team_strength_sensitivity.pdf` |

These are the current season-model findings. Their utility is playoff
probability plus eta times expected draft player WS. Both are one-team
decision problems; neither computes strategic-opponent best responses or equilibria.

## Reusable Foundation and Historical Analysis

| Note | How to read it now |
|---|---|
| [01: 2019 lottery](01_lottery_2019.md) | Reusable lottery calculation; matrix used in the current one-team studies |
| [02: Modeled 2027 lottery](02_lottery_2027.md) | Earlier mechanism implementation and assumptions; not a completed season-model comparison |
| [03: Draft valuation](03_draft_valuation.md) | Original 1-16 pick empirical study; current season inputs use the existing Level 1 extension through pick 30 |
| [04: Expected and marginal rewards](04_expected_draft_values.md) | Reusable draft-reward analysis; its earlier wins-based strategic condition is superseded for the current season model |
| [05: Historical single-game model](05_two_team_game.md) | Earlier final-game utility and notation; not the revised two-team season model |
| [Brain dump](brain_dump.md) | Historical brainstorming, not a completion checklist or settled specification |

## Completed Two-Team Extension

[08: Two-team preseason model](08_two_team_season_model.md) documents same/different
conference environments, all four strength levels, joint records, best responses,
pure and interior mixed equilibria, validation and plots. Results are in
`results/season/two_team/`. The original note 05 remains the historical final-game model.

[09: Dominant strategies and graph interpretation](09_dominant_strategies.md)
adds payoff-based dominance classifications and explains the threshold and
pick-distribution figures.

[10: Worked payoff matrices](10_worked_payoff_matrices.md) compares equal-strength
43/43 and unequal-strength 35/43 pairs in both conference settings, with
best-response and Nash markers.

[11: Matched mechanism comparison](11_mechanism_comparison.md) applies the
2019 and modeled 2027 rules to identical 43/43 season and Play-In outcomes
in both conference settings.

## Pending Work

[12: Mechanism comparison across strengths](12_mechanism_strength_robustness.md)
extends both mechanisms to 25/25, 35/35, 43/43 and 50/50, with eta through .30.
[Presentation brief](presentation_brief.md) gives the story, selected figures and
likely questions for tomorrow morning. The paper is now due Friday.

The matched strength comparison is complete; valuation uncertainty and
history-dependent restrictions remain possible robustness work.
[TODO.md](TODO.md) records current status. Existing foundation LaTeX files and the
working Overleaf draft are maintained separately.

[13: Unequal-strength mechanism comparison](13_unequal_strength_mechanisms.md)
adds 35/43 and 43/50 pairs, the corresponding equilibrium figure and a worked
Nash check in which the stronger team tanks while the weaker team competes.

[14: Tanking-probability sensitivity](14_tanking_probability_sensitivity.md)
repeats 43/43 and 35/43 at p_T=.10, .20 and .30 in both settings. It distinguishes
the stable direction of the reform effect from changes in exact equilibria.

[15: Independent preferences](15_heterogeneous_preferences.md) extends both mechanisms to separate eta_A and eta_B for 43/43 and 35/43, including diagonal regression checks and two-dimensional Nash maps.

- [16: Equilibrium efficiency and league objectives](16_equilibrium_efficiency_and_league_objectives.md): Pareto and utilitarian benchmarks, all returned Nash outcomes, separate competition/assistance proxies and conditional bottom-three allocation.
- [17: Matched league objectives](17_matched_league_objectives.md): competition/assistance scores in identical scenarios, league preference sensitivity and equilibrium-selection bounds.
- Note 17 now includes analytical league-weight crossings, a fixed pick-value normalization check, interval rankings and equilibrium-selection bounds; run `python3 -m src.season.league_normalization`.
- [18: Draft valuation robustness](18_draft_valuation_robustness.md): full30-pick curve audit and revaluation; smoothing/early sample retain the main contrast, modern sample materially changes it.
- Note18 now includes multiplicative level/shape diagnostics: restoring the modern mean yields2/12 baseline contrasts; lowering only baseline level retains12/12.

## Final write-up handoff

- [19: Final paper handoff](19_final_paper_handoff.md): central contribution, draft abstract/conclusion, verified findings, modeling rationale and claim corrections.
- [20: Related work](20_related_work.md): focused sourced discussion and bibliography; not a comprehensive review.
- [21: Submission readiness](21_submission_readiness.md): reproducibility commands, audit evidence, remaining author/LaTeX tasks and stop rule.
- [22: Final input and mechanism audit](22_final_input_and_mechanism_audit.md): official-source scope, independent688-observation raw reconstruction, and pickwise explanations of modern valuation exceptions.
