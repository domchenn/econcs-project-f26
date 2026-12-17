# Dominant Strategies and Reading the Two-Team Figures

## Objective

Distinguish a preferred action regardless of the opponent's choice from a
best response to one particular action. This extends note 08 using its existing
payoff matrices; no season assumptions or physical outcomes are changed.

## Payoff Definition

For each team, compute two gaps U(T)-U(C): one against opponent C and one
against opponent T. Both negative means C is strictly dominant; both positive
means T is strictly dominant. Opposite signs mean neither dominates: the best
response depends on the opponent.

If one gap is zero and the other favors an action, that action is weakly dominant.
If both are zero, the team is indifferent against both actions. The implementation
keeps these cases separate with utility tolerance 1e-10. This is different from
Nash equilibrium, which compares against the action actually chosen by the opponent.

## Exact Threshold Interpretation

All tested conditional draft gains are positive. Let eta_C be the break-even
weight against a competing opponent, and eta_T against a tanking opponent.

- Below min(eta_C,eta_T), C is strictly dominant.
- Above max(eta_C,eta_T), T is strictly dominant.
- Strictly between them, the preferred action depends on the opponent.
- At the endpoints, inspect indifference and weak dominance; do not classify
  rounded thresholds as strict comparisons.

The numerical grid has 3,216 team-level cases: eight environments, 201 common
eta values and two teams. The separate range table has 16 rows and gives exact
computed threshold bounds independent of whether the grid hits an endpoint.

## Worked Example: Same Conference, 43-Strength

Both teams have thresholds:

| Opponent | Break-even eta |
|---|---:|
| Competes | 0.1078842202 |
| Tanks | 0.1231012380 |

At eta=.10, competing pays more against either action, so C is strictly dominant.
At eta=.115, tank against C but compete against T: neither action dominates.
The pure equilibria are CT and TC. At eta=.15, T is strictly dominant.
A team being indifferent at one threshold does not mean its opponent is also
indifferent, or that every profile is an equilibrium.

At strength 50, the same-conference bounds reverse: approximately .120117
against C and .117045 against T. Between them the team prefers to match the
opponent, supporting CC and TT equilibria. This is a different best-response
pattern, not a contradiction.

## Reading the Conditional-Threshold Plot

`two_team_thresholds.pdf` is not itself an equilibrium plot.

- Horizontal axis: competing strength level; p_C equals the label divided by 82.
- Vertical axis: the eta value at which a team is indifferent between C and T
  against the specified opponent action. It is a utility weight, not a probability.
- Blue: team A; orange: team B.
- Solid line: opponent competes; dashed line: opponent tanks.
- Above a plotted threshold tanking is the better response; below it competing
  is the better response. On the threshold the team is indifferent.

At the same-conference 43 point, compare your eta with .107884 and .123101
as in the example above. A and B have identical thresholds in this environment,
so the orange curves cover the blue curves. In different conferences, equally
strong teams face different background standings and therefore different thresholds.
Lines connect four tested strengths as a visual aid; intermediate strengths
have not been evaluated by this plot.

## Reading the Pick-Distribution Plot

`two_team_pick_distributions.pdf` shows the 43-strength case, not every strength.
The upper row is A, the lower B; the left column is same conference and the
right different conference. At every pick, each bar represents its probability
under one action profile. The first letter ALWAYS refers to A and the second to B.

- CC: both compete.
- CT: A competes, B tanks.
- TC: A tanks, B competes.
- TT: both tank.

For A, compare CC with CT to hold A competing while changing B's action;
compare TC with TT to hold A tanking while changing B's action. For B, compare
CC with TC when B competes, and CT with TT when B tanks.

The distribution shifts toward early picks when the displayed team tanks.
When both tank, they compete for the worst positions, so their distributions
can differ from a lone tanking team's. Each profile's 30 probabilities sum to
100% within a panel; a single group of four bars at a pick need not sum to 100%.
The dashed line separates lottery picks 1-14 from nonlottery picks 15-30.
These are conditional outcomes for all four profiles, NOT a statement that
all four profiles are equilibria. They do not depend on eta; eta changes which
profile is preferred. Payoffs also require current playoff probabilities and
historical pick values, so this chart alone cannot identify a best response.

## Reproduction and Files

After the two-team calculation:

```bash
python3 -m src.season.dominant_strategies
python3 -m src.season.plot_dominant_strategies
python3 -m unittest src.season.test_two_team
```

- `results/season/two_team/dominant_strategies.csv`: team-by-team grid classifications and both payoff gaps.
- `results/season/two_team/dominance_ranges.csv`: lower/upper thresholds and contingent responses.
- `results/season/two_team/dominance_summary.md`: readable table.
- `results/season/two_team/dominance_validation.json`: payoff/response and equilibrium checks, source hash.
- `figures/season/two_team_dominant_strategies.pdf`: four panels separating team and conference.

Validation compares every gap with saved best responses and verifies that
strictly dominant actions occur in every saved pure equilibrium. An independent
unit test checks all strict/weak/indifferent/opponent-dependent categories.
All checks and six unit tests passed. Computation is standard-library; plotting
requires Matplotlib. All assumptions and limitations of note 08 still apply.
Implementation and documentation developed with Codex assistance.

## Interpreting Eta Before the Strategic Results

`figures/season/eta_hypothetical_examples.pdf` is an explanatory illustration,
not another computed result. Three hypothetical teams are assigned eta=.02,
.10 and .15 to illustrate differing priorities. These are not estimates for
actual franchises or empirically identified ranges. The displayed 0-.20 interval
is the tested interval, not the allowed parameter domain. Strength and preferences
remain separate, and a narrative label alone does not determine an optimal action.
At eta=.10, one additional expected draft player WS offsets .10 in playoff
probability in utility, not a predicted causal increase in playoff probability.

Regenerate with `python3 -m src.season.plot_eta_examples`.
