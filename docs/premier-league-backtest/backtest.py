"""Replay the June 2020 Premier League split. Python 3.9+, standard library.

python3 backtest.py > predictions.csv
python3 backtest.py --offline path/to/before.json path/to/corrected.json > predictions.csv
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import defaultdict
from datetime import date
from fractions import Fraction
from pathlib import Path
from urllib.request import urlopen


SOURCES = (
    ("3b8066e9c5825a84536185b8f11482cee3c7cb97", "9e1695f85ce5553f762e809dea357ec0a95838939be89569060a83c4e98a302d"),
    ("254520874b77d916d77ce64888e7889963b4efc6", "1c3e80a403e4ed52c8294d45a90679de7ed58ab5f62274dfbe0dec9162d559a9"),
)
OPEN = date(2019, 8, 9)
FREEZE = date(2020, 6, 17)
JULY = date(2020, 7, 1)


def load(source, path):
    commit, digest = source
    if path:
        data = Path(path).read_bytes()
    else:
        url = f"https://raw.githubusercontent.com/openfootball/football.json/{commit}/2019-20/en.1.json"
        with urlopen(url, timeout=20) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Source differs from the published snapshot")
    rows = {}
    for match in json.loads(data)["matches"]:
        key = match["team1"], match["team2"]
        if key in rows:
            raise ValueError(f"Duplicate fixture: {key}")
        rows[key] = date.fromisoformat(match["date"]), tuple(match["score"]["ft"])
    return rows


def standings(rows, start=date.min):
    table = defaultdict(lambda: [0, 0])
    for (home, away), (day, (h, a)) in rows.items():
        if start <= day < FREEZE:
            table[home][0] += 3 if h > a else int(h == a)
            table[away][0] += 3 if a > h else int(h == a)
            table[home][1] += 1
            table[away][1] += 1
    return dict(table)


def pick(table, home, away):
    h, a = Fraction(*table[home]), Fraction(*table[away])
    return home if h > a else away if a > h else "pass"


def replay(old, fixed):
    if len(fixed) != 380 or old.keys() != fixed.keys():
        raise ValueError("Expected matching fixture sets")
    for key, (day, score) in fixed.items():
        if old[key][1] != score or old[key][0] != (day.replace(year=2019) if day >= JULY else day):
            raise ValueError(f"Unexpected difference: {key}")
    train = [standings(old), standings(fixed)]
    if standings(old, OPEN) != train[1]:
        raise ValueError("Opening date guard failed to recover the corrected standings")
    for table, games in zip(train, (354, 288)):
        if len(table) != 20 or sum(n for pts, n in table.values()) != 2 * games:
            raise ValueError("Unexpected training set")
    for home, away in sorted(fixed, key=lambda k: (fixed[k][0], *k)):
        day, (h, a) = fixed[home, away]
        if FREEZE <= day < JULY:
            row = dict(played_on=day.isoformat(), home=home, away=away)
            for label, table in zip(("leaked", "clean"), train):
                for side, club in (("home", home), ("away", away)):
                    row[f"{label}_{side}_points"], row[f"{label}_{side}_games"] = table[club]
                row[f"{label}_pick"] = pick(table, home, away)
            row.update(home_ft=h, away_ft=a, result=home if h > a else away if a > h else "draw")
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", nargs=2, metavar=("BEFORE", "CORRECTED"))
    args = parser.parse_args()
    rows = list(replay(*(load(src, path) for src, path in zip(SOURCES, args.offline or (None, None)))))
    if len(rows) != 26:
        raise ValueError("Expected 26 holdout matches")
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
