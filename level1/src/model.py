"""Level 1 model. Notation follows FinalProjectWriteup.tex.

One team chooses a in {C,T}. Other teams' final records are fixed inputs.
All expectations are calculated by summing over wins, without simulation noise.
"""

import csv
import json
import math
from functools import lru_cache
from pathlib import Path

LEVEL = Path(__file__).resolve().parents[1]
PROCESSED = LEVEL / "data" / "processed"


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def win_probability(s, a, tau):
    """p(s,a) = s(1 - tau*a), with C=0 and T=1."""
    if not (0 <= s <= 1 and 0 <= tau <= 1 and a in (0, 1)):
        raise ValueError("Invalid strength, action or tanking effect")
    return s * (1 - tau * a)


def win_distribution(n, p, w0=0):
    """W = w0 + Binomial(n,p). The endpoint cases p=0 and p=1 work too."""
    if n < 0 or not 0 <= p <= 1:
        raise ValueError("Invalid number of games or probability")
    return [(w0 + x, math.comb(n, x) * p**x * (1-p)**(n-x))
            for x in range(n + 1)]


def standings_options(w, config):
    """Return possible final orders and probabilities for target-team ties.

    Other teams with equal records use a stable alphabetical tie order. The
    target is inserted uniformly among teams tied with it. This is an explicit
    approximation to NBA tie procedures, which can split lottery combinations.
    """
    teams = []
    for conference, wins in config["other_teams"].items():
        for index, other_wins in enumerate(wins, 1):
            teams.append((other_wins, f"{conference}_{index:02d}", conference))
    teams.sort(key=lambda t: (-t[0], t[1]))
    higher = [t for t in teams if t[0] > w]
    tied = [t for t in teams if t[0] == w]
    lower = [t for t in teams if t[0] < w]
    target = (w, "TARGET", config["target_conference"])
    for insertion in range(len(tied) + 1):
        yield (higher + tied[:insertion] + [target] + tied[insertion:] + lower,
               1 / (len(tied) + 1))


def eligibility(order, mechanism, config):
    """Map a final league order to a lottery row or a deterministic pick.

    Conference seeds are derived from this same order. The scenario fixes
    postseason outcomes conditional on those seeds. This makes the two
    mechanisms comparable in the same underlying standings.
    """
    conference_rank = {}
    counts = {c: 0 for c in config["other_teams"]}
    for _, team, conference in order:
        counts[conference] += 1
        conference_rank[team] = counts[conference]
    if sorted(counts.values()) != [15, 15]:
        raise ValueError("A scenario must contain 15 teams per conference")

    if mechanism == 2019:
        playoff_seeds = set(config["postseason"]["2019_playoff_seeds"])
        if len(playoff_seeds) != 8:
            raise ValueError("Specify eight playoff seeds per conference")
        lottery = [t for t in reversed(order) if conference_rank[t[1]] not in playoff_seeds]
        if len(lottery) != 14:
            raise ValueError("2019 lottery must have 14 teams")
        ids = [t[1] for t in lottery]
        if "TARGET" in ids:
            return "lottery", ids.index("TARGET") + 1
        nonlottery = [t[1] for t in reversed(order) if t[1] not in ids]
        return "fixed_pick", 15 + nonlottery.index("TARGET")

    if mechanism == 2027:
        loser_seed = config["postseason"]["2027_7_8_loser_seed"]
        if loser_seed not in (7, 8):
            raise ValueError("The 7/8 game loser must be seed 7 or 8")
        bottom = {t[1] for t in order[-3:]}
        lottery_ids = set()
        for _, team, _ in order:
            seed = conference_rank[team]
            if seed >= 9 or seed == loser_seed:
                lottery_ids.add(team)
        if len(lottery_ids) != 16 or not bottom.issubset(lottery_ids):
            raise ValueError("Scenario conflicts with modeled 2027 lottery categories")
        if "TARGET" not in lottery_ids:
            nonlottery = [t[1] for t in reversed(order) if t[1] not in lottery_ids]
            return "fixed_pick", 17 + nonlottery.index("TARGET")
        if "TARGET" in bottom:
            return "lottery", 1  # Representative row for the bottom three.
        seed = conference_rank["TARGET"]
        if seed >= 11:
            return "lottery", 4  # Other non Play-In teams.
        if seed in (9, 10):
            return "lottery", 11  # 9/10 Play-In seeds.
        return "lottery", 15  # 7/8 game loser.
    raise ValueError("Unknown lottery mechanism")


@lru_cache(maxsize=None)
def load_rewards(valuation):
    """Read the prepared reward rows and values for fixed nonlottery picks."""
    rewards = {(int(r["mechanism"]), int(r["position"])): float(r[valuation])
               for r in read_csv(PROCESSED / "lottery_rewards.csv")}
    values = {int(r["pick"]): float(r[valuation])
              for r in read_csv(PROCESSED / "draft_values_30.csv")}
    return rewards, values


def reward_at_wins(w, mechanism, config, rewards, values):
    """Average draft value over tie resolutions for a given final win total."""
    total = 0.0
    for order, probability in standings_options(w, config):
        kind, position = eligibility(order, mechanism, config)
        reward = rewards[mechanism, position] if kind == "lottery" else values[position]
        total += probability * reward
    return total


@lru_cache(maxsize=32)
def reward_grid(config_json, mechanism, valuation):
    """Eligibility depends on final wins, so reuse it across parameter sweeps."""
    config = json.loads(config_json)
    rewards, values = load_rewards(valuation)
    return [reward_at_wins(w, mechanism, config, rewards, values)
            for w in range(config["games"] + 1)]


def action_result(scenario, config, mechanism, action, tau, discount, eta, valuation):
    """U^M(a) = E[W|a] + lambda * eta * E[D_M|a]."""
    s, n, w0 = scenario["strength"], scenario["games_remaining"], scenario["wins_so_far"]
    if w0 < 0 or w0 + n > config["games"]:
        raise ValueError("Wins and remaining games exceed season length")
    p = win_probability(s, action, tau)
    grid = reward_grid(json.dumps(config, sort_keys=True), mechanism, valuation)
    distribution = win_distribution(n, p, w0)
    expected_wins = w0 + n*p
    expected_reward = sum(prob * grid[w] for w, prob in distribution if prob > 0)
    return {"win_probability": p, "expected_wins": expected_wins,
            "expected_draft_reward": expected_reward,
            "utility": expected_wins + discount * eta * expected_reward}


def compare_actions(scenario, config, mechanism, tau, discount, eta, valuation):
    """Calculate the best action against this fixed environment."""
    compete = action_result(scenario, config, mechanism, 0, tau, discount, eta, valuation)
    tank = action_result(scenario, config, mechanism, 1, tau, discount, eta, valuation)
    draft_gain = tank["expected_draft_reward"] - compete["expected_draft_reward"]
    difference = tank["utility"] - compete["utility"]
    # If the draft gain is positive, this is the discount factor at which
    # current wins lost exactly offset the future reward. It can exceed 1.
    wins_lost = compete["expected_wins"] - tank["expected_wins"]
    critical_lambda = wins_lost / (eta * draft_gain) if eta > 0 and draft_gain > 1e-12 else ""
    # A small numerical tolerance handles floating point ties.
    preferred = "T" if difference > 1e-9 else "C" if difference < -1e-9 else "indifferent"
    return {"compete_wins": compete["expected_wins"], "tank_wins": tank["expected_wins"],
            "compete_reward": compete["expected_draft_reward"], "tank_reward": tank["expected_draft_reward"],
            "draft_gain": draft_gain, "compete_utility": compete["utility"],
            "tank_utility": tank["utility"], "utility_difference": difference,
            "preferred_action": preferred, "critical_lambda": critical_lambda}
