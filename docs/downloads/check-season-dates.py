"""Count OpenFootball fixture dates outside an inclusive season window. Reads one local JSON file."""

import argparse
import json
import re
from datetime import date
from pathlib import Path


def iso_day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("expected YYYY-MM-DD")
    return date.fromisoformat(value)


def report(matches, first, last):
    if not isinstance(matches, list) or not matches:
        raise ValueError("expected a nonempty matches array")
    examples = []
    early = late = 0
    for number, match in enumerate(matches, 1):
        try:
            day = iso_day(match["date"])
        except (TypeError, ValueError, KeyError) as error:
            raise ValueError(f"match {number} has an invalid or missing date") from error
        if day < first or day > last:
            if day < first:
                early += 1
            else:
                late += 1
            if len(examples) < 5:
                examples.append((number, day, match.get("team1"), match.get("team2")))
    print(f"{len(matches)} matches | {early} before {first} | {late} after {last}")
    for number, day, home, away in examples:
        print(f"Row {number}, {day}: {json.dumps(home)} vs {json.dumps(away)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("season_file", type=Path)
    parser.add_argument("first_date", type=iso_day)
    parser.add_argument("last_date", type=iso_day)
    args = parser.parse_args()
    if args.last_date < args.first_date:
        parser.error("last date precedes first date")
    try:
        season = json.loads(args.season_file.read_text(encoding="utf-8-sig"))
        if not isinstance(season, dict):
            raise ValueError("expected an object containing matches")
        report(season.get("matches"), args.first_date, args.last_date)
    except (ValueError, OSError) as error:
        parser.exit(2, f"Could not audit this file: {error}\n")


if __name__ == "__main__":
    main()
