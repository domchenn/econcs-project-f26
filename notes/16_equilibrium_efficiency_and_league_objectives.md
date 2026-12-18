# Equilibrium efficiency and league objectives

## Question and scope

Do privately stable outcomes benefit the two strategic teams, and do they align with a stated league preference for competition and draft assistance? This extension evaluates saved physical outcomes; it does not introduce 30 strategic teams, estimate NBA welfare, or change the season model. No LaTeX files are changed.

Run from the repository root:

```
python3 -m src.season.equilibrium_efficiency
python3 -m src.season.plot_equilibrium_efficiency
python3 -m unittest src.season.test_equilibrium_efficiency
```

## Design

Deduplicate the equal-strength, unequal-strength, and tanking-sensitivity action outcomes. This gives 40 mechanism-specific physical games. Evaluate common eta from 0 to .30 in .001 steps, plus separate-weight pairs (.05,.15), (.15,.05), (.10,.25), (.25,.10): 12,200 game/preference cases. These are overlapping, deliberately selected scenarios, not independent trials or a distribution of NBA teams.

For each profile CC, CT, TC, TT, retain both utilities, their sum, pure Nash status, pure-profile Pareto dominators, number of competing strategic teams, and draft assistance to the lower-strength strategic team. With equal strengths, assistance is mean draft WS across A and B. This is based on ex ante strength, not which team deliberately finishes lower.

For each pure and strict interior mixed Nash outcome, retain expected utilities, the absolute gap from the largest combined team utility, and the maximum total utility improvement achievable by a lottery over the four profiles subject to neither team losing utility. Positive improvement identifies Pareto domination over feasible randomized profiles. This planner lottery need not be a Nash or correlated equilibrium. Boundary mixed continua are not enumerated.

The combined-team optimum is over pure profiles, also sufficient for maximizing this linear sum over arbitrary lotteries. The two utility scales are treated as comparable because each normalizes playoff qualification to one; this is an assumption, particularly with heterogeneous preferences. Pareto comparisons do not require interpersonal utility addition. Use absolute gaps rather than a price-of-anarchy ratio sensitive to utility offsets. No mechanism is ranked by raw aggregate counts of inefficient grid cells.

## League objectives, kept separate

- Competition: C-count in {0,1,2}, or its expectation for mixed outcomes. CC maximizes this by construction; this alone is not evidence that CC maximizes comprehensive welfare. Actions are effort proxies, not measured effort.
- Assistance: expected draft WS to the lower-strength strategic target (or equal-pair mean). Report the pure-profile frontier under both criteria, without imposing a weight. This frontier is restricted to pure action profiles; a designer allowing randomization can interpolate outcomes.
- Conditional bottom-three allocation: separately compare mean draft WS and first-pick probabilities for rows 1–3 of each lottery. These are respective eligibility positions under each rule, not identical full season states. Do not combine this static comparison with equilibrium competition into one observed welfare point.

No fan utility, revenue, seeding value, future standings, or full-league effort is estimated. We therefore call these league objectives or policy proxies, not actual NBA welfare. Summing league and team scores would require explicit scaling and avoiding double counting.

## Findings

Same-conference 43/43, p_T=.20:

- eta=.115, 2019: CT and TC are pure Nash and maximize combined team utility. The interior mixed Nash has a combined-utility gap about .059083, and a feasible lottery can improve both teams relative to that mixed outcome. Pure and mixed outcomes must not be conflated.
- eta=.15: 2019 TT maximizes combined team utility; modeled 2027 CC maximizes combined team utility. Both equilibria are Pareto efficient within their respective feasible payoff sets. The reform's competition gain here is NOT a correction of an inefficient team equilibrium. Payoff sets change with allocation rules.
- eta=.25, modeled 2027: CC and TT coexist as pure Nash. CC Pareto dominates TT; TT's team-sum gap is .007893. The strict interior mixed Nash has a gap .008472. Reform can leave a coordination problem, so do not silently select CC.

Across the common and selected heterogeneous grid, 203 of 6,169 pure Nash records in 2019 and 202 of 6,201 in modeled 2027 have a positive team-sum gap. Of these records, 105 and 109 respectively permit a Pareto improvement through a feasible lottery. These record counts describe this grid only; games with multiple equilibria contribute multiple records. They do not establish that either rule is generally more efficient.

Conditional bottom-three allocation under the saved raw valuation baseline:

| Quantity | 2019 | Modeled 2027 |
|---|---:|---:|
| Mean expected draft player WS | 14.7129 | 11.4043 |
| Mean first-pick probability | 14.00% | 5.4054% |

The draft-assistance reduction is approximately 22.49%. These positions need not be the weakest underlying teams, and player WS is not causal future team improvement. The modeled 2027 protection algorithm and nonbinding history assumptions remain unchanged and qualified.

## Why not total NBA utilitarian welfare?

With all 30 teams counted, exactly 16 playoff qualifiers, one allocation of every first-round pick, identical eta, and pick-only production values, summed qualification probability is 16 and summed expected draft WS is sum_p d_p. Total utility is therefore constant. Redistribution and incentive alignment matter, but this utility does not model changes in league-wide production. Fixed-background season assumptions also limit full-league counterfactual accounting.

## Artifacts and checks

Results: `results/season/equilibrium_efficiency/` contains profile metrics, all returned equilibrium outcomes, selected equilibria, conditional allocations, provenance hashes, validation and a computed summary. The Pareto-lottery routine is checked against 100 independent SciPy linear programs and known coordination/randomization examples. Duplicate physical outcomes must agree. Saved source outcomes are not independently re-estimated in this extension.

Figures (PDF only): `figures/season/equilibrium_efficiency.pdf` shows team-sum loss and competition for every returned pure/interior mixed Nash in the same43/43 fixture; `figures/season/league_draft_assistance.pdf` shows the separate conditional bottom-three comparison.

## Interpretation

Nash stability, combined team welfare, and league competition are different criteria. Some tanking equilibria are efficient for the modeled teams; others are coordination failures. Reform may encourage competing while reducing draft assistance to bottom record positions. This is a transparent policy trade-off, not a complete welfare ranking or proof of optimal lottery design.

Baseline rationale and the distinction between assumed team preferences, assumed league priorities and computed crossings are recorded in note17. Eta=.15 preserves a hypothetical future-oriented franchise across rules; .115 connects the worked example and .25 tests higher-value coordination outcomes. These choices are illustrative, not estimated or universally balanced preferences.

The reference plots use p_T=.20, the middle illustrative tanking scenario among .10/.20/.30. It represents substantially reduced competitiveness with some wins still possible, not an estimated tanking effect. The one-team interpretation is 16.4 expected wins over 82 games; in the two-team game shared matchups alter total expected wins. Keeping p_T fixed across mechanisms isolates allocation changes; across strengths it does not hold the proportional tanking effect fixed. Note17 records the full rationale.
