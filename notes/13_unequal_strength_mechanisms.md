> Final-paper qualification (December18): numerical claims below use the full-sample baseline valuation unless explicitly stated otherwise. Modern-era values materially change and can reverse equilibrium contrasts; see [note18](18_draft_valuation_robustness.md) and [final handoff](19_final_paper_handoff.md). Earlier presentation wording is historical.

# 13. Unequal-Strength Mechanism Comparison

## Purpose and setup

Do the reform findings depend on both strategic teams being equally strong?
We test A/B strength pairs 35/43 and 43/50 under both mechanisms and conference
settings. Strength labels set background competing probabilities to strength/82;
they are not guaranteed final records. Both teams use assumed tanking probability
.20. Their common preference weight varies from 0 to .30 in .001 steps.

The existing paired engine enumerates possible joint records and consistent
Play-In paths. It does not use a finite Monte Carlo season sample. Within each
experiment, identical physical outcomes feed the 2019 and modeled 2027 rules.
The shared-game rule remains odds-based, with four games in the same conference
and two across conferences. Teams' probabilities of winning a shared game sum to
one even when their strengths differ. All background placement, valuation, tie
handling and rule assumptions follow notes 08, 11 and 12.

## Findings

At eta=.15, all four experiments have TT under 2019 and CC under modeled 2027.
Thus the central reform result persists for these unequal-strength pairs.
It remains conditional: at eta=.25 the 43/50 pairs have TT under both mechanisms.

| Conference | A/B strengths | eta | 2019 pure Nash | Modeled 2027 pure Nash |
|---|---|---:|---|---|
| Same | 35/43 | .10 | TC | CC |
| Same | 35/43 | .15 | TT | CC |
| Same | 35/43 | .25 | TT | CT |
| Same | 43/50 | .10 | CC | CC |
| Same | 43/50 | .15 | TT | CC |
| Same | 43/50 | .25 | TT | TT |
| Different | 35/43 | .10 | TT | CC |
| Different | 35/43 | .15 | TT | CC |
| Different | 35/43 | .25 | TT | CC |
| Different | 43/50 | .10 | CC | CC |
| Different | 43/50 | .15 | TT | CC |
| Different | 43/50 | .25 | TT | TT |

First letter is A, second B; C means compete and T means tank. A is weaker in
both pairs. The weaker team does not always tank first under the new mechanism.
In the same-conference 35/43 experiment at eta=.25, A competes and B tanks.
We should explain this through the computed payoff comparisons, rather than
assigning strategies solely from strength labels.

## A worked Nash check: stronger team tanks

For same-conference 35/43 under modeled 2027 at eta=.25, cells are (U_A,U_B):

| A / B | B competes | B tanks |
|---|---|---|
| A competes | (2.972592, 2.796063) | **(2.929682, 2.851204), Nash** |
| A tanks | (2.851171, 2.768384) | (2.851475, 2.851475) |

At CT, A would reduce its payoff from 2.929682 to 2.851475 by switching alone
to T. B would reduce its payoff from 2.851204 to 2.796063 by switching alone
to C. Neither unilateral deviation helps, so CT is a pure Nash equilibrium.

In fact A strictly prefers C against either B action, and B strictly prefers T
against either A action here. Thus C is strictly dominant for A and T is strictly
dominant for B in this particular example. Utilities can exceed one because the
weighted draft reward is added to playoff probability; they are not probabilities.
Both teams have the same eta: the asymmetric choices arise from their different
playoff and draft tradeoffs, not from assigning different preferences.

## Reading the figure

[Unequal-strength equilibria](../figures/season/mechanism_unequal_equilibria.pdf)
uses rows for strength pairs, columns for conference settings and top/bottom
panels for lottery mechanisms. Choose a row and move right as draft production
receives more weight. Blue CC means both compete, orange TT both tank, purple TC
means the weaker A tanks, and yellow CT means the stronger B tanks. The larger
blue regions under modeled 2027 show a wider preference range with CC. Yellow
regions show why 'the weaker team tanks' is not a general decision rule.

Each colored cell reports pure Nash equilibria calculated from the utilities;
colors do not encode expected draft rank or imply the socially best outcome.
Lines between colors are grid transitions rather than estimates of actual team
preferences. Detailed conditional thresholds are in the output CSV.

## Outputs, checks and limits

```bash
python3 -m src.season.mechanism_unequal
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison
python3 -m src.season.plot_mechanism_unequal
```

`results/season/mechanism_unequal/` contains 64 team/action outcomes, full pick
distributions, category probabilities, 32 conditional thresholds, 2,408 equilibrium
cases, 4,816 dominance classifications, best responses and all payoff matrices.
Input hashes and assumptions are retained. Runtime checks reproduce the previous
2019 35/43 worked examples, check both deviations at each saved pure equilibrium,
and reuse normalization, shared-record and mixed-indifference checks.

These are two additional pairs, not every possible unequal matchup. Team A remains
in its existing conference slot; in the different-conference case strength and
surrounding conference conditions both contribute to asymmetry. Swapping strengths
between slots would be a separate experiment. Holding p_T fixed also changes the
relative tanking reduction across strengths. The assumed preferences, fixed
backgrounds, nonbinding historical restrictions, modeled drawing procedure and
omission of seeding/championship value remain limitations. This supports a
conditional model result, not a recommendation that a real stronger team tank.

For tomorrow's presentation, retain this as a robustness slide or backup. The
main story stays simple: reform reduces tanking incentives in the tested cases,
but does not remove them for all strengths and preferences.
