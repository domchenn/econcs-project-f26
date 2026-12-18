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

## Why the reference tanking probability is .20

The displayed matched comparisons use p_T=.20 as an illustrative substantial reduction in competitiveness that still permits wins. It is the middle of the three tested scenarios (.10, .20, .30), not an empirically estimated effect of a roster or effort decision. In the one-team binomial model it implies 16.4 expected wins over 82 games. In the two-team model it governs background-game competitiveness; shared-game probabilities also depend on the opponent, so it does not imply exactly 16.4 expected total wins.

Keeping p_T fixed across lottery mechanisms holds physical outcomes constant and isolates allocation rules. The wider efficiency analysis also retains saved .10 and .30 sensitivity scenarios where available; the displayed .20 plots do not represent every tested probability. Holding p_T=.20 across strengths implies different reductions from p_C=s/82, rather than a common proportional tanking effect. This is a common low-competitiveness reference scenario, not a claim that every NBA franchise tanks to the same win rate.

## Completed normalization check and analytical crossings

Run `python3 -m src.season.league_normalization`. The original scenario-maximum scale remains the reference; the alternative uses the fixed maximum raw 30-pick value, 21.6652173913 WS, across all scenarios. This is a common outcome-independent upper bound on expected pick value, not a newly estimated welfare coefficient. Both use C/2 and D/S with no minimum subtraction.

For any 2027/2019 equilibrium pair, let dc=(C27-C19)/2 and dd=(D27-D19)/S. The score difference is lambda*dc+(1-lambda)*dd. If dc differs from dd, its analytical root is -dd/(dc-dd), retained only in [0,1]. Identical lines and pairs with no crossing are distinguished. 'Exact' means analytical rather than .01 grid approximation, on floating-point saved inputs; it does not imply statistical certainty.

| Same43/43, pT=.20, team eta=.15 | Assistance scale WS | Crossing lambda |
|---|---:|---:|
| Scenario maximum | 14.7668875885 | .2999362971 |
| Fixed maximum pick value | 21.6652173913 | .2260201009 |

Both compare 2019 TT with 2027 CC. Reform's competition difference is one on the C/2 scale and assistance difference is -6.3267465025 WS. At the crossing the scores tie; below it 2019 scores higher, above it 2027 scores higher. At lambda=.25 the normalizations yield different rankings; at .50 both favor reform in this fixture. This sensitivity rules out treating 30% as a universal NBA policy threshold.

An equivalent raw trade-off is scale independent: the baseline reform increases the number of competing strategic teams by two while reducing mean target draft WS by 6.32675, approximately 3.16337 WS per additional competing strategic team. This is not a dollar cost or a causal future-wins estimate. Holding lambda fixed while changing S changes the substantive trade-off encoded by the objective. A designer with a fixed raw marginal valuation would transform lambda accordingly rather than change preferences just because units changed.

All selected scenarios are processed, not only the baseline. With multiple equilibria, compute all cross-mechanism pairwise roots and partition [0,1] at these roots. On each open interval the robust ranking is constant. Pairwise crossings need not be actual changes in the lower/upper score envelope; retain them as audit data, not a single headline crossing. Endpoints are evaluated separately in normalization_scores.csv. Boundary mixed continua remain unenumerated.

Outputs in results/season/league_objectives/: exact_pairwise_crossings.csv, exact_ranking_intervals.csv, baseline_exact_crossings.csv, normalization_scores.csv, normalization_validation.json (with hashes). The earlier matched_scores.csv remains the original .01 reference grid. New PDF: figures/season/league_normalization_sensitivity.pdf. Twelve tests pass across normalization, efficiency, preferences and mechanism modules; analytical root substitutions are also checked during generation. This completes the alternative-normalization check previously listed as future work; no LaTeX changes have been made.
