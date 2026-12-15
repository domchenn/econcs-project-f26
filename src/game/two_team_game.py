import math
import numpy as np
from pathlib import Path

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"

# Strategic effort levels
TANK = 0
COMPETE = 1

strategies = [COMPETE, TANK]

strategy_names = {
    COMPETE: "Compete",
    TANK: "Tank"
}


# Standard normal cumulative distribution function
def normal_cdf(x):
    return 0.5 * (
        1 + math.erf(x / math.sqrt(2))
    )


# Probability that team i defeats team j
def win_probability(
    alpha_i, alpha_j, e_i, e_j, eta=1.0
):
    difference = (
        alpha_i - alpha_j
        + eta * (e_i - e_j)
    )

    return normal_cdf(
        difference / math.sqrt(2)
    )


# Construct the win probability matrix for team i
def win_probability_matrix(
    alpha_i, alpha_j, eta=1.0
):
    matrix = np.zeros((2, 2))

    for row, e_i in enumerate(strategies):
        for col, e_j in enumerate(strategies):
            matrix[row, col] = win_probability(
                alpha_i, alpha_j,
                e_i, e_j, eta
            )

    return matrix

# Load expected draft rewards for a given mechanism
def load_expected_values(year, valuation="Empirical"):

    assert year in [2019, 2027]

    data = np.genfromtxt(
        results_dir / f"expected_draft_values_{year}.csv",
        delimiter=",",
        names=True
    )

    assert valuation in [
        "Empirical",
        "Early_Era",
        "Modern_Era",
        "Isotonic"
    ]

    expected_values = data[valuation]

    assert len(expected_values) == (
        14 if year == 2019 else 16
    )

    return expected_values


# Retrieve expected reward for a lottery position
def get_draft_reward(expected_values, position):

    assert 1 <= position <= len(expected_values)

    return expected_values[position - 1]

# Calculate expected team utility
def team_utility(
    wins,
    p_win,
    draft_win,
    draft_loss,
    delta=1.0,
    value_scale=1.0
):

    assert 0 <= p_win <= 1
    assert 0 <= delta <= 1
    assert value_scale >= 0

    # Expected current-season wins
    expected_wins = wins + p_win

    # Expected future draft contribution
    expected_draft = (
        p_win * draft_win
        + (1 - p_win) * draft_loss
    )

    # Total expected utility
    utility = (
        expected_wins
        + delta * value_scale * expected_draft
    )

    return utility

# Construct payoff matrices for both teams
def payoff_matrices(
    alpha_i,
    alpha_j,
    wins_i,
    wins_j,
    draft_win_i,
    draft_loss_i,
    draft_win_j,
    draft_loss_j,
    delta_i=1.0,
    delta_j=1.0,
    eta=1.0,
    value_scale=1.0
):

    payoff_i = np.zeros((2, 2))
    payoff_j = np.zeros((2, 2))

    for row, e_i in enumerate(strategies):
        for col, e_j in enumerate(strategies):

            p_i = win_probability(
                alpha_i, alpha_j,
                e_i, e_j, eta
            )

            p_j = 1 - p_i

            payoff_i[row, col] = team_utility(
                wins_i,
                p_i,
                draft_win_i,
                draft_loss_i,
                delta_i,
                value_scale
            )

            payoff_j[row, col] = team_utility(
                wins_j,
                p_j,
                draft_win_j,
                draft_loss_j,
                delta_j,
                value_scale
            )

    return payoff_i, payoff_j

# Identify best responses for both teams
def best_responses(payoff_i, payoff_j, tolerance=1e-10):

    best_i = np.zeros((2, 2), dtype=bool)
    best_j = np.zeros((2, 2), dtype=bool)

    # Team i chooses between rows
    for col in range(2):

        maximum = np.max(payoff_i[:, col])

        best_i[:, col] = (
            payoff_i[:, col] >= maximum - tolerance
        )

    # Team j chooses between columns
    for row in range(2):

        maximum = np.max(payoff_j[row, :])

        best_j[row, :] = (
            payoff_j[row, :] >= maximum - tolerance
        )

    return best_i, best_j

# Identify all pure-strategy Nash equilibria
def find_nash_equilibria(payoff_i, payoff_j):

    best_i, best_j = best_responses(
        payoff_i, payoff_j
    )

    equilibria = []

    for row in range(2):
        for col in range(2):

            if best_i[row, col] and best_j[row, col]:

                equilibria.append((
                    strategies[row],
                    strategies[col]
                ))

    return equilibria

# Identify strictly and weakly dominant strategies
def dominant_strategies(
    payoff, player, tolerance=1e-10
):

    if player == "i":
        differences = payoff[0, :] - payoff[1, :]

    elif player == "j":
        differences = payoff[:, 0] - payoff[:, 1]

    else:
        raise ValueError("Player must be i or j")

    if np.all(differences > tolerance):
        return "Compete", "Strictly dominant"

    if np.all(differences < -tolerance):
        return "Tank", "Strictly dominant"

    if np.all(np.abs(differences) <= tolerance):
        return "Both", "Indifferent"

    if np.all(differences >= -tolerance):
        return "Compete", "Weakly dominant"

    if np.all(differences <= tolerance):
        return "Tank", "Weakly dominant"

    return "None", "No dominant strategy"

# Determine optimal strategy using the theoretical condition
def theoretical_strategy(
    draft_win,
    draft_loss,
    delta=1.0,
    value_scale=1.0,
    eta=1.0,
    tolerance=1e-10
):

    marginal_reward = draft_loss - draft_win

    incentive = delta * value_scale * marginal_reward

    # Effort has no effect on outcomes
    if eta == 0:
        return "Both"

    if incentive > 1 + tolerance:
        return "Tank"

    if incentive < 1 - tolerance:
        return "Compete"

    return "Both"

# Calculate the critical discount factor for tanking
def critical_discount_factor(
    draft_win,
    draft_loss,
    value_scale=1.0
):

    assert value_scale >= 0

    marginal_reward = draft_loss - draft_win

    effective_reward = (
        value_scale * marginal_reward
    )

    # No positive draft-related benefit from losing
    if effective_reward <= 0:
        return math.inf

    return 1 / effective_reward

# Validate equilibrium calculations
def validate_equilibrium_solver():

    scenarios = [
        ("Both compete", 0.5, 0.5, 1.0,
         [(COMPETE, COMPETE)]),

        ("Both tank", 2.0, 2.0, 1.0,
         [(TANK, TANK)]),

        ("Only team i tanks", 2.0, 0.5, 1.0,
         [(TANK, COMPETE)]),

        ("Only team j tanks", 0.5, 2.0, 1.0,
         [(COMPETE, TANK)]),

        ("Team i indifferent", 1.0, 0.5, 1.0,
         [(COMPETE, COMPETE), (TANK, COMPETE)]),

        ("Both indifferent", 1.0, 1.0, 1.0,
         [(COMPETE, COMPETE), (COMPETE, TANK),
          (TANK, COMPETE), (TANK, TANK)]),

        ("No effort effect", 2.0, 2.0, 0.0,
         [(COMPETE, COMPETE), (COMPETE, TANK),
          (TANK, COMPETE), (TANK, TANK)])
    ]

    for name, marginal_i, marginal_j, eta, expected_ne in scenarios:

        payoff_i, payoff_j = payoff_matrices(
            alpha_i=0.5,
            alpha_j=0.5,
            wins_i=25,
            wins_j=25,
            draft_win_i=10,
            draft_loss_i=10 + marginal_i,
            draft_win_j=10,
            draft_loss_j=10 + marginal_j,
            delta_i=1.0,
            delta_j=1.0,
            eta=eta
        )

        equilibria = find_nash_equilibria(
            payoff_i, payoff_j
        )

        assert set(equilibria) == set(expected_ne), name

        print(f"{name}: passed")

    print("\nEquilibrium solver validation passed.")
    
# Compare numerical and theoretical strategy predictions
def validate_theoretical_predictions():

    num_tests = 0

    for year in [2019, 2027]:
        for valuation in [
            "Empirical",
            "Early_Era",
            "Modern_Era",
            "Isotonic"
        ]:

            values = load_expected_values(
                year, valuation
            )

            for r in range(1, len(values)):
                draft_loss = values[r - 1]
                draft_win = values[r]

                for delta in [0.0, 0.25, 0.5, 0.75, 1.0]:
                    for eta in [0.0, 0.5, 1.0, 2.0]:
                        for value_scale in [0.5, 1.0, 2.0]:

                            payoff_i, payoff_j = payoff_matrices(
                                alpha_i=0.8,
                                alpha_j=0.3,
                                wins_i=25,
                                wins_j=25,
                                draft_win_i=draft_win,
                                draft_loss_i=draft_loss,
                                draft_win_j=draft_win,
                                draft_loss_j=draft_loss,
                                delta_i=delta,
                                delta_j=delta,
                                eta=eta,
                                value_scale=value_scale
                            )

                            predicted = theoretical_strategy(
                                draft_win,
                                draft_loss,
                                delta,
                                value_scale,
                                eta
                            )

                            numerical_i = dominant_strategies(
                                payoff_i, "i"
                            )[0]

                            numerical_j = dominant_strategies(
                                payoff_j, "j"
                            )[0]

                            assert numerical_i == predicted
                            assert numerical_j == predicted

                            num_tests += 1

    print(
        f"\nTheoretical predictions validated "
        f"across {num_tests} scenarios."
    )

# Validate the probability model
def validate_win_probability():

    # Equal abilities and equal effort
    for effort in strategies:
        assert np.isclose(
            win_probability(
                0.5, 0.5, effort, effort
            ),
            0.5
        )

    # Positive effort effectiveness
    for eta in [0.5, 1.0, 2.0]:
        for opponent_effort in strategies:

            p_compete = win_probability(
                0.5, 0.5,
                COMPETE, opponent_effort, eta
            )

            p_tank = win_probability(
                0.5, 0.5,
                TANK, opponent_effort, eta
            )

            assert p_compete > p_tank

    # Zero effort effectiveness
    matrix = win_probability_matrix(
        0.5, 0.5, eta=0
    )

    assert np.allclose(matrix, 0.5)

    # Higher ability increases win probability
    assert (
        win_probability(
            0.8, 0.5, COMPETE, COMPETE
        )
        >
        win_probability(
            0.2, 0.5, COMPETE, COMPETE
        )
    )

    # Probability bounds and symmetry
    for alpha_i in [0.0, 0.5, 1.0]:
        for alpha_j in [0.0, 0.5, 1.0]:
            for eta in [0.0, 0.5, 1.0, 2.0]:
                for e_i in strategies:
                    for e_j in strategies:

                        p_i = win_probability(
                            alpha_i, alpha_j,
                            e_i, e_j, eta
                        )

                        p_j = win_probability(
                            alpha_j, alpha_i,
                            e_j, e_i, eta
                        )

                        assert 0 <= p_i <= 1
                        assert 0 <= p_j <= 1

                        assert np.isclose(
                            p_i + p_j, 1
                        )

    print("Win probability validation passed.")
    
if __name__ == "__main__":

    validate_win_probability()

    scenarios = [
        ("Equal teams", 0.5, 0.5, 1.0),
        ("Unequal teams", 0.8, 0.3, 1.0),
        ("Low effort effect", 0.5, 0.5, 0.5),
        ("High effort effect", 0.5, 0.5, 2.0),
        ("No effort effect", 0.5, 0.5, 0.0)
    ]

    for name, alpha_i, alpha_j, eta in scenarios:

        matrix = win_probability_matrix(
            alpha_i, alpha_j, eta
        )

        print(f"\n{name}")
        print(f"Team i ability: {alpha_i}")
        print(f"Team j ability: {alpha_j}")
        print(f"Effort effectiveness: {eta}")

        print("Rows: Team i (Compete, Tank)")
        print("Columns: Team j (Compete, Tank)")
        print(np.round(matrix, 4))

    # Example game under the 2019 mechanism
    expected_values = load_expected_values(2019)

    payoff_i, payoff_j = payoff_matrices(
        alpha_i=0.5,
        alpha_j=0.5,
        wins_i=25,
        wins_j=25,
        draft_win_i=get_draft_reward(expected_values, 10),
        draft_loss_i=get_draft_reward(expected_values, 9),
        draft_win_j=get_draft_reward(expected_values, 10),
        draft_loss_j=get_draft_reward(expected_values, 9),
        delta_i=0.8,
        delta_j=0.8,
        eta=1.0
    )

    print("\n2019 Example Game")

    print("\nTeam i Payoff Matrix:")
    print(np.round(payoff_i, 4))

    print("\nTeam j Payoff Matrix:")
    print(np.round(payoff_j, 4))

    print("\nCombined Payoff Matrix:")

    for row in range(2):
        for col in range(2):
            print(
                f"({payoff_i[row, col]:.4f}, "
                f"{payoff_j[row, col]:.4f})",
                end="  "
            )

        print()

    # Identify best responses
    best_i, best_j = best_responses(
        payoff_i, payoff_j
    )

    print("\nTeam i Best Responses:")
    print(best_i)

    print("\nTeam j Best Responses:")
    print(best_j)

    # Identify dominant strategies
    print("\nDominant Strategies:")

    print(
        "Team i:",
        dominant_strategies(payoff_i, "i")
    )

    print(
        "Team j:",
        dominant_strategies(payoff_j, "j")
    )

    # Identify pure-strategy NE
    equilibria = find_nash_equilibria(
        payoff_i, payoff_j
    )

    print("\nPure-Strategy Nash Equilibria:")

    for e_i, e_j in equilibria:
        print(
            f"({strategy_names[e_i]}, "
            f"{strategy_names[e_j]})"
        )

    print("\nValidating equilibrium solver...")
    validate_equilibrium_solver()

    print("\nValidating theoretical predictions...")
    validate_theoretical_predictions()
