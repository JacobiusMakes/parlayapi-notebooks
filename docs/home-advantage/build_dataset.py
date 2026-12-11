"""Build the 2019/20 Premier League fixture CSV. Uses Python 3.8+ only."""

import argparse
import csv
import hashlib
import io
import json
import sys
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

SOURCE = (
    "https://raw.githubusercontent.com/JacobiusMakes/football.json/"
    "25fbebcbb5163bee2c16e45d60b434ab5c4d92cc/2019-20/en.1.json"
)
DIGEST = "1c3e80a403e4ed52c8294d45a90679de7ed58ab5f62274dfbe0dec9162d559a9"
FIELDS = ("played_on", "phase", "pair_id", "home", "away", "home_goals", "away_goals")


def build(raw):
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Expected the pinned, corrected season export.")
    matches = json.loads(raw)["matches"]
    pairs = sorted({tuple(sorted((m["team1"], m["team2"]))) for m in matches})
    pair_ids = {pair: i for i, pair in enumerate(pairs, 1)}
    rows = []
    seen = set()
    for match in matches:
        home, away = match["team1"], match["team2"]
        if home == away or (home, away) in seen:
            raise ValueError("Repeated fixture or a team playing itself")
        seen.add((home, away))
        played = date.fromisoformat(match["date"])
        score = match["score"]
        home_goals, away_goals = score["ft"] if isinstance(score, dict) else score
        if not all(type(x) is int and x >= 0 for x in (home_goals, away_goals)):
            raise ValueError("Missing or invalid full-time score")
        if date(2019, 8, 9) <= played <= date(2020, 3, 9):
            phase = "before"
        elif date(2020, 6, 17) <= played <= date(2020, 7, 26):
            phase = "restart"
        else:
            raise ValueError("Match date outside the two playing windows")
        rows.append((played.isoformat(), phase, pair_ids[tuple(sorted((home, away)))],
                     home, away, home_goals, away_goals))
    if len(rows) != 380 or len(pairs) != 190 or any((b, a) not in seen for a, b in seen):
        raise ValueError("Incomplete home-and-away season")
    if Counter(row[1] for row in rows) != {"before": 288, "restart": 92}:
        raise ValueError("Unexpected counts across the suspension")
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows(sorted(rows, key=lambda row: (row[0], row[3], row[4])))
    return buf.getvalue().encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="use a saved copy of the pinned JSON")
    args = parser.parse_args()
    if args.source:
        source = args.source.read_bytes()
    else:
        with urllib.request.urlopen(SOURCE, timeout=20) as response:
            source = response.read()
    sys.stdout.buffer.write(build(source))
