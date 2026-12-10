"""Group one or more normalized hockey quote snapshots into two-sided puck lines."""
import argparse
import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal

SCOPE = ("snapshot", "event", "book", "period", "market")
HEADER = SCOPE + ("side", "point", "american_price")


def group_rows(stream):
    reader = csv.DictReader(stream, strict=True)
    if not reader.fieldnames or set(reader.fieldnames) != set(HEADER) or len(reader.fieldnames) != len(HEADER):
        raise ValueError("Expected these CSV columns once each: " + ", ".join(HEADER))

    groups = defaultdict(lambda: {"home": set(), "away": set()})
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"Row {reader.line_num}: wrong number of fields")
        scope = tuple(row[k].strip() for k in SCOPE)
        side = row["side"].strip()
        point = row["point"].strip()
        price = row["american_price"].strip()
        if not all(scope) or side not in ("home", "away"):
            raise ValueError(f"Row {reader.line_num}: supply all five scope fields and a home or away side")
        if not re.fullmatch(r"[+-]?[0-9]{1,2}(?:\.[05])?", point):
            raise ValueError(f"Row {reader.line_num}: expected a whole or half-goal handicap from -99.5 to +99.5")
        if price and (not re.fullmatch(r"[+-]?[0-9]{3,7}", price) or abs(int(price)) < 100):
            raise ValueError(f"Row {reader.line_num}: expected an integer American price of magnitude 100 or more, or a blank")
        home_point = Decimal(point) if side == "home" else -Decimal(point)
        groups[scope + (home_point or Decimal(0),)][side].add(int(price) if price else None)
    return groups


def price_text(values):
    labels = ["blank"] if None in values else []
    labels.extend(f"{value:+d}" for value in sorted(v for v in values if v is not None))
    return "|".join(labels)


def summarize(sides):
    if any(len(values) > 1 for values in sides.values()):
        return "conflict"
    if not sides["home"] or not sides["away"]:
        return "missing side"
    if any(None in values for values in sides.values()):
        return "missing price"
    return "paired"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="UTF-8 CSV of normalized snapshots")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            groups = group_rows(stream)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow((*SCOPE, "home_point", "home_prices", "away_prices", "status"))
    for key, sides in sorted(groups.items()):
        writer.writerow((*key[:-1], f"{key[-1]:+.1f}", price_text(sides["home"]),
                         price_text(sides["away"]), summarize(sides)))


if __name__ == "__main__":
    main()
