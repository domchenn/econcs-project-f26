"""One-team, one-season NBA draft incentive model.

The mathematical symbols in the comments match FinalProjectWriteup.tex.
The remaining 29 teams' final records are fixed. For each of the two
actions, this module exactly sums over the target team's possible wins,
record ties, and 2019 lottery picks.
"""

import csv
import math
from pathlib import Path

LEVEL = Path(__file__).resolve().parents[1]
PROCESSED = LEVEL / "data" / "processed"


def read_csv(path):
    """Read a CSV file as rows keyed by the column names."""
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def validate_configuration(config):
    """Check the one-season inputs before calculating any outcomes."""
    season = config["season"]
    if season["games_in_season"] != 82:
        raise ValueError("This Level 1 setup represents an 82-game season")
    if season["wins_so_far"] + season["games_remaining"] != 82:
        raise ValueError("Wins so far plus games remaining must equal 82")
    if not 0 <= season["wins_so_far"] <= 82:
        raise ValueError("Wins so far must be between 0 and 82")
    if config["target_conference"] != "East":
        raise ValueError("The single fixed standings environment places the target in the East")
    other_teams = config["other_team_wins"]
    if len(other_teams.get("East", [])) != 14 or len(other_teams.get("West", [])) != 15:
        raise ValueError("List 14 other Eastern teams and all 15 Western teams")
    if any(not 0 <= wins <= 82 for records in other_teams.values() for wins in records):
        raise ValueError("Every other team's wins must be between 0 and 82")
    parameters = config["parameters"]
    for name in ("s_t", "tau", "lambda"):
        if not 0 <= parameters[name] <= 1:
            raise ValueError(f"{name} must be between 0 and 1")
    if parameters["eta"] < 0 or not math.isfinite(parameters["eta"]):
        raise ValueError("eta must be finite and nonnegative")
    if parameters["alpha"] < 0 or parameters["beta"] < 0:
        raise ValueError("alpha and beta must be nonnegative")
    if parameters["gamma_w"] < 0:
        raise ValueError("gamma_w must be nonnegative")


def p_t(s_t, a_t, tau):
    """Per-game win chance p_t(s_t,a_t) = s_t(1 - tau*a_t).

    In the notation of the writeup, a_t=0 means compete and a_t=1 means
    tank. The parameter tau is the proportional reduction under tanking.
    """
    if not (0 <= s_t <= 1 and 0 <= tau <= 1 and a_t in (0, 1)):
        raise ValueError("s_t and tau must be in [0, 1], and a_t must be 0 or 1")
    return s_t * (1 - tau * a_t)


def win_distribution(n, probability, w0=0):
    """Return Pr(W_t=w | s_t,a_t) for each possible final win total.

    The writeup defines W_t as the sum of 82 independent game indicators
    Y_{t,g}. Summing a Binomial distribution gives the same exact result
    without simulating 82 separate random draws.
    """
    if n < 0 or not 0 <= probability <= 1:
        raise ValueError("Invalid remaining games or win probability")
    return [
        (w0 + x, math.comb(n, x) * probability**x * (1 - probability)**(n - x))
        for x in range(n + 1)
    ]


def read_2019_lottery_probabilities(path=None):
    """Read the 2019 lottery matrix as Pr(P_t=p | lottery rank).

    A row in the source matrix is a team's lottery rank. Its columns are
    picks 1 through 14. The function checks every probability row sums to 1.
    """
    probability_path = path or PROCESSED / "lottery_probabilities_2019.csv"
    probabilities = {rank: [] for rank in range(1, 15)}
    for row in read_csv(probability_path):
        rank = int(row["lottery_rank"])
        pick = int(row["pick"])
        probabilities[rank].append((pick, float(row["probability"])))
    for rank in probabilities:
        row = probabilities[rank]
        if len(row) != 14 or not math.isclose(sum(p for _, p in row), 1.0, abs_tol=1e-6):
            raise ValueError(f"Pick probabilities for lottery rank {rank} are incomplete")
    return probabilities


def read_pick_values(path=None):
    """Read d_p, mean player Win Shares over the selected career horizon.

    The data preparation step chooses one or four seasons after the draft.
    These are empirical player values in Win Shares, with no normalization.
    """
    value_path = path or PROCESSED / "draft_pick_values.csv"
    values = {int(row["pick"]): float(row["d_p"]) for row in read_csv(value_path)}
    if set(values) != set(range(1, 31)):
        raise ValueError("Expected draft values for picks 1 through 30")
    return values


def standings_options(w_t, config):
    """Return all target-team tie positions with equal insertion weights.

    Each opponent entry is (wins, team label, conference). The target's
    conference comes from the parameter file. Opponents tied with one
    another keep their stable labels. NBA tie procedures can split lottery
    combinations, so uniform insertion is a clearly stated approximation.
    """
    other_teams = []
    for conference, records in config["other_team_wins"].items():
        for index, wins in enumerate(records, start=1):
            other_teams.append((wins, f"{conference}_{index:02d}", conference))
    other_teams.sort(key=lambda team: (-team[0], team[1]))

    higher = [team for team in other_teams if team[0] > w_t]
    tied = [team for team in other_teams if team[0] == w_t]
    lower = [team for team in other_teams if team[0] < w_t]
    target = (w_t, "TARGET", config["target_conference"])

    for insertion in range(len(tied) + 1):
        order = higher + tied[:insertion] + [target] + tied[insertion:] + lower
        yield order, 1 / (len(tied) + 1)


def lottery_rank_or_pick(order, config):
    """Map standings to a 2019 lottery rank or a fixed first-round pick.

    L_2019 applies to the 14 teams that miss the playoffs. The parameter
    file specifies the assumed conference playoff seeds. Teams in the
    lottery receive a random pick from the exact matrix. Other teams are
    assigned their record-ordered pick after the lottery positions.
    """
    conference_rank = {}
    conference_counts = {name: 0 for name in config["other_team_wins"]}
    for _, team, conference in order:
        conference_counts[conference] += 1
        conference_rank[team] = conference_counts[conference]

    if sorted(conference_counts.values()) != [15, 15]:
        raise ValueError("The fixed environment must contain 15 teams per conference")

    playoff_seeds = set(config["playoff_seeds"])
    if len(playoff_seeds) != 8:
        raise ValueError("Specify eight playoff seeds per conference")

    lottery_teams = [team for team in reversed(order)
                     if conference_rank[team[1]] not in playoff_seeds]
    if len(lottery_teams) != 14:
        raise ValueError("The 2019 lottery contains 14 teams")
    lottery_labels = [team[1] for team in lottery_teams]

    if "TARGET" in lottery_labels:
        # The lottery rank is 1 for the worst record among lottery teams.
        return "lottery_rank", lottery_labels.index("TARGET") + 1

    non_lottery_teams = [team[1] for team in reversed(order)
                         if team[1] not in lottery_labels]
    return "fixed_pick", 15 + non_lottery_teams.index("TARGET")


def pick_distribution_for_wins(w_t, config, lottery_probabilities):
    """Calculate Pr(P_t=p | W_t=w_t) after averaging over tied standings."""
    pick_probabilities = {pick: 0.0 for pick in range(1, 31)}
    for order, tie_probability in standings_options(w_t, config):
        status, position = lottery_rank_or_pick(order, config)
        if status == "lottery_rank":
            for pick, lottery_probability in lottery_probabilities[position]:
                pick_probabilities[pick] += tie_probability * lottery_probability
        else:
            pick_probabilities[position] += tie_probability
    return pick_probabilities


def evaluate_action(action_name, a_t, config, lottery_probabilities, d_by_pick):
    """Calculate expected current utility and one-draft-reward value.

    u_t is the current-season utility in FinalProjectWriteup.tex.
    d_p is estimated player Win Shares at pick p over the selected horizon.
    This Level 1 approximation puts that reward into utility with eta (utility units per player Win Share) and
    discounts it once with lambda. All win totals and picks are summed over.
    """
    season = config["season"]
    parameters = config["parameters"]
    s_t = parameters["s_t"]
    tau = parameters["tau"]
    n = season["games_remaining"]
    w0 = season["wins_so_far"]
    games = season["games_in_season"]

    probability = p_t(s_t, a_t, tau)
    wins = win_distribution(n, probability, w0)
    expected_wins = sum(w_t * chance for w_t, chance in wins)

    # Revenue and current utility use the definitions in the foundation
    # writeup. The constants r_0 and gamma_s do not vary with this season's
    # action, but they remain in E[R_t] so the output follows that notation.
    revenue = (parameters["r_0"] + parameters["gamma_s"] * s_t
               + parameters["gamma_w"] * expected_wins / games)
    expected_u_t = parameters["alpha"] * expected_wins + parameters["beta"] * revenue

    # First calculate the pick distribution by possible W_t, then average
    # across the win distribution to obtain Pr(P_t=p | s_t,a_t).
    overall_pick_probabilities = {pick: 0.0 for pick in range(1, 31)}
    for w_t, win_chance in wins:
        if win_chance == 0:
            continue
        conditional_picks = pick_distribution_for_wins(
            w_t, config, lottery_probabilities
        )
        for pick, pick_chance in conditional_picks.items():
            overall_pick_probabilities[pick] += win_chance * pick_chance

    expected_d = sum(overall_pick_probabilities[pick] * d_by_pick[pick]
                     for pick in overall_pick_probabilities)
    draft_value = parameters["lambda"] * parameters["eta"] * expected_d
    action_value = expected_u_t + draft_value

    return {
        "action": action_name,
        "a_t": a_t,
        "p_t": probability,
        "expected_W_t": expected_wins,
        "expected_R_t": revenue,
        "expected_u_t": expected_u_t,
        "expected_d_P_t": expected_d,
        "discounted_draft_value": draft_value,
        "action_value": action_value,
        "win_distribution": wins,
        "pick_distribution": overall_pick_probabilities,
    }


def compare_actions(config, lottery_probabilities, d_by_pick):
    """Compare tank and compete using the action-specific value inside V_t."""
    compete = evaluate_action("compete", 0, config, lottery_probabilities, d_by_pick)
    tank = evaluate_action("tank", 1, config, lottery_probabilities, d_by_pick)
    difference = tank["action_value"] - compete["action_value"]
    if difference > 1e-9:
        preferred = "tank"
    elif difference < -1e-9:
        preferred = "compete"
    else:
        preferred = "indifferent"
    return compete, tank, difference, preferred
