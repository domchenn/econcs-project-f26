# Notes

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
