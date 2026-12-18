> Final-paper qualification (December18): numerical claims below use the full-sample baseline valuation unless explicitly stated otherwise. Modern-era values materially change and can reverse equilibrium contrasts; see [note18](18_draft_valuation_robustness.md) and [final handoff](19_final_paper_handoff.md). Earlier presentation wording is historical.

# 14. Sensitivity to the Assumed Tanking Probability

## Question and setup

Does the reform finding depend on choosing p_T=.20? We repeat the 43/43 and
35/43 comparisons using p_T=.10, .20 and .30 in both conference settings, under
both lottery mechanisms. Both teams share the stated tanking probability in each
experiment. The common eta grid remains 0–.30 in .001 steps. Each scenario remains
a binary C/T game; teams do not choose among these tanking probabilities as actions.

These are hypothetical background-game win probabilities, not estimates from data.
Their background expected wins over 82 games are 8.2, 16.4 and 24.6; actual model
expected season wins also account for shared games. The implied relative reduction
is tau_i=1-p_T/(s_i/82), so the same p_T has a different relative effect by strength.
The .10 scenario is deliberately extreme. All tested p_T values are below each
team's competing background probability.

| Competing strength | p_T=.10: tau | p_T=.20: tau | p_T=.30: tau |
|---|---:|---:|---:|
| 35 | 76.6% | 53.1% | 29.7% |
| 43 | 80.9% | 61.9% | 42.8% |

The existing paired exposure engine and other assumptions are unchanged. Within
each p_T experiment, identical joint records and postseason paths feed both
mechanisms. Changing p_T itself changes season probabilities and playoff losses;
those are held equal across mechanisms, not across p_T scenarios.

## Main finding: the direction survives this sensitivity test

Across all 48 paired conditional team/opponent comparisons, modeled 2027 produces
smaller draft-value gains from tanking than 2019. All draft gains are positive in
this selected study, and all 48 conditional break-even eta thresholds increase.
This stronger payoff comparison covers both teams and both opponent actions,
rather than relying on a single illustrative equilibrium point.

At eta=.15, every one of the twelve pair/conference/p_T cases changes from TT
under 2019 to CC under modeled 2027. Thus the main result is not specific to
p_T=.20 in these experiments. These are scenario robustness results, not statistical
confidence statements or proof for every p_T and team strength.

## Exact equilibria can still depend on p_T

The reform does not eliminate tanking. Selected modeled 2027 pure equilibria are:

| Setting | A/B strength | eta | p_T=.10 | p_T=.20 | p_T=.30 |
|---|---|---:|---|---|---|
| Same | 43/43 | .15 | CC | CC | CC |
| Different | 43/43 | .15 | CC | CC | CC |
| Same | 35/43 | .15 | CC | CC | CC |
| Different | 35/43 | .15 | CC | CC | CC |
| Same | 43/43 | .25 | {CC,TT} | {CC,TT} | TT |
| Different | 43/43 | .25 | TC | TC | TT |
| Same | 35/43 | .30 | TT | CT | TT |
| Different | 35/43 | .30 | CT | CT | CT |

Profiles are ordered A,B. Braces list multiple separate pure Nash equilibria.
The 35/43 same-conference example at eta=.30 demonstrates why we should not
claim that the exact equilibrium is invariant to the assumed tanking effect.
The asymmetric CT finding at eta=.25 in that setting does survive all three p_T
values, but it does not persist at every higher eta.

For A against a competing B in the same-conference 43/43 experiment:

| p_T | Draft gain 2019 | Draft gain 2027 | Break-even eta 2019 | Break-even eta 2027 |
|---|---:|---:|---:|---:|
| .10 | 6.9096 | 2.9642 | .1079 | .2515 |
| .20 | 6.9091 | 2.9645 | .1079 | .2514 |
| .30 | 6.7388 | 3.0523 | .1104 | .2437 |

More aggressive tanking need not yield a proportionally larger draft improvement.
At very low p_T, additional losses can have little effect on lottery position.
The modified category structure also changes how standings translate to draft
rewards. Evaluate the actual payoff differences instead of assuming monotonic
strategic changes as p_T falls.

## Figure and presentation explanation

[Equilibrium sensitivity figure](../figures/season/mechanism_tank_sensitivity_equilibria.pdf)
has two strength pairs (top/bottom) and two conference settings (left/right).
Each pair of adjacent horizontal rows compares 2019 with modeled 2027 at the same
p_T. Move right as the preference for draft production increases. The same legend
applies throughout: CC both compete, TT both tank, CT only B tanks, TC only A tanks.
A color is a pure Nash equilibrium classification based on both teams' unilateral
payoff comparisons, not draft probability or the preferred joint outcome.

The modeled 2027 rows retain CC over a larger eta range for all three assumed
p_T values. Boundaries and asymmetric regions shift, especially at higher eta.
Keep this figure as a robustness/backup slide if the main presentation is short.

Suggested speaking line: "The result is not driven solely by our assumed 20%
tanking win probability. Repeating the analysis at 10% and 30% gives smaller draft
benefits and higher tanking thresholds under modeled 2027 in every conditional
comparison tested, although the exact equilibrium transitions can move."

## Reproduction and validation

```bash
python3 -m src.season.mechanism_tank_sensitivity
python3 -m src.season.plot_mechanism_tank_sensitivity
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison
```

Outputs are separate in `results/season/mechanism_tank_sensitivity/` and preserve
all prior results. They include 192 team/action outcomes, 5,760 pick probabilities,
96 conditional thresholds, 7,224 equilibrium cases and 14,448 dominance cases,
plus full payoff matrices, best responses, eligibility probabilities and the 48
paired threshold comparisons. Inputs have recorded hashes and scenario parameters.

The .20 outcomes and full-grid pure equilibria reproduce the prior equal- and
unequal-strength studies. Runtime checks verify normalization, postseason category
consistency, identical playoff losses across mechanisms, shared-game record
moments, both unilateral inequalities at each saved pure equilibrium, and
indifference for strict interior mixed equilibria. The ten existing unit tests pass.

## What this does and does not establish

This addresses the main untested tanking-probability assumption in the selected
mechanism comparisons. It does not estimate a realistic p_T, cover every strength
pair, let teams have different p_T values, or model p_T as a strategic choice.
The test also leaves valuations, fixed background records, fair Play-In games,
conference placement and the modeled 2027 drawing procedure unchanged. Historical
restrictions remain nonbinding; seeding and championship rewards remain omitted.
The main .15 equilibrium contrast is stable across these scenarios, while detailed
high-eta conclusions should retain their scenario labels.

## Simpler presentation alternatives

Regenerate with `python3 -m src.season.plot_tank_sensitivity_alternatives`.

- `figures/season/mechanism_tank_sensitivity_selected_equilibria.pdf` directly
  lists 2019 → modeled 2027 pure equilibria at eta=.15/.25/.30. This is the
  preferred alternative when explaining Nash outcomes; it deliberately shows
  selected weights rather than every transition.
- `figures/season/mechanism_tank_sensitivity_dominance_limits.pdf` replaces the
  six-color grid with two dots per p_T. Each dot is the minimum of the four
  conditional thresholds, the upper limit below which C is strictly dominant
  for both teams. At the exact limit at least one comparison is indifferent.
  After the limit, CC may still be a Nash equilibrium; the dot does not identify
  the next equilibrium or the first appearance of TT. Values are rounded for display.

Both are derived from the saved results without rerunning or changing the model.
The original detailed equilibrium figure is retained for full-grid reference.
