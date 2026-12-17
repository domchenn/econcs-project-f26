# Dominant strategies in the two-team season model

Strict C: competing pays more against both opponent actions. Strict T: tanking pays more against both.
Between the two conditional thresholds, the best action depends on the opponent.
At a single threshold, an action may be weakly dominant: better against one action and tied against the other.
Both payoff gaps zero means complete indifference; the output distinguishes it from strict dominance.

| Conference | Strength | Team | Strict C below eta | Strict T above eta | Between thresholds |
|---|---:|---|---:|---:|---|
| same | 25 | A | 0.021779 | 0.023839 | T against C; C against T |
| same | 25 | B | 0.021779 | 0.023839 | T against C; C against T |
| same | 35 | A | 0.073903 | 0.087467 | T against C; C against T |
| same | 35 | B | 0.073903 | 0.087467 | T against C; C against T |
| same | 43 | A | 0.107884 | 0.123101 | T against C; C against T |
| same | 43 | B | 0.107884 | 0.123101 | T against C; C against T |
| same | 50 | A | 0.117045 | 0.120117 | C against C; T against T |
| same | 50 | B | 0.117045 | 0.120117 | C against C; T against T |
| different | 25 | A | 0.006034 | 0.006358 | T against C; C against T |
| different | 25 | B | 0.005743 | 0.006037 | T against C; C against T |
| different | 35 | A | 0.049577 | 0.051542 | T against C; C against T |
| different | 35 | B | 0.038922 | 0.040185 | T against C; C against T |
| different | 43 | A | 0.106279 | 0.108951 | T against C; C against T |
| different | 43 | B | 0.090060 | 0.093803 | T against C; C against T |
| different | 50 | A | 0.116791 | 0.120636 | C against C; T against T |
| different | 50 | B | 0.114443 | 0.117402 | C against C; T against T |

The bounds are excluded from strict dominance. Use actual payoff ties at the boundaries; do not round thresholds before classifying.
These are individual-team classifications, not equilibrium labels. A Nash profile need only be a best response to the action actually chosen, not to every action.
The exported grid moves eta_A=eta_B together. Each team's own dominance depends on its own weight, with fixed physical outcomes.
No new seasons are sampled or reestimated; these results are derived from the existing payoff matrices.
