"""Recalculate the archive timing exercise using only Python 3.9+.

Run python3 audit_forecasts.py to fetch three public files by revision.
For offline use, pass a directory containing those three original CSVs.
Source: Leo by New Dawn Horizon, ndhorizon.com. CC BY 4.0.
https://huggingface.co/datasets/flychico/leo-graded-predictions-2026
https://creativecommons.org/licenses/by/4.0/
ParlayAPI calculated the time filters, exclusion counts and Brier scores.
"""
import csv
import hashlib
import io
import json
import sys
from collections import Counter
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen

SOURCE = "https://huggingface.co/datasets/flychico/leo-graded-predictions-2026"
REV = "e8fec749a2ffdceb1643fb199409d70f454c527a"
FILES = {
    "NBA": ("leo-nba-2026-27.csv", "367ce8a2ebf68da16614b4bce488112cb2594bdad7f999773506d45fa701ea99"),
    "NFL": ("leo-nfl-2026-27.csv", "34f6329f3b6e0c2607f0a8f10df3498fc6b0d55adf6b84990a5e5257edaf56f4"),
    "MLB": ("leo-mlb-2026.csv", "c19000099f9e43eaf9236dab8810f8da4f5a2b7c8df8993eab03a015f19fcca8"),
}
WINDOWS = (0, 5, 15, 30, 60, 120, 360, 1440)


def load(league, folder):
    name, expected = FILES[league]
    if folder:
        data = (Path(folder) / name).read_bytes()
    else:
        with urlopen(f"{SOURCE}/resolve/{REV}/{name}", timeout=20) as response:
            data = response.read(2000000)
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"File differs from the reference copy: {name}")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))


def clock(text):
    value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    if value.utcoffset() is None:
        raise ValueError("Timestamp needs a time zone")
    return value


def audit(rows, league):
    ids = Counter(r["game_id"] for r in rows)
    missing = ties = repeated = late = 0
    outcomes = []
    for r in rows:
        if not r["game_id"] or r["sport"] != league:
            raise ValueError("Unexpected competition or missing game identifier")
        gap = clock(r["start_utc"]) - clock(r["read_saved_utc"])
        p = Decimal(r["leo_win_prob_home"])
        if not p.is_finite() or not 0 <= p <= 1:
            raise ValueError("Invalid home probability")
        if gap <= timedelta(0):
            late += 1
        elif not r["final_home"] or not r["final_away"]:
            missing += 1
        elif ids[r["game_id"]] > 1:
            repeated += 1
        else:
            home = int(r["final_home"])
            away = int(r["final_away"])
            if home == away:
                ties += 1
                continue
            y = int(home > away)
            outcomes.append((gap, (p - y) ** 2))
    results = {}
    for minutes in WINDOWS:
        losses = [loss for gap, loss in outcomes if gap >= timedelta(minutes=minutes)]
        results[minutes] = {
            "kept": len(losses),
            "too_close": len(outcomes) - len(losses),
            "brier": format(sum(losses) / len(losses), ".4f") if losses else None,
        }
    return {
        "rows": len(rows), "missing": missing, "ties": ties,
        "at_or_after": late, "repeated_after_prior_filters": repeated,
        "all_repeated_ids": sum(v > 1 for v in ids.values()),
        "first_date": min(r["game_date"] for r in rows),
        "last_date": max(r["game_date"] for r in rows), "windows": results,
    }


if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python3 audit_forecasts.py [csv-directory]")
    folder = sys.argv[1] if len(sys.argv) == 2 else None
    print(json.dumps({s: audit(load(s, folder), s) for s in FILES}, indent=2))
