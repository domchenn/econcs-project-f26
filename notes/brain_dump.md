# Notes

> Current update: the revised two-team preseason model is now implemented, alongside both completed one-team studies. See [note 08](08_two_team_season_model.md). Earlier statements below deferring the two-team model describe its previous status. The selected matched 43/43 modeled-2027 comparison is now completed in note 11.

Historical brainstorming and proposed extensions, not the current model
specification or completion record. The completed work is the Warriors
one-team base model and hypothetical team-strength one-team base model;
see `README.md` in this notes folder. The revised two-team season model
is pending explicit instruction.

- We want to make it so that weaker teams are still able to get good picks but we dont want to incentivize tanking
- We need to make tanking a non-profitable deviation e.g. making competing always S.P.
- Use logistic regression to determine if a player/pick will end up a bust or not and consider that in the value of a pick?

## Historical validation and future policy experiments

- Validate the 2019 full probability matrix against official probability tables, then compare historical realized lottery outcomes with their state-specific distributions. Account for ties and eligibility; annual samples are small.
- Reconstruct historical late-season states and compare model incentives with observable behavior. Losing is not proof of tanking; lineup/rest data may be imperfect proxies.
- Use older draft classes to estimate player values and later fully observed classes for testing. For historical backtests, only use data available at the time.
- Compare the 2019, 2027 and alternative mechanisms on identical historical or synthetic states. Interpret new-rule results as counterfactual simulations, not guaranteed future predictions.
- Estimate player outcome distributions, including bust and elite-player probabilities. Giannis (15) and Jokic (41) motivate studying upside outside the lottery; include later picks if expanding the draft-value analysis.
- Optional: logistic regression for objectively defined success thresholds using pick position and pre-draft features. Compare to pick-only baseline, use chronological holdout and evaluate calibration/Brier score. Avoid leakage and do not treat elite probability as expected wins.
- Keep ML, heterogeneous utility, fan demand, revenue and multi-season extensions secondary to the core mechanism-design question.


- Pick 3 historically outperformed pick 2 in both periods. (James Wiseman)
- Use stats instead of ML because we're moreseo looking for pick valuations not necessarily player performance, although it is correlated with valuation
- What about trades during the draft? E.g. Luka and Trae Young trade

The baseline model assumes that each team retains ownership of its own draft pick and does not explicitly account for draft-day trades, previously traded picks, pick protections, or swap rights. These arrangements may alter tanking incentives by changing which teams benefit from particular lottery outcomes. Future research could extend the framework to incorporate conditional pick ownership, interteam bargaining, and multi-season draft asset management.

## December 15 — Extensions to Strategic Incentive Analysis

### General vs. Team-Specific Analysis

The current baseline is a two-team, simultaneous-move, single-game model with complete information.

Potential layers of analysis:

- General theoretical analysis of dominant strategies and NE.
- Numerical analysis across lottery positions and eligibility categories.
- Specific historical NBA team matchups.
- Counterfactual analysis of historical situations under the 2019 and 2027 mechanisms.
- Season-long analysis of changing tanking incentives.

The general analysis identifies properties of the mechanisms independently of team identity. Historical case studies could demonstrate how these properties apply to realistic NBA situations.

### Historical Team-Specific Case Studies

Consider selecting actual late-season NBA matchups and incorporating:

- Current team records.
- Estimated team abilities.
- Remaining games.
- Standings implications of winning versus losing.
- Lottery eligibility categories.
- Expected draft rewards.
- Different preferences for current versus future success.

Apply both lottery mechanisms to the same historical situation to isolate the effect of changing the mechanism.

Potential scenarios:

- Teams near the bottom-three standings boundary.
- Teams near Play-In qualification boundaries.
- Teams whose lottery categories are effectively fixed.
- Teams with unequal abilities and different competitive expectations.

Account for standings ties, tiebreakers, and feasible eligibility transitions.

Historical counterfactuals should not be interpreted as evidence that actual teams intentionally tanked.

### Tanking as an Evolving Strategic Decision

Teams may not commit to a single strategy for an entire season.

Possible team trajectories:

- Rebuilding teams that prioritize future success from the beginning of the season.
- Teams that initially compete but begin tanking after underperforming.
- Teams with low preseason expectations that become unexpectedly competitive.
- Contending teams that compete throughout the season.
- Teams that stop tanking once additional losses no longer improve their expected draft rewards.

A central question is whether lottery reforms affect not only the incentive to tank, but also when tanking begins, how long it persists, and whether teams switch strategies throughout a season.

### Rolling Season Simulation

Extend the single-game framework by evaluating strategic incentives at different points throughout an 82-game season.

At each decision point:

1. Observe current standings and team records.
2. Estimate team abilities using information available at that point in the season.
3. Simulate remaining regular-season games under specified future effort policies.
4. Simulate postseason qualification and relevant Play-In outcomes.
5. Estimate final lottery outcome distributions conditional on winning or losing the next game.
6. Calculate conditional expected draft rewards.
7. Determine whether competing or tanking is optimal in the current one-game comparison.

Define:

- D_W(t): Expected future draft reward conditional on winning the next game.
- D_L(t): Expected future draft reward conditional on losing the next game.
- Delta(t) = D_L(t) - D_W(t).

Under the simplified wins-plus-draft-value objective and fixed continuation policies, tanking is optimal when:

delta * Delta(t) > 1.

Potential outputs:

- Tanking incentives as a function of games played.
- First game at which tanking becomes optimal.
- Duration of tanking incentives.
- Number of strategic switches.
- Fraction of games in which competing is optimal.
- Comparisons between the 2019 and 2027 mechanisms.
- Sensitivity to team abilities and preseason expectations.

### Learning About Team Ability

The baseline assumes team abilities are known.

In reality, teams may enter a season with uncertain expectations about their own and their opponents' abilities.

Possible approaches:

- Preseason win projections as initial ability estimates.
- Observed winning percentages.
- Rolling performance averages.
- Strength-of-schedule adjustments.
- Bayesian updating of team ability.

Observed performance is affected by both underlying ability and effort. Therefore, winning percentage alone may not accurately identify team ability when teams are already tanking.

A more advanced model could distinguish underlying ability from observed performance and strategic effort.

### Simultaneous vs. Sequential Games

The current baseline assumes simultaneous effort decisions.

A sequential extension could allow one team to observe another team's effort decision before choosing its own strategy.

However, under the current utility specification, the direction of a team's effort preference is independent of the opponent's effort. Consequently, changing the order of decisions alone would not substantially change the predicted outcomes when strategies are strictly dominant.

Sequential decisions may become more meaningful if the model incorporates effort costs, opponent-dependent payoffs, incomplete information, or future strategic interactions.

### Dynamic Game Extensions

Distinguish between:

- Single-game simultaneous model.
- Single-game sequential model.
- Repeated season-long strategic decisions.
- Multi-team strategic interactions.
- Dynamic games with forward-looking strategic decisions.
- Incomplete-information games with learning.
- Multi-season games incorporating roster development.

A rolling simulation with assumed continuation policies is not equivalent to solving a full dynamic equilibrium.

A full dynamic model would require teams to anticipate how current outcomes affect future states, playoff qualification, and their opponents' future strategies.

### Additional Payoff Considerations

The current model primarily captures current wins and future draft rewards.

Season-long analysis may require additional considerations:

- Value of qualifying for the playoffs.
- Value of qualifying for or advancing through the Play-In Tournament.
- Championship contention.
- Revenue and fan demand.
- Costs of exerting effort.
- Differences in organizational preferences for current and future success.
- Uncertainty about future player development.

Without playoff-related benefits, the model may underestimate the incentive to compete near postseason qualification boundaries.

These considerations should be distinguished from the draft lottery incentives that form the central focus of the baseline analysis.

### Draft-Pick Ownership and Trades

The current model assumes teams retain ownership of their own draft picks.

Potential future research:

- Previously traded draft picks.
- Draft-day trades.
- Conditional pick protections.
- Pick swaps.
- Trading draft assets for established players.
- Interteam bargaining.
- Multi-season draft asset management.

These arrangements may change which teams benefit from particular lottery outcomes and introduce additional strategic incentives.

Historical player production remains attributed to the original draft position regardless of subsequent team membership.

Explicit trade modeling is outside the scope of the current project.

### Implementation Priorities

Complete the core analysis first:

- Expected lottery rewards.
- Marginal benefits of losing.
- Numerical payoff matrices.
- Dominant strategies and NE.
- Bootstrap uncertainty propagation.
- Sensitivity analysis.
- League objectives and competitive balance.

Afterward, consider:

- Historical team-specific case studies.
- Simplified rolling season simulations.
- Strategic switching points throughout a season.
- Alternative lottery mechanism design.

Full dynamic equilibria, Bayesian strategic learning, and explicit trade modeling can remain future research if time does not permit implementation.

### Interactive Research Website

Consider developing a publicly accessible interactive website accompanying the research paper.

Potential features:
- Lottery probability explorer comparing mechanisms.
- Interactive historical draft-pick valuation curves.
- Expected and marginal draft reward visualizations.
- Adjustable team abilities and discount factors.
- Automatically calculated payoff matrices, best responses, dominant strategies, and NE.
- Historical team-specific scenarios.
- Season-long tanking incentive visualizations.
- Bootstrap confidence intervals and valuation sensitivity controls.

Reuse the CSV/JSON outputs generated by the Python research code to maintain consistency between the paper and website.

Potential deployment through GitHub Pages using a lightweight static frontend.

The website should communicate and demonstrate the research rather than replace the formal mathematical and computational analysis.

Prioritize implementation after completing the core research. Could also serve as a portfolio project following the course.
