# Draft valuation robustness

## Purpose and reproduction

Hold all saved playoff probabilities and pick distributions fixed; change only the 30-pick value vector. Run `python3 -m src.season.valuation_robustness`, then `python3 -m src.season.plot_valuation_robustness`. Results are in results/season/valuation_robustness/; PDF: figures/season/valuation_robustness.pdf.

## Coverage audit and specifications

The saved historical artifact contains 688 player/pick observations across 2000–2022, picks1–30, each labeled four career seasons. Every pick has at least one observation in both era subsets. Full-sample raw means reconstruct the current season baseline EXACTLY, as do reweighted raw action rewards. Counts by pick and curve are exported: do not assume 23 observations everywhere. Missing player/pick observations are not imputed.

Four curves: full-sample raw mean; observation-count-weighted decreasing isotonic regression of those means; early2000–2010 means; modern2011–2022 means. The monotone fit is rebuilt across all30 picks, not extended by assuming the original 1–16 fit applies unchanged. Its weighted algorithm is checked against SciPy on30 randomized arrays. Era alternatives are descriptive different samples, not identified causal time trends. No bootstrap uncertainty is propagated here.

40 mechanism-specific physical games are revalued under each curve. Common eta0–.30 in .001 steps gives48,160 valuation/game/preference cases. Export every action reward, all conditional thresholds, pure and strict interior mixed equilibria. Also export pairwise league-score crossings at common eta .15/.25 under both scenario-max and each curve's maximum-pick scale. Boundary mixed continua are omitted. Crossings are pairwise equality points, not necessarily robust ranking transitions; a crossing at1 can simply be an endpoint tie with no interior reversal.

## Findings: robustness is partial, not universal

At eta=.15 and pT=.20, 12 baseline pair/conference comparisons:

| Valuation | 2019 TT to 2027 CC | Smaller 2027 draft gain across all80 paired conditional checks |
|---|---:|---:|
| Full sample raw |12/12|80/80|
| Full sample monotone |12/12|80/80|
| Early2000–2010 |12/12|80/80|
| Modern2011–2022 |1/12|72/80|

The80 conditional checks combine20 matched physical settings with two teams and two opponent actions. They are not the earlier48 checks restricted to two strength pairs at three tanking probabilities. Counts describe selected scenarios, not probabilities or independent trials.

In modern valuations at eta=.15/pT=.20, 25/25 changes CC to TT in BOTH conference settings: the weakest pair's reform contrast reverses. Different-conference35/35 retains TT to CC; the other9 cases have CC under both mechanisms. Thus no blanket claim that reform always reduces tanking survives the era specification.

For same43/43 at eta=.15/pT=.20, raw, monotone and early curves show TT to CC. Their scenario-max league crossings are .299936, .297458 and .326905 respectively; fixed-maximum-pick crossings are .226020, .224304 and .257363. Modern valuations yield CC under both rules: there is no competition difference to offset assistance differences, and the exported lambda=1 equality is an endpoint tie rather than an interior policy trade-off crossing.

## What this means

The full-sample conclusion survives imposing monotonic pick values, so it is not solely an artifact of local nonmonotonicity in raw means. However historical sample choice materially affects reward differences and equilibrium conclusions. Fixed eta preserves value per WS, but changed overall WS levels also change effective draft-versus-playoff incentives; this check intentionally combines level and shape sensitivity and does not isolate either. Modern values are not presumed more correct, and small samples/noisy pick means can affect signs. A further scale-matched curve comparison or bootstrap analysis could distinguish these mechanisms.

The paper must label original12/12 and48/48 statements as conditional on the baseline valuation, not universal valuation robustness. Existing historical outputs are preserved; this extension does not overwrite them. Earlier league efficiency and normalization conclusions also remain baseline-specific unless recomputed metrics are explicitly reported here. We revalue league pairwise crossings but do not claim a full efficiency/Pareto rerun for every alternative.

## Validation and scope

All30 pick exposures normalize; overlapping saved pick probabilities agree; full-sample reconstructed values and every raw action reward match saved baselines exactly. The monotone fit passes an independent SciPy comparison. Thirteen tests across related modules pass. Provenance hashes and per-pick counts are saved. No new empirical forecast, historical trend test, stochastic season simulation or official-rule verification is performed.

## Completed level-versus-shape diagnostic

The robustness generator now also exports two multiplicatively rescaled curves, for six curves total (72,240 game/preference cases). Run the same generator, followed by `python3 -m src.season.plot_valuation_level_shape` for the new selected-case CSV and PDF.

Define level as the equal-weight arithmetic mean over all30 pick values, not the player-observation-weighted mean. This corresponds to average value across the complete first-round pick set and avoids choosing a level based on endogenous equilibrium pick probabilities. Baseline mean=9.2799792961 WS; modern mean=8.7683333333 WS. Modern/baseline mean is approximately .94486: modern is about5.51% lower. Raise modern values by1.0583515639 to match the baseline mean; lower baseline values by the reciprocal to match the modern mean. These transformations preserve within-curve pick ratios and ordering; they do not add a constant or alter payoff probabilities.

| Curve | What changes relative to baseline | TT to CC at eta=.15/pT=.20 |
|---|---|---:|
| Baseline raw | Neither |12/12|
| Modern raw | Level and shape |1/12|
| Modern matched to baseline mean | Relative pick-value shape at baseline mean |2/12|
| Baseline matched to modern mean | Level only, baseline shape |12/12|

For mean-matched modern, different-conference35/35 and35/43 show TT to CC. Both25/25 settings retain the CC-to-TT reversal; the remaining8 cases are CC under both rules, including the same43/43 reference. Smaller reform draft gains remain72/80 conditional checks under both modern variants, versus80/80 under either baseline-shape variant.

Interpretation: lowering the baseline's level by the modern sample's mean difference does not remove the baseline contrast. Restoring modern mean value does not substantially restore it. Thus lower average draft production alone is insufficient to explain the modern results; differences in relative pick values matter within this diagnostic. Do not claim shape causally explains a percentage of the difference: equilibria are nonlinear/discrete, the decomposition is multiplicative and mean-defined, and curve shape can reflect sampling noise. No evidence here establishes a structural improvement or deterioration in scouting or player development.

Scaling draft values by k at fixed eta is equivalent to using eta*k on the original curve. This makes the level-only exercise a change in effective valuation of future versus current opportunity. The mean-matched modern curve fixes that particular overall scale but still changes all relative allocation rewards. Remaining conclusions remain conditional on the definition of level; no era uncertainty or bootstrap inference is added.

New artifacts: level_shape_parameters.json records exact means/factors; level_shape_selected_equilibria.csv records all48 selected curve/scenario combinations; figures/season/valuation_level_shape.pdf displays curves and contrasts. Existing curve/outcome/threshold/equilibrium/crossing exports now include both rescaled variants while preserving original values. No LaTeX edits have been made.
