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

## Pending Work

The revised two-team season model is **not implemented**. Do not start it
until Dominic explicitly requests it. No season-level two-team equilibria
or 2027 comparison have been produced under the revised utility.

[TODO.md](TODO.md) is the current checklist. The prior mixed checklist is
preserved under `archive/` for reference. Existing foundation LaTeX and Level 1
files describe earlier specifications; the working Overleaf draft is updated separately.
