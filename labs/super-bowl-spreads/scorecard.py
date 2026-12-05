"""Convert the nflverse schedule CSV to a 1999–2025 Super Bowl scorecard."""
import csv
import sys
from decimal import Decimal
from pathlib import Path

FIELDS = ["season", "game_date", "game_id", "away", "home", "away_score",
          "home_score", "home_spread_line", "favorite", "expected_margin",
          "favorite_margin", "margin_above_line", "result_group"]


def score_game(row):
    home, away = row["home_team"], row["away_team"]
    home_score, away_score = int(row["home_score"]), int(row["away_score"])
    line = Decimal(row["spread_line"])
    if not line.is_finite() or home_score == away_score:
        raise ValueError(f"Check the line and final score for {row['game_id']}")
    game = dict(season=int(row["season"]), game_date=row["gameday"], game_id=row["game_id"],
                away=away, home=home, away_score=away_score, home_score=home_score,
                home_spread_line=line)
    if line == 0:
        return dict(game, favorite="", expected_margin=0, favorite_margin="",
                    margin_above_line="", result_group="Pick 'em")
    favored_home = line > 0
    margin = home_score - away_score if favored_home else away_score - home_score
    above = margin - abs(line)
    if margin < 0:
        group = "Underdog won"
    elif above > 0:
        group = "Favorite covered"
    elif above == 0:
        group = "Push"
    else:
        group = "Favorite won by less"
    return dict(game, favorite=home if favored_home else away, expected_margin=abs(line),
                favorite_margin=margin, margin_above_line=above, result_group=group)


def build(reader):
    games = [score_game(r) for r in reader if r["game_type"] == "SB" and
             1999 <= int(r["season"]) <= 2025]
    games.sort(key=lambda r: r["season"])
    if [g["season"] for g in games] != list(range(1999, 2026)):
        raise ValueError("Expected one completed championship per season from 1999 through 2025")
    return games


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scorecard.py path/to/games.csv")
    with Path(sys.argv[1]).open(newline="", encoding="utf-8-sig") as source:
        games = build(csv.DictReader(source))
    writer = csv.DictWriter(sys.stdout, FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(games)
