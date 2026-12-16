# One-team sensitivity to competitive strength

All cases use the same Western Conference slot and other 29 fixed projections.
Only 43 expected competing wins corresponds to the calibrated Warriors example.
Tanking probabilities are assumed; each cell is a separate binary comparison.

| Expected compete wins | Compete playoff chance | Compete draft WS | eta*: p_T=10% | eta*: p_T=20% | eta*: p_T=30% |
|---:|---:|---:|---:|---:|---:|
| 25 | 0.19% | 14.635 | 0.008701 | 0.008720 | 0.012647 |
| 35 | 18.03% | 11.155 | 0.048827 | 0.048833 | 0.050884 |
| 43 | 72.91% | 7.832 | 0.103903 | 0.103910 | 0.106384 |
| 50 | 98.01% | 6.392 | 0.115893 | 0.115899 | 0.118199 |

Tanking is preferred above eta*, competing below it; equality is indifference.
At eta=0.10, the 25-win and 35-win teams tank in every scenario; the 43-win and 50-win teams compete.
These are conditional results for this grid, not a general monotonicity theorem.

Important: holding absolute tanking probability fixed changes tau across competitive strengths.
For the 25-win team, p_T=30% implies 24.6 expected wins, so the action difference is only 0.4 wins.
This is a small performance change, despite the tank label; interpret its threshold accordingly.
This experiment varies both initial strength and implied relative action effects. It does not hold tau fixed.

The binomial season approximation, fixed opponent thresholds, fair Play-In games,
simplified ties, raw WS valuations and counterfactual 2019 lottery are unchanged.
A separate fixed-tau sensitivity would be needed to isolate strength while keeping proportional effects constant.

Reproduce: python3 -m src.season.run_strength_sensitivity. The full 12 comparisons are in strength_sensitivity.csv.
