"""Prepare the historical benchmarks and draft inputs used by Level 1.

All writes are confined to level1/data/processed. The original project results
are read as reference data. Run fetch_data.py first if raw files are absent.
"""

import csv
import math
import random
from collections import defaultdict
from pathlib import Path

LEVEL = Path(__file__).resolve().parents[1]
REPO = LEVEL.parent
RAW = LEVEL / "data" / "raw"
PROCESSED = LEVEL / "data" / "processed"


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_csv(name, fields, rows):
    # Explicit field order makes the generated tables easy to inspect.
    with (PROCESSED / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def historical_standings():
    """Rebuild regular-season records from game results.

    The source labels some Play-In and NBA Cup final games as regular season.
    Cutoffs remove post-season games, and the Cup finals below do not count
    toward the regular-season standings. Other Cup games do count.
    """
    season_end = {2019: "2019-04-10", 2020: "2020-08-14", 2021: "2021-05-16",
                  2022: "2022-04-10", 2023: "2023-04-09", 2024: "2024-04-14",
                  2025: "2025-04-13", 2026: "2026-04-12"}
    cup_finals = {"2023-12-09", "2024-12-17", "2025-12-16"}
    east = set("ATL BOS BRK CHI CHO CLE DET IND MIA MIL NYK ORL PHI TOR WAS".split())
    west = set("DAL DEN GSW HOU LAC LAL MEM MIN NOP OKC PHO POR SAC SAS UTA".split())
    records = defaultdict(lambda: [0, 0])
    for game in read_csv(RAW / "nba_games.csv"):
        year, date = int(game["season"]), game["date"]
        if (year not in season_end or game["type"] != "Regular season"
                or date > season_end[year] or date in cup_finals):
            continue
        home, away = game["home"], game["away"]
        home_pts, away_pts = int(game["home_pts"]), int(game["away_pts"])
        if home_pts == away_pts or home not in east | west or away not in east | west:
            raise ValueError(f"Invalid game {game['game_id']}")
        records[year, home][int(home_pts < away_pts)] += 1
        records[year, away][int(away_pts < home_pts)] += 1
    rows = []
    for year in season_end:
        if {team for y, team in records if y == year} != east | west:
            raise ValueError(f"Incomplete standings for {year}")
        for team in sorted(east | west):
            wins, losses = records[year, team]
            rows.append(dict(year=year, team=team, conference="East" if team in east else "West",
                             wins=wins, losses=losses, games=wins+losses,
                             win_rate=wins/(wins+losses)))
    write_csv("historical_standings.csv",
              ["year", "team", "conference", "wins", "losses", "games", "win_rate"], rows)
    return rows


def historical_benchmarks():
    """Keep record-ranked teams separate from actual lottery winners.

    The lottery source reports the record of the underlying pick. Its team
    label can refer to a holder, so preserve it as a source label. The NBA
    supplement supplies 2026, the year absent from the GitHub lottery file.
    """
    standings = historical_standings()
    # Top-pick source labels are checked against the franchise's season record.
    # This avoids confusing a traded pick's holder with its original team.
    team_codes = {"New Orleans": "NOP", "Memphis": "MEM", "New York": "NYK",
                  "Minnesota": "MIN", "Golden State": "GSW", "Charlotte": "CHO",
                  "Detroit": "DET", "Houston": "HOU", "Cleveland": "CLE",
                  "Orlando": "ORL", "OK City": "OKC", "San Antonio": "SAS",
                  "Portland": "POR", "Atlanta": "ATL", "Washington": "WAS",
                  "Brooklyn": "BRK", "Dallas": "DAL", "Philadelphia": "PHI", "Utah": "UTA"}
    by_team = {(r["year"], r["team"]): r for r in standings}
    rows = []
    # Select the three weakest records from all 30 teams. Team IDs give a
    # deterministic order when records tie, which can affect membership.
    for year in range(2019, 2027):
        ordered = sorted((r for r in standings if r["year"] == year),
                         key=lambda r: (r["win_rate"], r["team"]))
        for position, entry in enumerate(ordered[:3], 1):
            rows.append(dict(year=year, group="bottom_three", position=position,
                             source_team_label=entry["team"], wins=entry["wins"],
                             losses=entry["losses"], source="GitHub game log; see README"))
    for entry in read_csv(RAW / "lottery.csv"):
        year = int(entry["year"])
        if not 2019 <= year <= 2025:
            continue
        for group, column in (("top_pick", "result_position"),):
            position = int(entry[column])
            if 1 <= position <= 3:
                rows.append(dict(year=year, group=group, position=position,
                                 source_team_label=entry["team"],
                                 wins=int(entry["record_w"]),
                                 losses=int(entry["record_l"]),
                                 source="GitHub draft-potential-by-team lottery.csv"))

    for entry in read_csv(LEVEL / "data" / "official_2026.csv"):
        if entry["group"] == "bottom_three":
            continue  # Already derived from the complete standings above.
        rows.append(dict(year=2026, group=entry["group"],
                         position=int(entry["position"]),
                         source_team_label=entry["team"], wins=int(entry["win"]),
                         losses=int(entry["loss"]), source=entry["source"]))

    keys = {(r["year"], r["group"], r["position"]) for r in rows}
    # Require all three positions for both groups in each of the eight years.
    expected = {(y, g, p) for y in range(2019, 2027)
                for g in ("bottom_three", "top_pick") for p in range(1, 4)}
    if len(keys) != len(rows) or keys != expected:
        raise ValueError("Historical benchmark records are incomplete or duplicated")
    for row in rows:
        if row["group"] == "top_pick":
            team = team_codes[row["source_team_label"]]
            record = by_team[row["year"], team]
            if (row["wins"], row["losses"]) != (record["wins"], record["losses"]):
                raise ValueError(f"Top-pick record mismatch: {row['year']} {team}")
        else:
            team = row["source_team_label"]
        row["team_id"] = team
        games = row["wins"] + row["losses"]
        row["games"] = games
        row["win_rate"] = row["wins"] / games
    write_csv("historical_weak_teams.csv",
              ["year", "group", "position", "team_id", "source_team_label", "wins", "losses",
               "games", "win_rate", "source"],
              sorted(rows, key=lambda r: (r["year"], r["group"], r["position"])))
    summary = []
    for group in ("bottom_three", "top_pick"):
        values = [r["win_rate"] for r in rows if r["group"] == group]
        summary.append(dict(group=group, first_year=2019, last_year=2026,
                            observations=len(values), mean_win_rate=sum(values)/len(values)))
    write_csv("weak_team_summary.csv",
              ["group", "first_year", "last_year", "observations", "mean_win_rate"], summary)
    return summary


def draft_values():
    """Reconstruct four-year player values and cohort bootstrap from raw data."""
    seasons = defaultdict(list)
    for row in read_csv(RAW / "player_advanced.csv"):
        if row["lg"] == "NBA":
            seasons[(row["player_id"], int(row["season"]))].append(row)

    def season_ws(player, year):
        records = seasons.get((player, year), [])
        if not records:
            return 0.0  # No NBA appearance in this career season.
        total = [r for r in records if r["team"] == "TOT" or
                 (r["team"].endswith("TM") and r["team"][:-2].isdigit())]
        if len(total) > 1:
            raise ValueError(f"Multiple aggregate records for {player}, {year}")
        if total:
            return float(total[0]["ws"])
        if len({r["team"] for r in records}) != len(records):
            raise ValueError(f"Duplicate team records for {player}, {year}")
        return sum(float(r["ws"]) for r in records)

    cohorts = {}
    player_rows = []
    for row in read_csv(RAW / "draft_history.csv"):
        if row["lg"] != "NBA":
            continue
        year = int(row["season"])
        if not 2000 <= year <= 2022:
            continue
        pick = int(row["overall_pick"])
        if not 1 <= pick <= 30:
            continue
        key = (year, pick)
        if key in cohorts:
            raise ValueError(f"Duplicate draft position {key}")
        values = [season_ws(row["player_id"], year + k) for k in range(1, 5)]
        cohorts[key] = sum(values)
        player_rows.append(dict(year=year, pick=pick, player_id=row["player_id"],
                                ws_1=values[0], ws_2=values[1], ws_3=values[2],
                                ws_4=values[3], four_year_ws=sum(values)))
    if any((year, pick) not in cohorts for year in range(2000, 2023)
           for pick in range(1, 17)):
        raise ValueError("Expected 23 complete draft cohorts for picks 1–16")
    write_csv("historical_draft_values.csv",
              ["year", "pick", "player_id", "ws_1", "ws_2", "ws_3", "ws_4", "four_year_ws"],
              sorted(player_rows, key=lambda r: (r["year"], r["pick"])))

    # Check the reconstructed means against the already published estimates.
    reference = {int(r["Pick"]): float(r["Empirical_Mean"])
                 for r in read_csv(REPO / "results" / "draft_pick_values.csv")}
    for pick in range(1, 17):
        mean = sum(cohorts[y, pick] for y in range(2000, 2023)) / 23
        if not math.isclose(mean, reference[pick], abs_tol=1e-6):
            raise ValueError(f"Reconstructed mean differs for pick {pick}: {mean}")

    # Nonlottery finishes need values too. Some older drafts lack pick 30,
    # so each additional position uses its available observations.
    reference_rows = {int(r["Pick"]): r for r in read_csv(REPO / "results" / "draft_pick_values.csv")}
    extended = []
    for pick in range(1, 31):
        observations = [(y, cohorts[y, pick]) for y in range(2000, 2023) if (y, pick) in cohorts]
        if not observations:
            raise ValueError(f"No historical observations for pick {pick}")
        mean = sum(v for _, v in observations) / len(observations)
        early = [v for y, v in observations if y <= 2010]
        modern = [v for y, v in observations if y >= 2011]
        if pick <= 16:
            iso = float(reference_rows[pick]["Isotonic_Value"])
        else:
            iso = mean
        extended.append(dict(pick=pick, observations=len(observations), empirical=mean,
                             early_era=sum(early)/len(early), modern_era=sum(modern)/len(modern),
                             isotonic=iso))

    # Pool adjacent increasing blocks in the extension. Keep the published
    # first 16 isotonic values fixed and cap the extension at pick 16.
    ceiling = extended[15]["isotonic"]
    blocks = []
    for row in extended[16:]:
        blocks.append([min(ceiling, row["empirical"]), 1])
        while len(blocks) > 1 and blocks[-2][0] > blocks[-1][0]:
            right, left = blocks.pop(), blocks.pop()
            n = left[1] + right[1]
            blocks.append([(left[0]*left[1] + right[0]*right[1])/n, n])
    fitted = [value for value, count in blocks for _ in range(count)]
    for row, value in zip(extended[16:], fitted):
        row["isotonic"] = value
    write_csv("draft_values_30.csv", ["pick", "observations", "empirical", "early_era",
                                      "modern_era", "isotonic"], extended)

    # Resample whole years to preserve dependence across picks. The Python
    # random generator gives a new reproducible set of draws with the same
    # bootstrap method as the original NumPy implementation.
    rng = random.Random(42)
    fields = [f"Pick_{p}" for p in range(1, 31)]
    with (PROCESSED / "draft_value_bootstrap.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(fields)
        for _ in range(10000):
            years = rng.choices(range(2000, 2023), k=23)
            # Missing historical picks are omitted from that pick's mean.
            writer.writerow([sum(cohorts[y, p] for y in years if (y, p) in cohorts) /
                             sum((y, p) in cohorts for y in years)
                             for p in range(1, 31)])


def lottery_inputs():
    """Create a readable table of the existing mechanism rewards."""
    rows = []
    for mechanism in (2019, 2027):
        for entry in read_csv(REPO / "results" / f"expected_draft_values_{mechanism}.csv"):
            position = int(entry["Position"])
            if mechanism == 2019:
                state = f"record_rank_{position}"
            elif position <= 3:
                state = "bottom_three"
            elif position <= 10:
                state = "other_non_play_in"
            elif position <= 14:
                state = "play_in_9_10"
            else:
                state = "play_in_7_8_loser"
            rows.append(dict(mechanism=mechanism, position=position, state=state,
                             empirical=entry["Empirical"], early_era=entry["Early_Era"],
                             modern_era=entry["Modern_Era"], isotonic=entry["Isotonic"],
                             ci_lower=entry["CI_Lower"], ci_upper=entry["CI_Upper"]))
    write_csv("lottery_rewards.csv", ["mechanism", "position", "state", "empirical",
                                      "early_era", "modern_era", "isotonic",
                                      "ci_lower", "ci_upper"], rows)

    # Preserve the complete pick distributions in long form for later analysis.
    probabilities = []
    for mechanism, count in ((2019, 14), (2027, 16)):
        matrix = read_csv(REPO / "results" / f"lottery_{mechanism}_exact.csv")
        if len(matrix) != count:
            raise ValueError(f"Unexpected {mechanism} lottery size")
        for position, row in enumerate(matrix, 1):
            probs = [float(row[f"Pick_{p}"]) for p in range(1, count + 1)]
            if not math.isclose(sum(probs), 1, abs_tol=1e-6):
                raise ValueError(f"Invalid probability row {mechanism}, {position}")
            for pick, probability in enumerate(probs, 1):
                probabilities.append(dict(mechanism=mechanism, position=position,
                                          pick=pick, probability=probability))
    write_csv("lottery_probabilities.csv", ["mechanism", "position", "pick", "probability"],
              probabilities)
    write_csv("draft_pick_values.csv", list(read_csv(REPO / "results" / "draft_pick_values.csv")[0]),
              read_csv(REPO / "results" / "draft_pick_values.csv"))


def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    summary = historical_benchmarks()
    draft_values()
    lottery_inputs()
    for row in summary:
        print(f"{row['group']}: {row['mean_win_rate']:.4f} ({row['observations']} records)")
    print(f"Prepared inputs in {PROCESSED}")


if __name__ == "__main__":
    main()
