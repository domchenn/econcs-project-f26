"""Compute the Level 1 action comparison and its intermediate tables."""

import csv
import json
from pathlib import Path

from model import (LEVEL, compare_actions, eligibility, load_rewards, reward_at_wins,
                   standings_options, win_distribution, win_probability)

RESULTS = LEVEL / "results"


def write_rows(name, rows):
    RESULTS.mkdir(parents=True, exist_ok=True)
    with (RESULTS / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    config = json.loads((LEVEL / "config" / "scenarios.json").read_text())
    baseline = config["baseline"]
    comparisons, reforms, distributions, states = [], [], [], []
    rewards, values = load_rewards(baseline["valuation"])
    for scenario in config["scenarios"]:
        name = scenario["name"]
        for action, a in (("C", 0), ("T", 1)):
            p = win_probability(scenario["strength"], a, baseline["tau"])
            for w, probability in win_distribution(scenario["games_remaining"], p, scenario["wins_so_far"]):
                distributions.append(dict(scenario=name, action=action, wins=w, probability=probability))
        by_mechanism = {}
        for mechanism in (2019, 2027):
            result = compare_actions(scenario, config, mechanism, baseline["tau"],
                                     baseline["lambda"], baseline["eta"], baseline["valuation"])
            comparisons.append(dict(scenario=name, mechanism=mechanism,
                                    strength=scenario["strength"], tau=baseline["tau"],
                                    discount=baseline["lambda"], eta=baseline["eta"], **result))
            by_mechanism[mechanism] = result
            # Each row represents one possible tie resolution. The probability
            # is conditional on the stated win total, before the action's odds.
            for w in range(scenario["wins_so_far"], scenario["wins_so_far"] + scenario["games_remaining"] + 1):
                for order, tie_probability in standings_options(w, config):
                    kind, position = eligibility(order, mechanism, config)
                    reward = rewards[mechanism, position] if kind == "lottery" else values[position]
                    states.append(dict(scenario=name, mechanism=mechanism, wins=w,
                                       tie_probability=tie_probability, kind=kind,
                                       position=position, expected_reward=reward))
        reforms.append(dict(scenario=name, preferred_2019=by_mechanism[2019]["preferred_action"],
                            preferred_2027=by_mechanism[2027]["preferred_action"],
                            difference_2019=by_mechanism[2019]["utility_difference"],
                            difference_2027=by_mechanism[2027]["utility_difference"],
                            reform_effect=by_mechanism[2027]["utility_difference"] -
                            by_mechanism[2019]["utility_difference"]))
    write_rows("action_comparison.csv", comparisons)
    write_rows("mechanism_comparison.csv", reforms)
    write_rows("win_distributions.csv", distributions)
    write_rows("eligibility_by_wins.csv", states)
    for row in reforms:
        print(row)


if __name__ == "__main__":
    main()
