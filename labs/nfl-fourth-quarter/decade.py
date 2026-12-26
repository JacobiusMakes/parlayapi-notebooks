"""Compare 2025 with ten earlier regular seasons. Python 3.9+, standard library."""
import csv
import gzip
import math
import sys
from collections import defaultdict
from pathlib import Path

YEARS = range(2015, 2026)
FIELDS = ("game_id", "season", "away_q3", "home_q3", "away_final", "home_final", "home_wp")


def required(year):
    return 256 if year < 2021 else 271 if year == 2022 else 272


def franchise(team):
    return {"OAK": "LV", "SD": "LAC", "STL": "LA"}.get(team, team)


def build(folder):
    with (folder / "games.csv").open(newline="", encoding="utf-8-sig") as f:
        games = [g for g in csv.DictReader(f) if g["game_type"] == "REG"]
    for year in YEARS:
        reg = [g for g in games if int(g["season"]) == year]
        schedule = {g["game_id"]: g for g in reg}
        if len(reg) != len(schedule) or len(reg) != required(year):
            raise ValueError(f"Unexpected schedule for {year}")
        markers, last = {}, {}
        with gzip.open(folder / f"{year}.csv.gz", "rt", newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            cols = next(reader)
            gid, away, home, a, h, q, end, clock, desc, wp = map(cols.index, (
                "game_id", "away_team", "home_team", "total_away_score", "total_home_score",
                "qtr", "quarter_end", "time", "desc", "home_wp"))
            for r in reader:
                key = r[gid]
                if key not in schedule:
                    continue
                game = schedule[key]
                if (franchise(r[away]), franchise(r[home])) != (
                        franchise(game["away_team"]), franchise(game["home_team"])):
                    raise ValueError(f"Team mismatch in {key}")
                if r[a] and r[h]:
                    last[key] = (int(r[a]), int(r[h]))
                if r[q] == "3" and r[end] == "1":
                    if (key in markers or r[clock] != "00:00" or
                            not r[desc].startswith("END QUARTER 3") or not 0 <= float(r[wp]) <= 1):
                        raise ValueError(f"Invalid marker in {key}")
                    markers[key] = (int(r[a]), int(r[h]), r[wp])
        if markers.keys() != schedule.keys():
            raise ValueError(f"Missing quarter end in {year}")
        for key, g in sorted(schedule.items()):
            final = (int(g["away_score"]), int(g["home_score"]))
            if last.get(key) != final:
                raise ValueError(f"Final mismatch in {key}")
            a3, h3, prob = markers[key]
            yield key, year, a3, h3, *final, prob


def summarize(rows, cut=8):
    years = defaultdict(list)
    seen = set()
    for row in rows:
        key = row["game_id"]
        year, a, h, af, hf = (int(row[c]) for c in FIELDS[1:-1])
        p = float(row["home_wp"])
        if (key in seen or not key.startswith(f"{year}_") or year not in YEARS or
                not 0 <= p <= 1 or min(a, h, af, hf) < 0):
            raise ValueError(f"Invalid row {key}")
        seen.add(key)
        years[year].append((h-a, hf-af, p))
    rates = defaultdict(list)
    for year in YEARS:
        group = years[year]
        if len(group) != required(year):
            raise ValueError(f"Unexpected count in {year}")
        entering = leaving = 0
        for start, finish, _ in group:
            inside = abs(start) <= cut
            close = abs(finish) <= cut
            entering += close and not inside
            leaving += inside and not close
            if year < 2025:
                rates[min(abs(start), 17)].append(inside != close)
        print(year, len(group), entering, leaving, entering + leaving,
              f"{(entering+leaving)/len(group):.2%}")

    expected = [0.0, 0.0]
    wins = []
    for start, finish, p in years[2025]:
        pool = rates[min(abs(start), 17)]
        expected[int(abs(start) <= cut)] += sum(pool)/len(pool)
        if abs(start) > cut:
            wins.append((start * finish < 0, p if start < 0 else 1-p,
                         abs(finish) <= cut, finish == 0))
    print(f"Expected in {expected[0]:.2f}, out {expected[1]:.2f}, total {sum(expected):.2f}")
    print(f"Of {len(wins)} trailing by more than {cut}, {sum(w for w, *_ in wins)} won, "
          f"{sum(t for *_, t in wins)} tied. "
          f"Sum of trailing win probabilities {math.fsum(p for _, p, *_ in wins):.2f}.")
    print("Trailing wins finishing close:", sum(w and c for w, _, c, _ in wins))


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "build":
        data = list(build(Path(sys.argv[2])))
        with open(sys.argv[3], "x", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(FIELDS)
            writer.writerows(data)
    elif len(sys.argv) == 2:
        with open(sys.argv[1], newline="", encoding="utf-8") as f:
            data = list(csv.DictReader(f))
        for cut in (8, 7):
            print(f"Cutoff {cut} | season games entered left changed share")
            summarize(data, cut)
    else:
        sys.exit("Usage: decade.py scores.csv OR decade.py build input_folder scores.csv")
