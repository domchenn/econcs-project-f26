"""Prepare the historical benchmarks and draft inputs used by Level 1.

All writes are confined to level1/data/processed. The original project results
are read as reference data. Run fetch_data.py first if raw files are absent.
"""

import csv
import math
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
    for year in range(2019, 2026 + 1):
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
    expected = {(y, g, p) for y in range(2019, 2026 + 1)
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


def draft_values(horizon=4):
    """Estimate d_p as mean player Win Shares over horizon career seasons.

    horizon=1 measures rookie-season production. horizon=4 measures the
    first four seasons after the draft. Missing NBA seasons contribute zero.
    The statistic is player production, not a causal increase in team wins.
    """
    if horizon not in (1, 4):
        raise ValueError("draft_value_seasons must be 1 or 4")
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

    player_rows = []
    observed_draft_picks = set()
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
        if key in observed_draft_picks:
            raise ValueError(f"Duplicate draft position {key}")
        observed_draft_picks.add(key)
        # Each season is measured after the draft year. Aggregate rows
        # prevent counting a traded player's production more than once.
        total_ws = sum(season_ws(row["player_id"], year + k)
                       for k in range(1, horizon + 1))
        player_rows.append(dict(year=year, pick=pick, player_id=row["player_id"],
                                career_seasons=horizon, player_ws=total_ws))
    write_csv("historical_draft_values.csv",
              ["year", "pick", "player_id", "career_seasons", "player_ws"],
              sorted(player_rows, key=lambda r: (r["year"], r["pick"])))

    # d_p is the historical mean for pick p in player Win Shares.
    pick_rows = []
    for pick in range(1, 31):
        observations = [row["player_ws"] for row in player_rows if row["pick"] == pick]
        if not observations:
            raise ValueError(f"No observations for pick {pick}")
        pick_rows.append({"pick": pick, "observations": len(observations),
                          "career_seasons": horizon,
                          "d_p": sum(observations) / len(observations)})
    write_csv("draft_pick_values.csv",
              ["pick", "observations", "career_seasons", "d_p"], pick_rows)


def lottery_inputs():
    """Prepare the 2019 rank-by-pick probability matrix for Level 1."""
    matrix = read_csv(REPO / "results" / "lottery_2019_exact.csv")
    if len(matrix) != 14:
        raise ValueError("The 2019 lottery input must contain 14 rank rows")
    probabilities = []
    for rank, row in enumerate(matrix, start=1):
        values = [float(row[f"Pick_{pick}"]) for pick in range(1, 15)]
        if not math.isclose(sum(values), 1.0, abs_tol=1e-6):
            raise ValueError(f"Pick probabilities for lottery rank {rank} do not sum to one")
        for pick, probability in enumerate(values, start=1):
            probabilities.append({"lottery_rank": rank, "pick": pick,
                                  "probability": probability})
    write_csv("lottery_probabilities_2019.csv",
              ["lottery_rank", "pick", "probability"], probabilities)


def main(horizon=4):
    PROCESSED.mkdir(parents=True, exist_ok=True)
    summary = historical_benchmarks()
    draft_values(horizon)
    lottery_inputs()
    for row in summary:
        print(f"{row['group']}: {row['mean_win_rate']:.4f} ({row['observations']} records)")
    print(f"Prepared historical benchmarks and Level 1 inputs in {PROCESSED}")


if __name__ == "__main__":
    main()
