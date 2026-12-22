"""Run python3 replay.py next to games.csv. No third-party dependencies or web requests."""
import csv
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def payout(odds):
    if abs(odds) < 100:
        raise ValueError("Expected American odds")
    return Fraction(100, -odds) if odds < 0 else Fraction(odds, 100)


def settle(row):
    """One unit at risk on the shorter payout. Refund tied games."""
    away, home = [payout(int(row[side + "_moneyline"])) for side in ("away", "home")]
    if away == home:
        return "skip", 0
    margin = int(row["home_score"]) - int(row["away_score"])
    if margin == 0:
        return "push", 0
    if (home < away) == (margin > 0):
        return "win", min(away, home)
    return "loss", -1


def summarize(rows, label):
    outcomes = [settle(row) for row in rows]
    counts = [sum(s == name for s, _ in outcomes) for name in ("win", "loss", "push", "skip")]
    wins, losses, pushes, skipped = counts
    risk = wins + losses + pushes
    net = sum((profit for _, profit in outcomes), Fraction())
    return dict(season=label, games=len(rows), bets=risk, wins=wins, losses=losses,
                pushes=pushes, skipped=skipped, decided_win_pct=round(float(100*wins/(wins+losses)), 2),
                net_units=round(float(net), 6), net_usd_at_10=round(float(net*10), 2),
                roi_pct=round(float(100*net/risk), 2))


def replay():
    with (ROOT / "games.csv").open(encoding="utf-8", newline="") as stream:
        data = list(csv.DictReader(stream))
    if len(data) != 1359 or len({row["game_id"] for row in data}) != len(data):
        raise ValueError("Expected the full set of 1,359 distinct games")
    years = sorted({row["season"] for row in data})
    if years != ["2021", "2022", "2023", "2024", "2025"]:
        raise ValueError("Check the season range")
    return {
        "all": summarize(data, "2021-2025"),
        "seasons": [summarize([r for r in data if r["season"] == y], y) for y in years],
        "scope": "NFL regular seasons only. Historical simulation by ParlayAPI. No evidence of fillable odds or future returns.",
        "rules": "One unit risked on the shorter moneyline. Skip equal payouts. Refund ties. Win percentage excludes pushes. ROI divides unrounded net by all units risked including pushes.",
        "source": "Lee Sharpe / nflverse schedules, retrieved 2026-12-22. CC BY 4.0. Selected and grouped by ParlayAPI.",
        "source_url": "https://github.com/nflverse/nflverse-data/releases/tag/schedules",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "guide": "https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/",
        "data": "https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/games.csv",
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
