"""Build the 2022/23 Bundesliga CSV and SQLite replay from the pinned OpenFootball JSON.

Usage: python3 build.py de.1.json output-directory
Source: https://github.com/openfootball/football.json/blob/74f91dec7bc4c1ff3cd9f69efd756628498c5b1d/2022-23/de.1.json
"""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile

SOURCE_SHA256 = "b0c052dc75836dfc6b0d3781d35b828851db7377c9f6ccb39643dbbe1964f3bd"
COLUMNS = ("matchday", "match_date", "home", "away", "home_goals", "away_goals")


def build(source, output):
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError("Expected the pinned OpenFootball 2022/23 edition.")
    rows = []
    for game in json.loads(raw)["matches"]:
        day = int(game["round"].removeprefix("Matchday "))
        home_goals, away_goals = game["score"]["ft"]
        rows.append((day, game["date"], game["team1"], game["team2"], home_goals, away_goals))

    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as staged:
        stage = Path(staged)
        with (stage / "fixtures.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(COLUMNS)
            writer.writerows(rows)
        db = sqlite3.connect(stage / "bundesliga.db")
        try:
            db.execute("""CREATE TABLE fixtures (
                matchday INTEGER NOT NULL, match_date TEXT NOT NULL,
                home TEXT NOT NULL, away TEXT NOT NULL,
                home_goals INTEGER NOT NULL, away_goals INTEGER NOT NULL,
                PRIMARY KEY (home, away))""")
            db.executemany("INSERT INTO fixtures VALUES (?, ?, ?, ?, ?, ?)", rows)
            db.executescript(Path(__file__).with_name("standings.sql").read_text())
            db.commit()
        finally:
            db.close()
        for name in ("fixtures.csv", "bundesliga.db"):
            os.replace(stage / name, output / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.source, args.output)
