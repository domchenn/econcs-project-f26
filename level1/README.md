# Level 1 — One strategic team

This directory contains the new analysis. The original project files remain
read-only inputs. Python 3's standard library is sufficient to run Level 1.

## Run from the repository root

```bash
python3 level1/src/fetch_data.py       # optional when raw snapshots are present
python3 level1/src/aggregate_data.py
python3 level1/src/run_level1.py
python3 level1/src/sensitivity.py
python3 level1/src/plot_sensitivity.py
```

The fetch step requires internet access. All other steps use local files.
Generated files are written inside `level1/`.

## Data and provenance

* `data/raw/manifest.json` records pinned GitHub commits, URLs and SHA-256
  checksums for the game log, lottery records, draft history and player stats.
* `data/official_2026.csv` supplements the lottery history with the NBA's
  [2026 tiebreaker records](https://pr.nba.com/2026-nba-draft-tiebreakers/)
  and [lottery results](https://pr.nba.com/2026-nba-draft-lottery-results/).
* `data/processed/historical_standings.csv` contains 30 teams per year for
  2019–2026. The game source labels some Play-In and NBA Cup finals as
  regular season. `aggregate_data.py` applies season end dates and excludes
  Cup finals to reconstruct regular-season records. Shortened seasons use
  actual games played. The top-pick records are checked against these standings.
* `historical_weak_teams.csv` and `weak_team_summary.csv` contain the two
  historical groups. The bottom three are selected by winning percentage,
  with team ID breaking ties. The top-pick group uses the team whose record
  the pick represents. These are descriptive benchmarks for observed wins.
* `historical_draft_values.csv` contains each player's first four seasons of
  Win Shares. Missing NBA seasons count as zero. Aggregate team rows prevent
  double counting traded players. The first 16 pick means are checked against
  the original project's `results/draft_pick_values.csv`.
* `draft_values_30.csv` extends the first-round values through pick 30 so a
  team that leaves the lottery still has a reward. Older drafts can lack
  later picks, so each mean uses its available observations. For the extension,
  the isotonic curve pools adjacent increases while keeping the original first
  16 values fixed.
* `draft_value_bootstrap.csv` contains 10,000 resampled draft-cohort means.
  The seed is 42. The Python generator differs from the original project's
  NumPy generator. The draws preserve dependence between picks in a cohort.
* `lottery_probabilities.csv` and `lottery_rewards.csv` reorganize the existing
  project's exact probability matrices and reward tables. The 2027 rows are
  conditional on the original model's floor enforcement and absence of
  binding historical restrictions.

The game log and lottery file are community datasets. The latter can contain
inconsistent labels or records outside the top three. Only the top-three
records are used, and they are checked against the reconstructed standings.
The 2026 supplement records the original franchises for the top three picks.

## Model

The configuration in `config/scenarios.json` contains synthetic fixed records
for the other 29 teams. A scenario specifies wins so far, games remaining and
the target team's competitive strength `s`. Actions are `C = 0` and `T = 1`.

```text
p(s,a) = s(1 - tau*a)
W = wins_so_far + Binomial(games_remaining, p(s,a))
U^M(a) = E[W|a] + lambda * eta * E[D_M|a]
Delta U_M = U^M(T) - U^M(C)
```

`D_M` is four-year player Win Shares as a draft reward proxy. `eta` converts
that proxy to win-equivalent utility. `lambda` discounts the aggregate future
reward once. The model sums over every possible win total and averages over
target-team ties. `critical_lambda` is the break-even discount factor when
the draft gain and `eta` are positive. It may exceed one.

The 2019 scenario assumes conference seeds 1–8 qualify for the playoffs.
The 2027 scenario fixes the loser of each 7/8 Play-In game to seed 8. Other
teams' tied records use a stable team ID order and the target is inserted
uniformly among its ties. This is an approximation to official tie handling.
The same underlying standings are used for both mechanisms. Outcomes outside
the lottery use the inverse record order of the other first-round picks.

The fixed standings, postseason outcomes, and win probabilities are scenario
assumptions. The model omits postseason utility, second-round picks, trades,
and discipline. It does not enforce league-wide game accounting as the
target's record changes. The 2027 historical restrictions are nonbinding.
The conversion and discount parameters are illustrative and need sensitivity
analysis. Level 1 identifies the preferred action in a fixed environment.
Dominance and Nash equilibrium require the strategic opponents in Level 2.

## Outputs

* `results/win_distributions.csv` and `eligibility_by_wins.csv` show the path
  from wins to eligibility and rewards.
* `results/action_comparison.csv` gives the two utilities and break-even factor.
* `results/mechanism_comparison.csv` compares the change in `Delta U`.
* `results/sensitivity_results.csv` varies strength, tanking effect, discount,
  conversion and valuation specification.
* `results/bootstrap_summary.csv` gives percentile intervals and the fraction
  of cohort draws favoring each action at baseline parameters. These fractions
  describe sensitivity to historical valuation estimates.
* `figures/utility_difference.pdf` and `preferred_action.pdf` show the strength
  and tanking-effect grid at the baseline preference parameters. SVG versions
  are also generated.
