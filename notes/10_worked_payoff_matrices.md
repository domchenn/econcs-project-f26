# Worked Two-Team Payoff Matrices

## Objective and Design

Make unilateral payoff comparisons explicit for four illustrative cases: equal
background strengths A=43/B=43 and unequal strengths A=35/B=43, each in the
same and different conferences. Use eta_A=eta_B=.10 and p_T=.20. These are
computed hypothetical examples, not empirical estimates for two named teams.
The physical assumptions, slot placements and four/two shared games remain
those in note 08. Only the new unequal-strength pair extends the original grid.

## How the Numbers Are Calculated

Each profile's joint season and Play-In outcomes give current playoff probability
and the full 30-pick distribution. Weight pick probabilities by historical WS,
then calculate U_i = playoff probability + .10 * expected draft WS.
For the same-conference equal-strength CC case:

```text
U_A(CC) = .7453866517 + .10 * 7.9392599854 = 1.5393126503
U_B(CC) = 1.5393126503
```

Utility can exceed one because it adds the weighted draft reward to playoff
probability. It is not itself a probability. All physical outcomes are integrated
by exact enumeration, not random Monte Carlo trials. Full payoff components,
expected season wins and shared-game probabilities are saved in the CSV.

## Reading the Figure

Rows are A's choices; columns are B's. The first payoff is A's, the second B's.
Bold means that individual payoff is a best response to the opponent's action.
A green outline with NE means both actions are best responses, so neither team
can increase its payoff by switching alone. Best responses and equilibria are
calculated using unrounded values; the figure displays four decimals.

For the upper-left example, at CC A compares 1.539313 with 1.484840 in TC;
B compares 1.539313 with 1.484840 in CT. Neither gains by switching, so CC
is Nash. Comparing with TT would change both teams' actions and is not the
unilateral-deviation test. The Nash result need not maximize both teams' payoffs
across all possible profiles.

# Worked two-team payoff matrices

Common eta = 0.1; p_T = 0.2. Cells list (U_A, U_B).

Strengths are background probabilities labelled 82*p_C; unequal case A=35, B=43. Both backgrounds and shared-game rules match note 08.

## same_A43_B43

| A / B | B competes | B tanks |
|---|---|---|
| A competes | (1.539313, 1.539313) **Nash** | (1.647830, 1.484840) |
| A tanks | (1.484840, 1.647830) | (1.476696, 1.476696) |

Pure Nash profiles: CC.

## same_A35_B43

| A / B | B competes | B tanks |
|---|---|---|
| A competes | (1.314199, 1.615791) | (1.416247, 1.484814) |
| A tanks | (1.484840, 1.647830) **Nash** | (1.476696, 1.476696) |

Pure Nash profiles: TC.

## different_A43_B43

| A / B | B competes | B tanks |
|---|---|---|
| A competes | (1.528356, 1.418680) | (1.540617, 1.484838) **Nash** |
| A tanks | (1.484838, 1.434254) | (1.476783, 1.476783) |

Pure Nash profiles: CT.

## different_A35_B43

| A / B | B competes | B tanks |
|---|---|---|
| A competes | (1.299394, 1.417279) | (1.272974, 1.484818) |
| A tanks | (1.484838, 1.434254) | (1.476783, 1.476783) **Nash** |

Pure Nash profiles: TT.


## Interpretation and Limits

At this selected preference weight, equal-strength teams compete together in
the same conference, but A competes while B tanks in the different-conference
background. For the unequal-strength example, the weaker A tanks and stronger
B competes in the same conference; both tank in the different-conference case.
These are four conditional results, not a universal ranking of conferences.
Background placement and shared-game frequency differ between environments.
Both-tank outcomes repeat across strength pairs because p_T and the physical
background are unchanged. Original matched-strength grid outputs remain intact.

## Reproduction and Files

```bash
python3 -m src.season.payoff_examples
python3 -m src.season.plot_payoff_examples
```

- `config/season/payoff_examples.json`: pairs and preference weight.
- `results/season/two_team/payoff_examples.csv`: 16 profiles, both utility components and best-response markers.
- `results/season/two_team/payoff_example_picks.csv`: 960 pick probabilities.
- `results/season/two_team/payoff_example_best_responses.csv`: individual unilateral comparisons.
- `results/season/two_team/payoff_example_equilibria.csv`: four equilibrium classifications.
- `results/season/two_team/payoff_examples_summary.md`: readable matrices.
- `results/season/two_team/payoff_example_validation.json`: source hashes and checks.
- `figures/season/two_team_payoff_examples.pdf`: four annotated payoff matrices.

Validation checks physical probability consistency through the existing engine,
utility decomposition, equivalence between Nash and both best-response markers,
and exact reproduction of original equal-strength payoffs. Six engine/dominance
unit tests also pass. Inputs remain assumed scenarios with the limitations in
note 08. Implementation and documentation developed with Codex assistance.
