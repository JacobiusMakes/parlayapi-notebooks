"""Reconcile 2025 regular-season player stats with the individual PAT plays."""
import argparse
import csv
import gzip
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from html import escape
from pathlib import Path


@dataclass(frozen=True)
class Game:
    day: str
    week: int
    away: str
    home: str


def rows(path):
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["season"] == "2025" and row["season_type"] == "REG":
                yield row


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_plays(path):
    games = {}
    results = defaultdict(Counter)
    seen_plays = set()
    for row in rows(path):
        game_id = row["game_id"]
        game = Game(date.fromisoformat(row["game_date"]).isoformat(), int(row["week"]),
                    row["away_team"], row["home_team"])
        require(games.setdefault(game_id, game) == game, f"Inconsistent game: {game_id}")
        result = row["extra_point_result"]
        if row["extra_point_attempt"] != "1":
            require(result in ("NA", ""), f"Unexpected result outside an attempt: {game_id}")
            continue
        play = (game_id, row["play_id"])
        require(play not in seen_plays and row["play_type"] == "extra_point"
                and row["play_deleted"] != "1" and row["two_point_attempt"] != "1",
                f"Ambiguous attempt: {play}")
        require(result in ("good", "failed", "blocked"), f"Unknown PAT result: {play}")
        kicker, team = row["kicker_player_id"], row["posteam"]
        require(kicker not in ("", "NA") and team in (game.away, game.home),
                f"Missing kicker or team: {play}")
        seen_plays.add(play)
        results[(game_id, kicker, team)][result] += 1
    require(len(games) == 272, "Incomplete 2025 regular-season game set")
    return games, results


def player_results(weekly, plays):
    games, remaining = read_plays(plays)
    output = []
    for row in rows(weekly):
        attempts = int(row["pat_att"] or 0)
        if not attempts:
            continue
        key = (row["game_id"], row["player_id"], row["team"])
        counts = remaining.pop(key, None)
        require(counts is not None, f"Missing play match or duplicate weekly row: {key}")
        game = games[row["game_id"]]
        require({row["team"], row["opponent_team"]} == {game.away, game.home}
                and int(row["week"]) == game.week, f"Fixture mismatch: {key}")
        made, missed, blocked = (int(row[field]) for field in ("pat_made", "pat_missed", "pat_blocked"))
        require((made, missed, blocked) == (counts["good"], counts["failed"], counts["blocked"])
                and made + missed + blocked == attempts, f"Counts disagree: {key}")
        output.append(dict(game_id=key[0], game_date=game.day, week=game.week, away=game.away,
                           home=game.home, team=key[2], player_id=key[1],
                           player=row["player_display_name"], attempts=attempts, made=made,
                           missed=missed, blocked=blocked))
    require(not remaining, "PAT plays with no weekly player record")
    return sorted(output, key=lambda r: (r["week"], r["game_date"], r["game_id"], r["team"], r["player_id"]))


def write_files(records, csv_path, table_path):
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    with table_path.open("w", encoding="utf-8", newline="") as stream:
        for row in records:
            values = [row["week"], row["game_date"], f'{row["away"]} @ {row["home"]}',
                      row["player"], row["team"], f'{row["made"]}/{row["attempts"]}',
                      row["missed"], row["blocked"]]
            cells = "".join(f"<td>{escape(str(value))}</td>" for value in values)
            stream.write(f"<tr>{cells}</tr>\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("weekly", "plays", "output_csv", "output_table"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    write_files(player_results(args.weekly, args.plays), args.output_csv, args.output_table)
