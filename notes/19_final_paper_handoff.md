# Final paper handoff: use this before editing LaTeX

This consolidates the final research scope. Earlier working-paper PDFs/ZIPs and LaTeX are historical snapshots and have NOT been updated. No new model or analysis is required to finish the submission.

## Proposed central question and contribution

When does sacrificing current playoff opportunity for future draft production become individually worthwhile, and how does lottery design change the resulting strategic behavior? Combine saved allocation matrices, historical player valuations, simplified season outcomes and explicit preferences. Evaluate private stability, two-team efficiency and stated league objectives separately. Contribution is a reproducible conditional computational comparison, not proof of a universally optimal lottery or empirical identification of tanking.

## Replacement abstract (prose draft)

A better draft outlook does not by itself establish that tanking is worthwhile. We combine historical first-four-season player Win Shares with lottery allocations and preseason models of playoff qualification, first for one strategic team and then for two teams whose shared games link final records. Matched comparisons apply the 2019 and modeled 2027 rules to identical physical outcomes. Under the full-sample baseline, selected strength and tanking-probability experiments show reduced draft gains and, at a common preference weight of .15, a shift from both teams tanking to both competing. Efficiency analysis shows that tanking can maximize the two teams' combined utility, while other equilibria leave coordination losses. A league-objective comparison exposes a trade-off between competition and targeted draft assistance; its numerical preference crossings depend on normalization. Valuation robustness materially limits the reform conclusion: full-sample smoothing and early-era values retain the baseline contrast, whereas modern-era values largely remove it and reverse it for the weakest pair. Matching mean draft values does not resolve that sensitivity. Results demonstrate how allocation rules, preferences and relative pick valuations jointly shape incentives, conditional on simplified season dynamics and modeled lottery procedures.

## Results to integrate, in order

| Question | Finding to report | Evidence / source of truth |
|---|---|---|
| One-team decision | Tank when weighted draft gain exceeds lost qualification opportunity; threshold depends on fixture | notes06/07; results/season/preseason_comparison.csv and strength outputs |
| Strategic dependence | Same43/43 eta=.115 under2019 has CT/TC pure Nash; each deviation check matters; mixed also exists | notes08/10; results/season/two_team/ |
| Matched mechanism baseline | eta=.15/pT=.20:12/12 pair/conference cases TT to CC under raw values | notes11–13; mechanism_robustness/ and mechanism_unequal/ |
| pT check |48/48 paired conditional gains smaller and positive-gain thresholds higher under baseline values | note14; mechanism_tank_sensitivity/ |
| Separate priorities | Equal strength need not imply equal action; separate eta extension reproduces common-weight diagonal | note15; heterogeneous_preferences/ |
| Team efficiency | Same43/43 eta=.15:2019 TT is team-sum efficient; 2027 eta=.25 TT is Pareto dominated by CC | note16; equilibrium_efficiency/ |
| League objectives | Competition and fixed-target assistance can conflict; keep all returned equilibria | note17; league_objectives/ |
| Normalization | Baseline analytic crossing .299936 versus .226020 under fixed max-pick scale | baseline_exact_crossings.csv; league_normalization_sensitivity.pdf |
| Valuation robustness | Raw/monotone/early:12/12 baseline contrasts; modern:1/12 and weakest-pair reversal | note18; valuation_robustness/summary.md |
| Level versus shape | Modern mean-matched:2/12; baseline at modern mean:12/12 | level_shape_selected_equilibria.csv; valuation_level_shape.pdf |

Figure selection: keep one payoff matrix, one main mechanism comparison, one league normalization figure and the level/shape robustness figure. Historical heatmaps, all-grid maps and extra curves can move to appendices if necessary. Do not let the baseline story displace the valuation exceptions.

## Modeling choices: rationale and limits

| Choice | Application-based rationale | What it cannot establish |
|---|---|---|
| Qualification reward normalized to1 | A tractable current-season opportunity for the draft trade-off | Seeding, titles, fan/revenue effects; strong-team incentives may be understated |
| First-four-season player WS | Observable historical production proxy on a stated horizon | Causal additional team wins, salary surplus, next-class quality |
|43/43 reference | Extends initial43-win Warriors forecast to equal hypothetical abilities; isolates priorities/interaction | Representative NBA mean or exact two-team expected final wins |
|eta=.15 | Future-oriented hypothetical franchises held fixed across rules; continuity with baseline illustration | Estimated franchise preference or universal balanced decision |
|eta=.115/.25 | Worked asymmetric example / higher-value multiplicity example | Representative preference frequencies; selected examples are explanatory |
|pT=.20 | Substantially lower competitiveness, midpoint of .10/.20/.30 | Estimated treatment effect; identical proportional reduction across strengths |
|Binary preseason commitment | Transparent four-profile game with interpretable deviations | Midseason adaptation or continuous effort |
|Two strategic teams | Captures strategic dependence with inspectable equilibria | Full30-team strategic equilibrium |
|Fixed background standings | Controlled thresholds and tractable enumeration | Complete schedule consistency |
|Shared games4/2 and odds matchup rule | One win is another loss; avoid independent final records | Isolated causal conference effect; changed conference also changes backgrounds |
|Fair independent Play-In games | Simple explicit qualification benchmark | Strength/home advantage prediction |
|Target tie permutations / slot averaging | Feasible treatment of target-containing ties | Exact official pooled-chance tie rules |
|Modeled2027 protection procedure | Makes saved category allocation computable | Independent verification of the official drawing algorithm; history restrictions assumed nonbinding |
|Complete-information eta | Best responses to known payoffs at each parameter point | Private-information Bayesian inference |
|Team utility sum | Simple planner benchmark with common playoff normalization | Interpersonal comparability without assumptions; NBA-wide welfare |
|Pareto lottery benchmark | Tests feasible mutually beneficial coordination | Self-enforcing Nash/correlated outcome unless checked separately |
|League competition C/2 | Counts modeled strategic participation | Actual measured effort or full league competition |
|Assistance to lower ex ante strength | Fixed target avoids defining needy teams by deliberate losses | Future competitive balance; equal-strength case uses A/B mean |
|League lambda variable | Unknown designer priorities; show conditional rankings | Revenue-calibrated preference; raw revenue shares do not identify marginal value |
|Two assistance normalizations | Test sensitivity to scale choice | Universal policy cutoff; holding lambda fixed across scales changes preferences |
|All returned Nash score bounds | Avoid hidden equilibrium selection | Boundary mixed continua, which solver omits |
|Era means and weighted monotone curve | Probe sample choice and noisy/nonmonotone valuation | Causal era effects or confidence intervals for equilibria |
|Multiplicative30-pick mean matching | Separate one defined overall scale from relative values | Unique causal decomposition; sampling noise remains |

## Claims audit: use these corrections throughout

- Abstract/intro/conclusion: do NOT say reform robustly reduces tanking without specifying baseline valuation and tested scenarios.
-12/12 and48/48 remain valid baseline facts. They are NOT the results across all valuation curves.
- Modern exceptions belong in main results, not only limitations. Modern does not mean more correct; no structural era change is established.
- Same43/43 modern CC under both rules means no competition improvement at that eta, not identical incentives for all eta.
- Modern25/25 CC to TT in both settings is a genuine model exception; do not suppress it.
- Shape matters under this diagnostic; do NOT claim it causally explains a percentage of historical change.
- No unique robust league ranking in multiplicity cases. Pairwise roots are not necessarily envelope switches.
- Bottom-three conditional allocations are separate from matched fixed-target assistance. Do not mix their denominators/scenarios.
- Statistical bootstrap intervals on historical valuations are not confidence intervals on season equilibria.
- Enumerating outcomes avoids simulation sampling error, not model uncertainty.
- Use 'modeled2027' consistently; no new verification of binding history rules or top12 enforcement was performed here.
- Full-league common-eta utility sum is constant if every pick and16 qualifications counted; our league score adds normative objectives.
- Pareto statements must specify pure versus randomized feasible alternatives; pure NE and mixed NE are distinct.

## Replacement conclusion (prose draft)

Lottery probabilities are inputs to a strategic decision, rather than evidence that losing is optimal. Incorporating current playoff opportunity, future draft production and explicit preferences makes that trade-off measurable. Under the baseline valuation, modeled reform often shifts selected equilibria toward competing, but the comparison is sensitive to historical pick valuations and can reverse in weak-team scenarios. Mean matching shows that lower average modern draft production alone does not explain the sensitivity. Private team efficiency and a league preference for competition also differ, and policy rankings depend on the assistance objective, normalization and equilibrium selection. The contribution is a transparent framework for identifying when rules change incentives, with explicit boundaries; it is not a universal welfare ranking or a recommendation that an actual franchise tank.

## Final submission work remaining for the authors

Apply this material to the final LaTeX, verify actual page/reference/appendix rules from the course, confirm the three authors' contributions and disclosure language, compile the final chosen source and inspect every page. Expanded working ZIPs are not the submission. No final-paper compilation or page-limit compliance can be certified before the authors select/update that source. Literature and reproducibility records are in notes20/21.

## Final input audit supplement

See note22:688 historical observations independently reconstructed; horizon means four calendar seasons after draft (not four played seasons). Modern exceptions are explained by pick-band contribution changes; no raw-reconstruction error found. Official public descriptions do not fully validate the detailed protection algorithm, and missing appearances are zero by modeling assumption. Preserve those limitations in the submission.
