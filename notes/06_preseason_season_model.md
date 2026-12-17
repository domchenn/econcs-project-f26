# One-Team Preseason Playoff and Draft Analysis

> Current update: the revised two-team preseason model is now implemented, alongside both completed one-team studies. See [note 08](08_two_team_season_model.md). Earlier statements below deferring the two-team model describe its previous status. The selected matched 43/43 modeled-2027 comparison is now completed in note 11.

## Objective

Determine when improved future draft prospects justify sacrificing current
playoff opportunity under the lottery system introduced in 2019.
The first case uses the Warriors' 2026-27 preseason expectations with 2019
rules applied counterfactually. This is not a forecast under actual 2027 rules.

## Relationship to Existing Work

- Reuse Dominic's exact 2019 lottery matrix.
- Reuse the existing Level 1 pipeline's four-year player WS estimates for
  picks 1-30. The new workflow snapshots those values; it does not claim a
  new valuation estimate. The original valuation study covered picks 1-16.
- Add joint playoff/lottery exposure and replace the ordinary-wins payoff
  for this experiment with current-season playoff probability.
- Preserve the existing `level1/` implementation and the single-game engine.
  Their utilities and notation differ. In particular, eta in the earlier
  single-game notes denotes effort effectiveness, not the preference weight
  defined below.

## Model and Parameter Choices

The action is binary: compete (C=0) or tank (T=1) for all 82 regular-season
games. This is a preseason commitment, not a strategy that switches after
observing results. Low team strength alone does not establish tanking.

The probability of a regular-season win under action a is p_a. Games are
independent with constant probability:

```text
W | a ~ Binomial(82, p_a)
Pr(W=w | a) = choose(82,w) * p_a^w * (1-p_a)^(82-w)
```

The [Opta preseason forecast dated October 14, 2026](https://theanalyst.com/articles/2026-27-nba-predictions-win-totals-finals-chances)
supplies a 43-win Warriors projection, so p_C=43/82. Forecasts for the other
29 teams are held fixed as fractional ranking thresholds. No in-season results
or subsequent injuries enter the calculation. The forecast calibrates expected
wins only; its full model is not reproduced. It reports 63.4% playoff probability,
whereas this simplified model produces 72.9%.

Choose p_T in {0.10,0.20,0.30}, not tau independently. The evenly spaced grid
spans hypothetical low-win outcomes; 10% is an extreme stress case. There is
no empirically estimated tanking effect or selected universal baseline.

```text
p_T = p_C * (1-tau)
tau = 1 - p_T/p_C
```

| p_T | Expected wins | Implied tau |
|---:|---:|---:|
| 0.30 | 24.6 | 0.427907 |
| 0.20 | 16.4 | 0.618605 |
| 0.10 | 8.2 | 0.809302 |

Within a run, the team chooses C or T; the analyst varies p_T between runs.

## Standings and Play-In

Top six in each conference qualify directly. Seeds 7-10 use the Play-In bracket.
All teams are assumed to compete normally in the Play-In, irrespective of
their regular-season action. No separate postseason effort equilibrium is solved.

Each Play-In game is an independent 50/50 event. Wanting to win does not imply
equal winning chances: 50/50 is a symmetric benchmark abstracting from team
strength and home advantage. Seeds 7/8 qualify with probability .75; seeds
9/10 with probability .25. Enumerate the eight possible three-game paths per
conference, or 64 joint paths. The SAME path determines playoff qualification
and the 14-team lottery pool, leaving 16 playoff teams in every outcome.

Target ties average insertion positions; lottery ties average slot distributions.
These approximate official tiebreakers and the pooled-chance lottery tie rule.
Other tied opponents have deterministic label order. Their ordering does not
affect target exposure in this fixed forecast fixture. The seed-probability
cross-check is specific to this Western Conference fixture, where no fixed
opponent threshold is an integer; it is not a general NBA standings implementation.

## Playoff Probability Calculation

Against the saved Western Conference thresholds:

| Target wins | Qualification route | Conditional qualification probability |
|---|---|---:|
| 43-82 | Direct, top six | 1 |
| 41-42 | Seeds 7/8 | .75 |
| 36-40 | Seeds 9/10 | .25 |
| 0-35 | Miss Play-In | 0 |

These are environment-specific thresholds, not universal NBA cutoffs.
With p_C=43/82, summing the binomial probabilities gives:

```text
Pr(W>=43) = 0.544682
Pr(41<=W<=42) = 0.165417
Pr(36<=W<=40) = 0.241266
Pr(playoffs | C) = 0.544682 + .75*.165417 + .25*.241266 = 0.729061
```

Use the same integration with p_T for each tanking scenario.

## Pick Probabilities and Draft Rewards

For each win total and postseason outcome, rank non-playoff teams worst-first
and apply the appropriate row of the saved 2019 lottery matrix. Playoff teams
receive record-ordered picks 15-30. Average over all modeled outcomes:

```text
E[d_P | a] = sum_{p=1}^{30} Pr(P=p | a) * d_p
```

d_p is raw historical mean four-year player WS. It is not causal additional
team wins. Use the whole pick distribution rather than a top-five cutoff.
The value of a rounded expected pick is not the expected pick value.

The three worst teams each have a 14% chance at pick No. 1, not a 14% chance
at each of picks 1-3. Conditional on the worst record, the matrix gives
14.000%, 13.417%, 12.749%, 11.972%, 47.862% for picks 1-5. A season-averaged
distribution differs because the target is not guaranteed to finish worst.

## Utility and Optimality Condition

```text
U(a) = Pr(current-season playoffs | a) + eta * E[d_P | a]
```

A playoff appearance is worth one utility unit. Eta >= 0 is utility per
expected draft player WS, including delayed arrival. It is not a probability
and is not restricted to [0,1]. There is no separate delta or ordinary-win
reward here. The playoff term refers to this season, before the draft; the
draft term does not predict future playoff qualification with the drafted player.

Tanking is preferred when:

```text
eta * (E[d_P | T] - E[d_P | C]) > Pr(playoffs | C) - Pr(playoffs | T)
```

For positive draft gain, eta* = playoff probability lost / draft WS gained.
Above eta* choose T; below choose C; equality is indifference. If there is no
playoff loss but a positive draft gain, any eta>0 favors T in this specification.
The threshold formula requires a positive denominator; it is not a universal
classification for arbitrary negative or zero draft gains.

## Results

| Action | Expected wins | Playoff probability | Expected draft WS | Break-even eta |
|---|---:|---:|---:|---:|
| Compete | 43.0 | 72.9061% | 7.832105 | -- |
| Tank p_T=.30 | 24.6 | .139343% | 14.672089 | .106384 |
| Tank p_T=.20 | 16.4 | .0000201% | 14.848365 | .103910 |
| Tank p_T=.10 | 8.2 | approximately zero | 14.848836 | .103903 |

At eta=.10, C is preferred in all three comparisons; at eta=.20, T is preferred.
This identifies conditional decisions, not the Warriors' actual preferences.
Little further draft reward comes from reducing p_T from .20 to .10 because
the team is already overwhelmingly likely to finish last against fixed opponents.

The standings figure orders teams at projected mean wins: GSW is sixth in
the West at 43 wins and fifteenth at 24.6. This is not the expectation of
random ranks or a realized season. The draft panels integrate all outcomes.
For p_T=.30, expected pick number changes from 17.9155 to 3.8774.

## Validation

- All binomial and pick distributions sum to one, allowing for matrix rounding.
- Playoff probability equals the mass on picks 15-30.
- Every postseason path has 16 playoff and 14 lottery teams.
- Enumerated playoff probabilities match the independent .75/.25 seed formulas.
- Identical probabilities for the two actions give identical outcomes.
- Utilities are equal at the threshold and classifications match either side.

All implemented checks passed. Enumeration has no Monte Carlo sampling error,
but these checks do not establish empirical validity of assumptions.

## Generated Files and Reproduction

Run from the repository root:

```bash
python3 -m src.season.run_warriors
python3 -m src.season.plot_pick_distributions
python3 -m src.season.plot_standings_comparison
```

The computation needs the standard library; plotting needs Matplotlib.
Inputs and their hashes are recorded in `data/processed/season/provenance.json`.

- `config/season/warriors_preseason.json`: all 30 forecast values and assumptions.
- `results/season/preseason_comparison.csv`: three binary comparisons.
- `results/season/pick_distributions.csv`: all 30 pick probabilities per action.
- `results/season/utility_sensitivity.csv`: illustrative eta comparisons.
- `results/season/projected_standings.csv`: ranking-at-mean illustrations.
- `results/season/draft_outlook.csv`: mean picks, modal picks and rewards.
- `results/season/validation.json`: numerical checks.
- `figures/season/warriors_pick_distributions.pdf`.
- `figures/season/warriors_standings_and_draft.pdf`.

Copy the figure PDFs into the Overleaf figures folder when needed. The current
Overleaf writeup is separate from the older LaTeX foundation files in this repo.

## Limitations and Next Steps

Current implementation ends with the two completed one-team studies.
The revised two-team season game is deferred until Dominic explicitly asks.

- Fixed opponent thresholds omit uncertainty and do not enforce schedule accounting.
- No opponent responses, shared-game coupling, or strategy switching are modeled.
- No empirically identified tanking intervention, preference weight, or lineup effect.
- No independent value of wins, seeding, championships, revenue or development.
- Raw draft valuations retain sampling variation; no bootstrap robustness here yet.
- Simplified postseason and tie rules; own pick retained, no trades or protections.
- No revised season-level 2027 comparison or two-team equilibrium has been completed.

The next completed extension is documented in
`notes/07_team_strength_sensitivity.md`. Two strategic teams require joint
standings, coherent shared-game assumptions, four action profiles, best responses
and Nash equilibria. Earlier single-game equilibria are not season-model results.

Implementation and explanatory notes were developed with Codex assistance.
