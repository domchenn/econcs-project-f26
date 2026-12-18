# Matched league objective sensitivity

Run `python3 -m src.season.league_objectives`. Results: `results/season/league_objectives/matched_scores.csv`; PDF: `figures/season/league_objective_weights.pdf`.

Evaluate both policy criteria at the SAME Nash outcomes of each matched physical scenario. Competition C is the expected number of the two strategic teams competing. Assistance D is expected draft WS to the lower ex ante strength strategic team; equal strengths use the mean across A/B. This is assistance to a fixed target, not an outcome-selected bottom record position, and not full-league competitive balance.

Define L=lambda*C/2+(1-lambda)*D/S, for lambda=0,.01,...,1. S is maximum D over BOTH mechanisms and all four action profiles in the same physical scenario. This common positive scale is independent of equilibrium selection and team preferences. It preserves assistance levels (no subtracting a minimum). Normalization and lambda are normative assumptions, not measured NBA preferences. Results are within-scenario comparisons, not scores for comparing different scenarios.

Use common team eta .05,.115,.15,.25 and separate pairs (.05,.15),(.15,.05),(.1,.25),(.25,.1); retain all physical settings in note16. Team eta and league lambda are different parameters. Bounds retain every returned pure/interior mixed Nash; no equilibrium probabilities are assigned. 2027 robustly higher means its minimum score exceeds 2019's maximum; the reverse defines 2019 robustly higher. Otherwise report selection dependence or ties. Boundary mixed continua remain outside the solver's scope; robust labels refer only to returned equilibria.

## Findings

Same-conference43/43, pT=.20, team eta=.15: 2019 TT and 2027 CC. On the .01 lambda grid, 2019 ranks higher through .29; 2027 ranks higher from .30. This threshold is conditional on our normalization and assistance target, not an estimate of league willingness to sacrifice talent assistance. It comes from comparing the two linear scores; the exact crossing is between .29 and .30.

At team eta=.25, modeled2027 retains CC, TT and an interior mixed Nash. 2019 ranks robustly higher at low competition weights; from .30 the ranking depends on selection or ties. At lambda=1, 2027 TT ties 2019 TT on competition, while 2027 CC is better. Reform cannot be called strictly superior for every equilibrium.

Revenue concentration does not identify lambda: league revenue is not the same as welfare, market size differs from ability, revenue shares are levels rather than marginal effects, and current revenue does not capture future effects of talent redistribution. A revenue extension would need team/season data and a defensible relationship from competitiveness and allocation to incremental revenue/engagement. No revenue or fan engagement coefficients are estimated here.

## Checks and limits

Matched games must contain both mechanisms. Endpoints of the formula are respectively D/S and C/2. Scores are linear in lambda; extrema retain equilibrium selection ambiguity. Existing note16 tests cover the Nash/planner inputs. The script produces score bounds and explicit rankings for audit. This is an illustrative designer-objective sensitivity analysis, not empirical total NBA welfare or an optimal mechanism search.

## Why these reference cases were chosen

The common eta=.15 reference represents an illustrative franchise assigning substantial value to future draft production while still valuing current playoff qualification. It preserves the same hypothetical organizational preference across mechanisms and maintains continuity with earlier comparisons. It was not independently empirically calibrated: its displayed TT-to-CC contrast is an illustrative result, not evidence that .15 universally represents a balanced or rebuilding team. At different strengths or rules the same preference can strongly favor either action.

Eta=.115 connects to the earlier asymmetric pure-equilibrium worked example; eta=.25 deliberately illustrates a higher-future-value case where reform can leave multiple equilibria. These are explanatory selections from a wider grid, not representative NBA frequencies. Separate-weight pairs illustrate franchises with different priorities.

Lambda is left variable because no league preference has been estimated. Lambda=.5 can be read as a hypothetical designer giving equal coefficients to the two normalized policy measures; it is not a calibrated NBA baseline. Low lambda illustrates prioritizing assistance, high lambda prioritizes competition. The crossing is computed, never selected as a baseline. Its numerical value depends on normalization; alternative normalization robustness has not yet been run. Revenue and fan engagement motivate possible future objectives but do not empirically identify these weights here.
