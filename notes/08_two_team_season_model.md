# Two-Team Preseason Strategic Analysis

## Objective and Current Status

The revised two-team season model is now implemented under counterfactual 2019 lottery rules. It extends notes 06 and 07; it does not replace their one-team results. The earlier final-game model in note 05 remains a different specification.

## Experimental Design

- Equal background competing probabilities for A and B at 25/82, 35/82, 43/82 or 50/82.
- Each independently chooses C or T before the season; p_T=.20 for both teams.
- Eight environments: four matched strengths in same or different conferences; four action profiles each.
- Same conference: both West, four shared games, 78 background games each.
- Different conferences: A West, B East, two shared games, 80 background games each.
- Common eta_A=eta_B grid from 0 to .20 in increments .001. No actual team preference is estimated.
- Utility is current playoff probability plus eta times expected four-year draft player WS. No ordinary-win or championship reward.

## Background Placement

A replaces the GSW slot and B the POR slot from the saved forecast. In the same-conference case the remaining West has 13 fixed teams and the East 15. In the different-conference case B moves East and the fixed PHI slot moves West, preserving 15 teams in each conference. All 28 background names and forecast wins are unchanged. These are hypothetical strategic teams, not estimates of real Portland or Philadelphia tanking.

Conference placement, matchup frequency and the location of the fixed PHI threshold change together. This is a comparison of two specified environments, not a causal isolation of conference membership. Complete backgrounds are exported in background_standings.csv.

## Shared Games and Joint Records

For each action, p_i selects p_C or p_T against background opponents. Convert to odds r_i=p_i/(1-p_i), then q_A=r_A/(r_A+r_B) and q_B=1-q_A. This is an assumed relative-strength rule; not an empirical matchup estimate.

With strength 43/82, shared-game chances for A are .5 in CC, 172/211=.815166 in CT, .184834 in TC, and .5 in TT. Both teams tanking still produces a winner.

```text
X_A ~ Binomial(82-h, p_A), X_B ~ Binomial(82-h, p_B)
H ~ Binomial(h, q_A)
W_A = X_A + H; W_B = X_B + h-H
E[W_A] = (82-h)*p_A + h*q_A
Cov(W_A,W_B) = -h*q_A*(1-q_A)
```

X_A, X_B and H are independent conditional on actions. Final records are not independent. The strength labels describe background probabilities; final mean wins are exported and need not equal those labels. Background games remain a homogeneous independent approximation; other 28 records do not gain wins when the strategic teams lose.

## Joint Standings, Play-In and Draft Exposure

Enumerate all 83 by 83 possible final-record pairs. Target-containing ties are averaged over all permutations with a common total-order priority, used consistently for conference standings and draft ranks. Fixed-only ties retain label order. As in the one-team model, lottery ties average slot distributions rather than implement official pooled-chance draws.

For each ranking, enumerate the eight fair Play-In paths per conference, compressing identical qualifier sets by their multiplicity. Their Cartesian product represents all 64 joint paths. Every path has 16 playoff teams and 14 lottery teams. Participation in the Play-In means normal competition; regular-season tanking ends before it. The fair .5 game assumption is separate from the shared regular-season matchup rule.

Use the SAME joint qualifier set to obtain Q_A, Q_B and each lottery rank. Lottery teams use the saved exact 2019 matrix; qualifiers use record-ordered picks 15-30. Average all 30 pick probabilities against historical WS values. A hypothetical team retains its own pick. Standings-order caching reduces repeated work without dropping small-probability season outcomes. No Monte Carlo sampling or probability truncation is used.

## Strategic Solution

The equilibrium plot uses compact labels CC, CT, TC and TT: the first
letter is Team A's action and the second Team B's. C means compete and T
means tank. A label such as "{CT, TC}" lists two coexisting pure Nash
equilibria, not a randomized strategy. Interior mixed equilibria are exported
separately in `equilibria.csv`.

For all four profiles, export both payoff components and evaluate utilities across the common eta grid. A best response compares only one team's action while holding the opponent fixed. A pure Nash equilibrium permits no profitable unilateral deviation (utility tolerance 1e-10). Conditional threshold eta*=playoff loss/draft gain is reported separately for each team and opponent action when draft gain is positive.

Also export strict interior mixed equilibria when both teams are indifferent at interior mixing probabilities. These may coexist with pure equilibria. Boundary continua of mixed equilibria are not enumerated; this is not a complete enumeration of degenerate mixed sets. Equilibrium-grid summaries below do not assert continuous interval endpoints.

## Results: Conditional Thresholds

All 32 tested team/opponent conditions have positive draft gains. Above the threshold tank, below compete; at equality both are best responses.

| Conference | Strength | Team | Opponent C: eta* | Opponent T: eta* |
|---|---:|---|---:|---:|
| same | 25 | A | 0.021779 | 0.023839 |
| same | 25 | B | 0.021779 | 0.023839 |
| same | 35 | A | 0.073903 | 0.087467 |
| same | 35 | B | 0.073903 | 0.087467 |
| same | 43 | A | 0.107884 | 0.123101 |
| same | 43 | B | 0.107884 | 0.123101 |
| same | 50 | A | 0.120117 | 0.117045 |
| same | 50 | B | 0.120117 | 0.117045 |
| different | 25 | A | 0.006034 | 0.006358 |
| different | 25 | B | 0.005743 | 0.006037 |
| different | 35 | A | 0.049577 | 0.051542 |
| different | 35 | B | 0.038922 | 0.040185 |
| different | 43 | A | 0.106279 | 0.108951 |
| different | 43 | B | 0.090060 | 0.093803 |
| different | 50 | A | 0.120636 | 0.116791 |
| different | 50 | B | 0.117402 | 0.114443 |

## Selected Pure Equilibria

| Conference | Strength | eta=.05 | eta=.10 | eta=.15 |
|---|---:|---|---|---|
| same | 25 | TT | TT | TT |
| same | 35 | CC | TT | TT |
| same | 43 | CC | CC | TT |
| same | 50 | CC | CC | TT |
| different | 25 | TT | TT | TT |
| different | 35 | CT | TT | TT |
| different | 43 | CC | CT | TT |
| different | 50 | CC | CC | TT |

The first action is A and the second B. At strength 43 and eta=.10 the same-conference equilibrium is CC, while the different-conference equilibrium is CT. Equal strength does not guarantee equal playoff chances in different surrounding standings. These results demonstrate strategic interaction conditional on assumptions, not actual NBA behavior.

At strength 43 in the same conference, tanking against C becomes worthwhile around .107884, but against T around .123101. Between these thresholds each prefers the opposite action to its opponent, permitting the two asymmetric pure equilibria CT and TC and an interior mixed equilibrium. At strength 50 the threshold ordering reverses, allowing coordination instead. Consult the exported grid rather than extrapolate a universal monotonic result.

## Validation

- Exactly 15 teams per conference and unchanged 28 background forecast values.
- Normalized joint season distributions; analytic means and negative shared-game covariance.
- Per-path qualifier counts and independent .75/.25 seed-probability checks.
- Normalized pick distributions and agreement between joint qualification events and nonlottery pick mass.
- Same-conference A/B symmetry in CC and TT, plus CT/TC reversal.
- Threshold indifference, direct unilateral-deviation tests and mixed-equilibrium indifference.
- Independent tests: no-shared-game product distribution, all-shared-game win conservation, Play-In dependence, known coordination and matching-pennies games, and complete indifference.

All runtime checks and five unit tests passed. Saved lottery probabilities have eight-decimal rounding. Checks establish numerical consistency, not empirical validity.

## Reproduction and Generated Files

```bash
python3 -m src.season.run_two_team
python3 -m unittest src.season.test_two_team
python3 -m src.season.plot_two_team
```

The computation uses the Python standard library; plotting uses Matplotlib. Inputs are in config/season/two_team.json, the existing forecast config, 2019 matrix and season valuation snapshot. Exact input hashes and resolved parameters are saved with the outputs.

`results/season/two_team/` contains action_outcomes.csv (64 rows), pick_distributions.csv (1,920 rows), win_distributions.csv (5,312 rows), conditional_thresholds.csv (32 rows), payoff_matrices.csv, best_responses.csv, equilibria.csv (1,608 grid cases), joint_playoff_probabilities.csv, background_standings.csv, parameters.json, provenance.json and validation.json.

Plots in `figures/season/`: two_team_equilibria.pdf, two_team_thresholds.pdf and two_team_pick_distributions.pdf. The pick figure uses the 43-strength case; the equilibrium and threshold figures cover all strengths.

## Limitations and Remaining Work

Fixed background forecasts, assumed tanking and odds-based matchup effects, fair Play-In games, approximate ties, raw historical valuations, and no independent value of wins/seeding/championships remain material assumptions. Initial strengths are equal and preferences move along the equal-eta diagonal. The model has no switching, trades, protections, multi-season development or 2027 season comparison. A matched-schedule/background control, unequal-strength pairs, heterogeneous eta grid and uncertainty analysis would be additional experiments.

Implementation and documentation developed with Codex assistance. No actual-team tanking effect or preference weight is identified.

## Subsequent Extension

Note 11 now completes the selected 43/43 matched 2019 versus modeled 2027
comparison in both conference settings. Its distinct eligibility logic preserves
opening 7/8 outcomes and permits playoff/lottery overlap. The original 2019
results in this note are unchanged.
