import csv
import math
from pathlib import Path

from src.game.two_team_game import (
    load_expected_values,
    theoretical_strategy,
    critical_discount_factor
)

base_dir = Path(__file__).resolve().parents[2]
results_dir = base_dir / "results"

valuations = [
    "Empirical",
    "Early_Era",
    "Modern_Era",
    "Isotonic"
]

value_scales = [0.5, 1.0, 2.0]

discount_factors = [
    0.0, 0.25, 0.5, 0.75, 1.0
]

# Analyze each lottery mechanism
for year in [2019, 2027]:

    rows = []

    for valuation in valuations:

        values = load_expected_values(
            year, valuation
        )

        for r in range(1, len(values)):

            draft_loss = values[r - 1]
            draft_win = values[r]

            marginal_reward = (
                draft_loss - draft_win
            )

            for value_scale in value_scales:

                critical_delta = critical_discount_factor(
                    draft_win,
                    draft_loss,
                    value_scale
                )

                for delta in discount_factors:

                    strategy = theoretical_strategy(
                        draft_win,
                        draft_loss,
                        delta=delta,
                        value_scale=value_scale,
                        eta=1.0
                    )

                    rows.append({
                        "Mechanism": year,
                        "Losing_Position": r,
                        "Winning_Position": r + 1,
                        "Valuation": valuation,
                        "Draft_Win": draft_win,
                        "Draft_Loss": draft_loss,
                        "Marginal_Reward": marginal_reward,
                        "Value_Scale": value_scale,
                        "Discount_Factor": delta,
                        "Critical_Discount": (
                            critical_delta
                            if math.isfinite(critical_delta)
                            else ""
                        ),
                        "Discounted_Benefit": (
                            delta * value_scale
                            * marginal_reward
                        ),
                        "Optimal_Strategy": strategy
                    })

    output_path = (
        results_dir
        / f"strategic_incentives_{year}.csv"
    )

    with open(output_path, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"\n{year} strategic analysis:")
    print(f"Scenarios: {len(rows)}")
    print(f"Exported: {output_path.name}")
