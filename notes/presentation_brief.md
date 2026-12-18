> Final-paper qualification (December18): numerical claims below use the full-sample baseline valuation unless explicitly stated otherwise. Modern-era values materially change and can reverse equilibrium contrasts; see [note18](18_draft_valuation_robustness.md) and [final handoff](19_final_paper_handoff.md). Earlier presentation wording is historical.

# Presentation Brief — Tomorrow Morning

The presentation is tomorrow morning; the paper deadline is Friday, per the latest
project plan. This is a speaking outline and figure selection, not a finished deck.

## Suggested story (six slides)

1. **Question.** When is sacrificing this season's playoff opportunity worthwhile
   for a better draft outlook? Does lottery reform change the incentive?
2. **One decision rule.** Utility = current playoff probability + eta × expected
   draft-player WS. Eta expresses a hypothetical preference for future production,
   not a win probability or an estimated team parameter. Pick probabilities become
   a reward only after weighting them by historical pick values.
3. **From one team to a game.** Both teams choose C or T before the season. Show
   one existing [payoff matrix](../figures/season/two_team_payoff_examples.pdf).
   First payoff/action belongs to A. Explain one unilateral comparison, then show
   the cell where neither team benefits by switching alone. That is Nash; it does
   not mean the cell maximizes their combined payoff.
4. **Matched rule comparison.** Reuse identical season and Play-In outcomes under
   2019 and modeled 2027. For same-conference 43/43 against a competing opponent,
   the draft gain falls from 6.91 to 2.96 WS while the playoff sacrifice is unchanged.
   At eta=.15, the pure equilibrium changes from TT to CC in both settings.
5. **Does it generalize?** Show the [expanded equilibrium figure](../figures/season/mechanism_robustness_equilibria.pdf).
   Point to one row first: blue means both compete, orange both tank. First letter
   is A. The 2027 panels have much more blue. Then point to 50 at eta=.25: orange
   remains, so reform does not eliminate tanking. Braces list multiple pure equilibria.
6. **Why and what we can conclude.** Show the [draft-gain bars](../figures/season/mechanism_robustness_draft_gains.pdf)
   if time permits. At strength25, the 2027 draft gain is negative; at50 it remains
   positive. Conclude: reform changes the payoff tradeoff, and its effect depends
   on strength and preferences. Mention assumed tanking effects, fixed opponents,
   omitted seeding/championship rewards and modeled rule restrictions.

If the time limit is short, combine slides 4 and 5 and retain only the equilibrium
figure. Keep full pick distributions, detailed category mapping, equations and
additional matrices as backup rather than requiring the audience to read them.

## One sentence to say over the main figure

"Holding season outcomes fixed, the modeled reform makes competing an equilibrium
for a wider range of preferences, but teams that value draft production enough can
still both prefer tanking."

## Useful answers to likely questions

- **Are these simulated seasons?** We enumerate possible joint win totals and
  postseason paths and weight them by their modeled probabilities, rather than
  rely on a finite Monte Carlo sample.
- **Did we estimate tanking?** No. We assume p_T=.20 here and previously tested
  .10/.20/.30 in the one-team study. These are scenarios, not causal estimates.
- **Why not say teams really have eta=.15?** We did not estimate preferences.
  Eta sensitivity identifies which preferences produce each outcome.
- **Why do equal-strength teams differ across conferences?** Their surrounding
  conference standings differ. Shared-game counts also change; this experiment
  does not isolate conference membership alone.
- **Does CC mean competing is dominant?** Not necessarily. Nash checks each team's
  response to the action actually chosen; dominance checks both opponent actions.
- **Does {CC,TT} mean a mixed strategy?** No. It lists two separate pure Nash
  equilibria. Mixed-strategy probabilities make the opponent indifferent and are
  a separate calculation.
- **Are strong teams' incentives fully represented?** No. We value qualification,
  not seeding or championships, so the strong-team result is conditional on that
  simplified objective.

## Before presenting

- Confirm the assigned speaking time and divide the six-slide story with the partner.
- Put the two selected PDF figures into the deck at readable size.
- Rehearse one payoff comparison and the difference between preferences and strength.
- State "modeled 2027" and avoid the claim that reform universally eliminates tanking.
- Keep the numerical results consistent with note 12; preserve the original 43/43
  results as a narrower experiment rather than treating them as contradicted.

## Paper work after the presentation

Integrate the strength comparison into the working LaTeX, audit sources and rule
assumptions, trim repeated explanations and select final figures. Treat valuation
uncertainty and history-dependent restrictions as optional, clearly scoped follow-up
checks. Adding playoff-seeding utility would change the model and is deferred.

## Optional unequal-strength robustness slide

[Note 13](13_unequal_strength_mechanisms.md) and the
[unequal-strength figure](../figures/season/mechanism_unequal_equilibria.pdf)
add 35/43 and 43/50 pairs. At eta=.15, all four experiments still change from
2019 TT to modeled 2027 CC. At eta=.25, 43/50 remains TT under both mechanisms.
For same-conference 35/43 at eta=.25, modeled 2027 yields CT: the weaker A competes
and stronger B tanks. Note 13 has the payoff matrix and both deviation checks.
This is a useful backup if asked whether equal strengths drive the findings.
Do not add more experiments before assembling and rehearsing the presentation.

## Tanking-probability robustness check

[Note 14](14_tanking_probability_sensitivity.md) and the
[sensitivity figure](../figures/season/mechanism_tank_sensitivity_equilibria.pdf)
repeat 43/43 and 35/43 at p_T=.10/.20/.30 in both settings. Every one of the
48 fixed team/opponent comparisons has a smaller draft gain and higher positive-gain
break-even eta under modeled 2027. At eta=.15, all twelve scenarios still switch
from 2019 TT to modeled 2027 CC. Exact equilibria at higher eta can change with p_T.

If asked whether .20 was arbitrary, explain: it is an assumption, and these
additional scenarios show the direction of the reform effect survives alternatives.
They do not establish which p_T actual teams would achieve. Keep the figure as
backup if speaking time is limited.

## Simpler sensitivity visuals

If the detailed six-color sensitivity figure is difficult to read, use
`figures/season/mechanism_tank_sensitivity_selected_equilibria.pdf` to show
selected Nash outcomes directly. The alternative dominance-limit dot chart
explains how far both teams strictly prefer competing, but is a different
summary from the full equilibrium graph (see note 14).
