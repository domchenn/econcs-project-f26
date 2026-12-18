> Final-paper qualification (December18): numerical claims below use the full-sample baseline valuation unless explicitly stated otherwise. Modern-era values materially change and can reverse equilibrium contrasts; see [note18](18_draft_valuation_robustness.md) and [final handoff](19_final_paper_handoff.md). Earlier presentation wording is historical.

# Matched 2019 versus Modeled 2027 Lottery Comparison

## Objective

Ask whether replacing the lottery changes draft rewards, best responses,
dominance and Nash equilibria when the season and playoff model is held fixed.
This is a selected mechanism comparison, not a full league policy evaluation.

## Experimental Design

- Hypothetical A and B both have background competing probability 43/82.
- Both have assumed tanking probability .20.
- Same-conference environment: both West, four shared games each.
- Different-conference environment: A West/B East, two shared games; fixed PHI
  moves West exactly as in note 08. All 28 background forecasts are unchanged.
- Evaluate CC, CT, TC and TT under each mechanism.
- Equal preference grid eta_A=eta_B=0 to .20 in increments .001.
- All game probabilities, joint records, Play-In paths and historical 30-pick
  valuations are IDENTICAL across mechanisms within a conference setting.
- Use the existing 2019 and modeled 2027 exact baseline matrices. Historical
  restrictions are assumed nonbinding; picks are retained by the teams.

Only draft allocation changes within each matched comparison. The existing
same-versus-different comparison still also changes backgrounds and game counts.
The 43 labels calibrate background probabilities, not exactly 43 expected wins.

## Why the 2027 Mapping Needs Full Play-In Paths

The final set of playoff qualifiers is insufficient. The loser of the opening
7/8 game remains lottery-eligible even after winning the final Play-In game.
The original compressed qualifier sets cannot identify which 7/8 team lost first.
The new calculation preserves both the qualifier set and the opening-game loser,
and explicitly integrates all eight paths in each conference (64 joint paths).

Each path is assigned categories as follows:

| Matrix rows | Category | Teams | Balls per team |
|---|---|---:|---:|
| 1-3 | Worst three regular-season records among the ten missing the Play-In | 3 | 2 |
| 4-10 | Remaining teams missing the Play-In | 7 | 3 |
| 11-14 | Regular-season seeds 9 and 10 in each conference | 4 | 2 |
| 15-16 | Loser of opening 7/8 game in each conference | 2 | 1 |

The three worst league records necessarily belong to the ten outside the Play-In
in this 15-team-per-conference setting. Ties at the category boundary use the
same averaged ordering as the season model. Within-category row symmetry is
verified before representative rows are used; these indices are NOT literal
league standings ranks.

For a team starting seventh/eighth: winning the opening game gives no lottery
entry; losing it gives one ball whether the team later qualifies or is eliminated.
Seeds 9/10 remain in the two-ball category irrespective of later qualification.
Thus every path contains 16 lottery participants, 14 outside the lottery,
16 playoff qualifiers and exactly two teams in both playoffs and lottery.
All 14 teams outside the lottery qualify for the playoffs. Under 2019, the
lottery instead contains the 14 non-qualifiers with no playoff/lottery overlap.

The modeled 2027 nonlottery teams receive record-ordered picks 17-30; this is
an explicit allocation approximation. The playoff term Q does not change;
we must NOT infer Q from lottery membership under 2027.

## Model Scope and Source

[The NBA reform announcement](https://www.nba.com/news/nba-board-governors-approve-new-draft-lottery-system)
provides the eligibility groups and restrictions. The repository's exact 2027
matrix uses the particular forced-draw top-12 procedure documented in note 02.
Exact enumeration is exact under that modeled procedure, not independent
confirmation of the official drawing algorithm. Restrictions on consecutive
first/top-five own picks are nonbinding in this baseline. No sanctions,
trades, pick protections or second-round reward changes are valued here.

## Computation and Interpretation

For each conference setting, build joint record distributions once per action
profile. At each record/tie/Play-In path, apply both allocation mechanisms to
the SAME physical outcome. The expected draft reward is the sum of each pick's
probability times its historical four-year WS value. Retain normal fair Play-In
competition and the existing regular-season odds-based matchup rule.

Use U_i=Pr(current playoffs)+eta_i*expected draft WS and the existing solver.
Dominance is classified using both conditional payoff gaps. Strict interior
mixed equilibria are exported separately; boundary mixed continua are not
fully enumerated. Full pick marginals, eligibility probabilities and the
playoff/lottery overlap are exported for inspection.

# Matched 43/43 mechanism comparison

Same physical records, Play-In paths, utility and valuations; only draft allocation changes. 2027 is the repository's modeled baseline, not a complete official-rule implementation.

| Conference | Team | Opponent | 2019 threshold | 2027 threshold |
|---|---|---|---:|---:|
| same | A | C | 0.107884 | 0.251434 |
| same | A | T | 0.123101 | 0.229123 |
| same | B | C | 0.107884 | 0.251434 |
| same | B | T | 0.123101 | 0.229123 |
| different | A | C | 0.106279 | 0.248713 |
| different | A | T | 0.108951 | 0.241522 |
| different | B | C | 0.090060 | 0.269087 |
| different | B | T | 0.093803 | 0.257252 |

Threshold direction and draft gain sign are in conditional_thresholds.csv; do not infer tank-above for a negative gain.

| Conference | eta | 2019 pure NE | Modeled 2027 pure NE |
|---|---:|---|---|
| same | 0.050 | CC | CC |
| same | 0.100 | CC | CC |
| same | 0.115 | CT;TC | CC |
| same | 0.150 | TT | CC |
| same | 0.200 | TT | CC |
| different | 0.050 | CC | CC |
| different | 0.100 | CT | CC |
| different | 0.115 | TT | CC |
| different | 0.150 | TT | CC |
| different | 0.200 | TT | CC |

## Findings

For these matched 43/43 cases, modeled 2027 raises all conditional thresholds:
approximately .229-.269 versus .090-.123 under 2019. Both teams have strictly
dominant C across the tested eta range 0-.20 under modeled 2027, so CC is the
unique pure equilibrium throughout that grid. At eta=.15, 2019 has TT in both
conference settings, whereas modeled 2027 has CC.

The reason is not a change in playoff probability: it is unchanged by construction.
For example, same-conference A against a competing B sacrifices .745386 in
playoff probability when tanking under EITHER mechanism. Its draft gain falls
from 6.909133 player WS under 2019 to 2.964541 under modeled 2027, raising
eta* from .107884 to .251434. The draft gain becomes smaller because the
allocation changes the competing and tanking rewards; do not interpret reduced
first-pick odds alone as the finding.

This does NOT establish that 2027 eliminates tanking. All displayed draft gains
remain positive, and the analytic thresholds exceed, rather than disappear beyond,
our original eta grid. The threshold chart displays these computed values but
does not add equilibrium-grid experiments above .20. Other strengths, category
boundaries, historical restrictions or drawing procedures could behave differently.
No claim about a measured franchise preference follows from this comparison.

## Plots

- `figures/season/mechanism_comparison_equilibria.pdf`: matched 2019/2027 pure
  equilibrium strips in both conference settings. First action is A's. Braces
  list coexisting pure profiles. The 2027 CC region covers only the tested range.
- `figures/season/mechanism_comparison_thresholds.pdf`: grouped thresholds by
  team and opponent action. Tanking is optimal above these positive-gain thresholds;
  dashed .20 line marks the original equilibrium-grid endpoint.
- `figures/season/mechanism_comparison_draft_rewards.pdf`: both mechanisms' draft
  rewards for all four action profiles. Physical playoff opportunities stay fixed.

## Validation

- Matrix dimensions, row/column normalization, within-category symmetry and top-12 floor.
- Every path has category counts 3/7/4/2, plus 14 nonlottery teams.
- Every path has 16 playoff teams, exactly two playoff/lottery overlaps, and all
  nonlottery teams qualify for the playoffs.
- Joint win and pick probabilities normalize; category probabilities sum to one.
- 2027 lottery pick mass matches category probabilities and the overlap identity.
- Reproduce the original 2019 playoff probabilities, draft rewards, EVERY pick
  marginal and pure equilibria for both matched environments.
- Independent tests for opening-game wins, opening losses followed by wins/losses,
  9/10 qualification-independent category membership, identical final qualifier
  sets with distinct lottery assignments, and all 64 path counts.
- Existing joint-record, best-response, equilibrium and dominance tests still pass.

All runtime checks and ten unit tests passed. Lottery CSVs retain eight-decimal
precision. Validation establishes computational consistency, not causal calibration.

## Reproduction and Results

```bash
python3 -m src.season.mechanism_comparison
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison
python3 -m src.season.plot_mechanism_comparison
```

Computation uses the standard library; plotting needs Matplotlib. Parameters and
hashes of all five input files are recorded with the new outputs. Original
one-team and two-team results are not overwritten.

`results/season/mechanism_comparison/` contains:

- `action_outcomes.csv`: 32 team/profile/mechanism outcomes.
- `pick_distributions.csv`: 960 pick probabilities.
- `eligibility_2027.csv`: 16 team/profile category and overlap records.
- `draft_reward_comparison.csv`: 16 matched reward changes.
- `conditional_thresholds.csv`: 16 conditional preference thresholds.
- `payoff_matrices.csv`, `best_responses.csv`, `dominant_strategies.csv` and
  `equilibria.csv`: strategic outcomes across 804 mechanism/environment/grid cases.
- `parameters.json`, `provenance.json`, `validation.json` and `summary.md`.

## Remaining Work

Integrate this selected comparison into LaTeX after reviewing the results.
The analysis does not yet test other team strengths, resolve official pick-floor
implementation, impose actual historical restrictions, or estimate team preferences.
The league-level question of preserving rebuilding support would require an
explicit measure and broader scenarios; it is not settled by CC in this grid.
Implementation and documentation developed with Codex assistance.

## Subsequent extension

[Note 12](12_mechanism_strength_robustness.md) preserves this 43/43 experiment and
extends the comparison to all four strengths and eta through .30. The wider grid
shows that tanking can return under modeled 2027 at sufficiently high eta.
Read the original CC result as specific to the original 43/43 grid through .20.
