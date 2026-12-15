import csv
from pathlib import Path

from src.game.two_team_game import (
    load_expected_values,
    get_draft_reward,
    payoff_matrices,
    dominant_strategies,
    best_responses,
    find_nash_equilibria,
    strategies,
    strategy_names,
    COMPETE
)

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"

# Representative hypothetical scenarios
scenarios = [
    ("3/4 Boundary", 3, 4, 3, 4),
    ("5/6 Boundary", 5, 6, 5, 6),
    ("9/10 Boundary", 9, 10, 9, 10),
    ("10/11 Boundary", 10, 11, 10, 11),
    ("14/15 Boundary", 14, 15, 14, 15),
    ("Asymmetric Incentives", 9, 10, 5, 6)
]

valuations = [
    "Empirical",
    "Early_Era",
    "Modern_Era",
    "Isotonic"
]

discount_factors = [0.5, 0.8, 1.0]

rows = []

for year in [2019, 2027]:
    for valuation in valuations:

        values = load_expected_values(
            year, valuation
        )

        for scenario in scenarios:

            name, loss_i, win_i, loss_j, win_j = scenario

            # Skip positions outside the lottery
            if max(loss_i, win_i, loss_j, win_j) > len(values):
                continue

            draft_win_i = get_draft_reward(values, win_i)
            draft_loss_i = get_draft_reward(values, loss_i)

            draft_win_j = get_draft_reward(values, win_j)
            draft_loss_j = get_draft_reward(values, loss_j)

            for delta in discount_factors:

                payoff_i, payoff_j = payoff_matrices(
                    alpha_i=0.5,
                    alpha_j=0.5,
                    wins_i=25,
                    wins_j=25,
                    draft_win_i=draft_win_i,
                    draft_loss_i=draft_loss_i,
                    draft_win_j=draft_win_j,
                    draft_loss_j=draft_loss_j,
                    delta_i=delta,
                    delta_j=delta,
                    eta=1.0,
                    value_scale=1.0
                )

                best_i, best_j = best_responses(
                    payoff_i, payoff_j
                )

                equilibria = find_nash_equilibria(
                    payoff_i, payoff_j
                )

                dominant_i = dominant_strategies(
                    payoff_i, "i"
                )[0]

                dominant_j = dominant_strategies(
                    payoff_j, "j"
                )[0]

                for row, e_i in enumerate(strategies):
                    for col, e_j in enumerate(strategies):

                        league_effort = (
                            e_i + e_j
                        ) / 2

                        rows.append({
                            "Mechanism": year,
                            "Scenario": name,
                            "Valuation": valuation,
                            "Discount_Factor": delta,
                            "Value_Scale": 1.0,
                            "Ability_i": 0.5,
                            "Ability_j": 0.5,
                            "Effort_Effectiveness": 1.0,
                            "Wins_i": 25,
                            "Wins_j": 25,
                            "Losing_Position_i": loss_i,
                            "Winning_Position_i": win_i,
                            "Losing_Position_j": loss_j,
                            "Winning_Position_j": win_j,
                            "Marginal_Reward_i": (
                                draft_loss_i - draft_win_i
                            ),
                            "Marginal_Reward_j": (
                                draft_loss_j - draft_win_j
                            ),
                            "Strategy_i": strategy_names[e_i],
                            "Strategy_j": strategy_names[e_j],
                            "Utility_i": payoff_i[row, col],
                            "Utility_j": payoff_j[row, col],
                            "Best_Response_i": best_i[row, col],
                            "Best_Response_j": best_j[row, col],
                            "Dominant_Strategy_i": dominant_i,
                            "Dominant_Strategy_j": dominant_j,
                            "Is_NE": (
                                (e_i, e_j) in equilibria
                            ),
                            "League_Effort": league_effort
                        })

# Export payoff matrix results
output_path = results_dir / "payoff_matrices.csv"

with open(output_path, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=list(rows[0].keys())
    )

    writer.writeheader()
    writer.writerows(rows)

print("Payoff matrix analysis completed.")
print(f"Games analyzed: {len(rows) // 4}")
print(f"Strategy profiles: {len(rows)}")
print(f"Exported: {output_path.name}")
