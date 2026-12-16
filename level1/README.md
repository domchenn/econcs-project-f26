# Level 1 — one strategic team

**Earlier specification:** this workflow retains its wins/revenue utility.
The completed revised Warriors and team-strength one-team studies use the
playoff/draft utility in `src/season/`; see
[the current note index](../notes/README.md). This folder is preserved as
foundation work and does not implement the revised two-team season model.

Run the complete analysis from the repository root:

```bash
python3 level1/src/run_level1.py
```

The runner prepares data from local raw snapshots, evaluates competing and
tanking for the saved baseline and each parameter group, and saves results
in a new folder inside `level1/results/`. It needs Python's standard library.
If raw data are absent, first run `python3 level1/src/fetch_data.py`.

## Model and notation

The notation for current-season outcomes follows `FinalProjectWriteup.tex`.
The action indicator a_t equals 0 for competing and 1 for tanking. Strength
s_t is the per-game win probability when competing. The proportional tanking
reduction is tau. Thus p_t(s_t,a_t) = s_t(1 - tau*a_t).

W_t is total season wins, the sum of the independent game indicators
Y_{t,g}. The code sums its Binomial(82,p_t) distribution. Fixed other-team
records determine standings and eligibility for the 2019 lottery. The target
is averaged uniformly over tied positions. Other tied teams keep a fixed
label order. Teams outside the lottery receive a record-ordered pick.

P_t is the random pick received. d_p is estimated mean player Win Shares
at pick p over the selected career horizon. `draft_value_seasons` chooses
1 or 4 seasons after the draft, with 4 as the default. Missing NBA seasons
count as zero. Traded-player aggregate rows avoid double counting. The sample
uses draft classes 2000–2022. Pick values are not normalized.

The expected draft reward for an action is

```text
E[d_{P_t} | s_t,a_t] = sum over picks p of Pr(P_t=p | s_t,a_t) * d_p.
```

The pick probabilities average over season wins, ties and lottery outcomes.
The reward is measured in player Win Shares. eta converts it into team
utility units. A player statistic does not directly estimate additional
wins caused for the drafting team.

Current utility follows the foundation writeup:

```text
R_t = r_0 + gamma_s*s_t + gamma_w*(W_t/82)
u_t = alpha*W_t + beta*R_t
```

R_t is a revenue index. r_0 is its baseline, gamma_s weights roster strength,
and gamma_w weights realized win rate. alpha weights wins and beta weights
revenue. The saved setting beta=0 excludes revenue from current utility.

For Level 1, the conditional action value is

```text
E[u_t | s_t,a_t] + lambda*eta*E[d_{P_t} | s_t,a_t].
```

lambda discounts the aggregate future reward once. This is the simplified
future-reward approximation described in the remaining-analysis plan of the
foundation writeup. It does not solve the complete recursive V_t function
or the next-season strength transition. q(P_t) remains the foundation
writeup's normalized rookie contribution used for a possible strength
transition. d_p names the empirical player-value measure used here.

## Parameter groups

Edit `config/model_parameters.json` to change the baseline or the groups.
The runner preserves all baseline parameters except those listed in a group.
Multiple lists in a group generate every combination of their values.

* `tanking_effect` varies tau across 0, .05, .10, .20, .30, .40, .50, .60.
  This asks how much sacrificing win probability changes incentives.
* `team_strength` pairs s_t values .15, .20, .241, .30 with tau values
  .10, .20, .40, .50. This checks how the result depends on baseline strength.
* `future_reward_weight` pairs eta values 0, .25, .50, 1, 2, 4 with those
  four tau values. eta is utility per player Win Share and can exceed 1.
  This checks how strongly a team must value future player production.

The baseline plus these groups produce 49 parameter cases. Some cases
repeat across groups to support comparisons within each group. lambda
stays at the saved baseline because lambda and eta enter only as their
product in this approximation. Varying eta covers changes to that combined
future-reward weight. These grid values are illustrative sensitivity choices.

## Reading results

Open the newest dated folder in `level1/results/`.

* `parameters.json` records the baseline and group definitions for the run.
* `action_comparison.csv` has one row per case. `current_utility_lost` is
  competing's current utility minus tanking's. `draft_reward_gain` is
  tanking's expected draft reward minus competing's, in player Win Shares.
  `difference_tank_minus_compete` combines the two after conversion and
  discounting. Positive favors tanking, negative favors competing.
* `action_values.csv` gives expected wins, revenue index, current utility,
  expected draft reward and total value for each action.
* `win_distribution.csv` and `pick_distribution.csv` contain the underlying
  probabilities. `case_id` links these rows to the parameter tables.
* `draft_pick_values.csv` records d_p for every first-round pick.
* `lottery_probabilities_2019.csv` records the lottery input used in that run.

Historical benchmarks are prepared separately in `data/processed/`. The
observed bottom-three mean win rate motivates s_t=.241. It does not identify
strength absent tanking. The game-log reconstruction and source manifest
are documented in `src/aggregate_data.py` and `data/raw/manifest.json`.

The model finds a preferred action in a fixed environment. A dominant
strategy or a Nash equilibrium requires opponents with strategic choices.
