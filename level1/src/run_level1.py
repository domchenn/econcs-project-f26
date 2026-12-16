"""Prepare local data and run the baseline plus small parameter groups.

Run once from the repository root with python3 level1/src/run_level1.py.
The configuration lists each group explicitly. No interactive input is needed.
"""

import csv
import itertools
import json
from copy import deepcopy
from datetime import datetime, timezone

import aggregate_data
from model import (LEVEL, compare_actions, read_2019_lottery_probabilities,
                   read_pick_values, validate_configuration)

RESULTS = LEVEL / "results"
CONFIG_PATH = LEVEL / "config" / "model_parameters.json"


def write_rows(path, rows):
    """Write a nonempty table with columns in insertion order."""
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def parameter_cases(config):
    """Yield the saved baseline followed by each configured parameter group.

    Each group varies only its listed parameters. Every other parameter
    stays at its baseline value. Multiple lists within a group form all
    combinations, for example each s_t paired with each tau.
    """
    yield "baseline", deepcopy(config)
    for group in config["parameter_groups"]:
        names = list(group["vary"])
        if not names or any(not group["vary"][name] for name in names):
            raise ValueError("Each parameter group needs nonempty value lists")
        if any(name not in config["parameters"] for name in names):
            raise ValueError(f"Unknown parameter in group {group['name']}")
        for values in itertools.product(*(group["vary"][name] for name in names)):
            case = deepcopy(config)
            case["parameters"].update(zip(names, values))
            validate_configuration(case)
            yield group["name"], case


def main():
    """Prepare data, evaluate both actions per case, and save all outputs."""
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    validate_configuration(config)
    cases = list(parameter_cases(config))
    horizon = config["draft_value_seasons"]
    # This rebuilds historical benchmarks, d_p, and the 2019 lottery inputs
    # from the raw snapshots already present in level1/data/raw/.
    aggregate_data.main(horizon=horizon)
    lottery_probabilities = read_2019_lottery_probabilities()
    d_by_pick = read_pick_values()

    # Save each run separately so later parameter choices preserve results.
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    destination = RESULTS / stamp
    destination.mkdir(parents=True)
    (destination / "parameters.json").write_text(json.dumps(config, indent=2) + "\n")
    actions, comparisons, wins, picks = [], [], [], []
    for index, (group, case) in enumerate(cases):
        compete, tank, difference, preferred = compare_actions(
            case, lottery_probabilities, d_by_pick
        )
        # Every row includes the complete parameter set for interpretation.
        identity = dict(case_id=index, group=group, career_seasons=horizon,
                        **case["parameters"])
        comparisons.append(dict(
            **identity,
            current_utility_lost=compete["expected_u_t"]-tank["expected_u_t"],
            draft_reward_gain=tank["expected_d_P_t"]-compete["expected_d_P_t"],
            difference_tank_minus_compete=difference, preferred_action=preferred,
        ))
        for action in (compete, tank):
            summary = {key: value for key, value in action.items()
                       if key not in ("win_distribution", "pick_distribution")}
            actions.append(dict(**identity, **summary))
            for w_t, probability in action["win_distribution"]:
                wins.append(dict(case_id=index, group=group, action=action["action"],
                                 W_t=w_t, probability=probability))
            for p, probability in action["pick_distribution"].items():
                picks.append(dict(case_id=index, group=group, action=action["action"],
                                  P_t=p, probability=probability, d_p=d_by_pick[p]))
    write_rows(destination / "action_values.csv", actions)
    write_rows(destination / "action_comparison.csv", comparisons)
    write_rows(destination / "win_distribution.csv", wins)
    write_rows(destination / "pick_distribution.csv", picks)
    # Copy the exact empirical inputs used, since a later run may choose a
    # different career horizon and rebuild the shared processed data.
    for name in ("draft_pick_values.csv", "lottery_probabilities_2019.csv"):
        (destination / name).write_bytes((LEVEL / "data" / "processed" / name).read_bytes())
    print(f"Saved {len(cases)} parameter cases to {destination}")
    print("Open action_comparison.csv first. Positive differences favor tanking.")


if __name__ == "__main__":
    main()
