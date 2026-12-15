"""Explore assumptions and propagate historical pick-value uncertainty."""

import csv
import itertools
import json
import math
from collections import Counter

from model import LEVEL, PROCESSED, compare_actions, eligibility, read_csv, standings_options, win_distribution, win_probability
from run_level1 import RESULTS, write_rows


def exposure(scenario, config, mechanism, action, tau, probabilities):
    """Probability of each pick after averaging over wins and ties."""
    p = win_probability(scenario["strength"], action, tau)
    weights = [0.0] * 30
    for w, win_prob in win_distribution(scenario["games_remaining"], p, scenario["wins_so_far"]):
        if not win_prob:
            continue
        for order, tie_prob in standings_options(w, config):
            kind, position = eligibility(order, mechanism, config)
            mass = win_prob * tie_prob
            if kind == "fixed_pick":
                weights[position - 1] += mass
            else:
                for pick, probability in probabilities[mechanism, position]:
                    weights[pick - 1] += mass * probability
    return weights


def quantile(sorted_values, q):
    """Linear interpolation between adjacent bootstrap observations."""
    index = (len(sorted_values) - 1) * q
    low = math.floor(index)
    high = math.ceil(index)
    return sorted_values[low] + (index-low) * (sorted_values[high]-sorted_values[low])


def bootstrap_summary(config):
    """Propagate cohort draws through the baseline utility difference."""
    baseline = config["baseline"]
    probabilities = {}
    for row in read_csv(PROCESSED / "lottery_probabilities.csv"):
        key = (int(row["mechanism"]), int(row["position"]))
        probabilities.setdefault(key, []).append((int(row["pick"]), float(row["probability"])))
    # All draws share the same pick exposure. Compute that exposure once.
    differences = {}
    for scenario in config["scenarios"]:
        for mechanism in (2019, 2027):
            c = exposure(scenario, config, mechanism, 0, baseline["tau"], probabilities)
            t = exposure(scenario, config, mechanism, 1, baseline["tau"], probabilities)
            differences[scenario["name"], mechanism] = [b-a for a, b in zip(c, t)]
    samples = {key: [] for key in differences}
    with (PROCESSED / "draft_value_bootstrap.csv").open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            values = [float(row[f"Pick_{p}"]) for p in range(1, 31)]
            for scenario in config["scenarios"]:
                cost = -scenario["games_remaining"] * scenario["strength"] * baseline["tau"]
                for mechanism in (2019, 2027):
                    key = scenario["name"], mechanism
                    gain = sum(w*v for w, v in zip(differences[key], values))
                    samples[key].append(cost + baseline["lambda"] * baseline["eta"] * gain)
    rows = []
    for (scenario, mechanism), values in samples.items():
        values.sort()
        rows.append(dict(scenario=scenario, mechanism=mechanism, draws=len(values),
                         lower_95=quantile(values, .025), upper_95=quantile(values, .975),
                         fraction_tank=sum(v > 1e-9 for v in values)/len(values),
                         fraction_compete=sum(v < -1e-9 for v in values)/len(values)))
    return rows


def main():
    config = json.loads((LEVEL / "config" / "scenarios.json").read_text())
    sweep = config["sensitivity"]
    rows = []
    for scenario, strength, tau, discount, eta, valuation, mechanism in itertools.product(
            config["scenarios"], sweep["strengths"], sweep["taus"], sweep["lambdas"],
            sweep["etas"], sweep["valuations"], (2019, 2027)):
        adjusted = dict(scenario, strength=strength)
        result = compare_actions(adjusted, config, mechanism, tau, discount, eta, valuation)
        rows.append(dict(scenario=scenario["name"], mechanism=mechanism, strength=strength,
                         tau=tau, discount=discount, eta=eta, valuation=valuation, **result))
    write_rows("sensitivity_results.csv", rows)
    write_rows("bootstrap_summary.csv", bootstrap_summary(config))
    print(f"Saved {len(rows)} sensitivity comparisons and bootstrap summaries in {RESULTS}")


if __name__ == "__main__":
    main()
