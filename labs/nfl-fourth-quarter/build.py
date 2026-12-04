"""Build the 2025 regular-season score snapshot from two public nflverse CSVs."""
import argparse
import csv
import gzip
from pathlib import Path

FIELDS = ("game_id", "week", "date", "away_team", "home_team", "away_after_q3",
          "home_after_q3", "away_final", "home_final", "overtime")


def read_games(schedule_path, plays_path):
    with open(schedule_path, newline="", encoding="utf-8-sig") as f:
        schedule = {}
        for game in csv.DictReader(f):
            if game["season"] != "2025" or game["game_type"] != "REG":
                continue
            game_id = game["game_id"]
            if game_id in schedule:
                raise ValueError(f"duplicate schedule row for {game_id}")
            schedule[game_id] = game

    markers = {}
    last_score = {}
    with gzip.open(plays_path, "rt", newline="", encoding="utf-8-sig") as f:
        for play in csv.DictReader(f):
            game_id = play["game_id"]
            if game_id not in schedule:
                continue
            teams = (play["away_team"], play["home_team"])
            expected = schedule[game_id]
            if teams != (expected["away_team"], expected["home_team"]):
                raise ValueError(f"teams disagree for {game_id}")
            if play["total_away_score"] and play["total_home_score"]:
                last_score[game_id] = (int(play["total_away_score"]), int(play["total_home_score"]))
            if play["qtr"] == "3" and play["quarter_end"] == "1":
                if game_id in markers or play["time"] != "00:00" or play["desc"] != "END QUARTER 3":
                    raise ValueError(f"ambiguous third-quarter marker for {game_id}")
                markers[game_id] = (int(play["total_away_score"]), int(play["total_home_score"]))

    if len(schedule) != 272 or schedule.keys() != markers.keys():
        raise ValueError("expected one third-quarter marker for each of 272 scheduled games")
    rows = []
    for game_id in sorted(schedule):
        game = schedule[game_id]
        final = (int(game["away_score"]), int(game["home_score"]))
        if last_score.get(game_id) != final:
            raise ValueError(f"play-by-play final differs from schedule for {game_id}")
        rows.append((game_id, int(game["week"]), game["gameday"], game["away_team"],
                     game["home_team"], *markers[game_id], *final, int(game["overtime"])))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    parser.add_argument("plays", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = read_games(args.schedule, args.plays)
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(rows)
