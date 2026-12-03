"""Write the match-by-match Napoli and Inter points ledger to standard output.

Run from any directory with a copy of OpenFootball's pinned Italian Football.TXT:
    python3 export.py 1-seriea.txt > napoli-inter.csv
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

SEASON = Path(__file__).resolve().parents[2] / "docs/_data/serie_a_2024_25.json"
ITALY_SHA256 = "e8eaa0bfed869b661ee86df792c0d53b336ca4c9f2a9c27306fb6b4897b0fc0e"
JSON_SOURCE = "https://github.com/openfootball/football.json/blob/6a225eabc8be1f7e354faa55befe790fea93332d/2024-25/it.1.json"
TEXT_SOURCE = "https://github.com/openfootball/italy/blob/e21d2f8d288dae9c906d174ef49b16a62eda534b/2024-25/1-seriea.txt"
CLUBS = {"SSC Napoli": "Napoli", "FC Internazionale Milano": "Inter"}


def final_round(source):
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != ITALY_SHA256:
        raise ValueError("Supply the pinned 2024/25 Football.TXT edition linked in the guide.")
    section = raw.decode("utf-8").split("▪ Matchday 38", 1)[1]
    scores = {}
    for line in section.splitlines():
        fixture = re.fullmatch(r"\s*(?:\d{2}:\d{2}\s+)?(.+?)\s+v\s+(.+?)\s+(\d+)-(\d+)(?:\s+\(\d+-\d+\))?\s*", line)
        if fixture:
            home, away, hg, ag = fixture.groups()
            scores[home, away] = int(hg), int(ag)
    return scores


def export(source, output):
    season = json.loads(SEASON.read_text())
    final = final_round(source)
    if len(final) != 10 or set(final) != {(m[1], m[2]) for m in season[-1]}:
        raise ValueError("Final-round fixtures differ between the two sources.")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("giornata", "data", "squadra", "avversaria", "campo", "gol_fatti",
                     "gol_subiti", "punti_partita", "punti_totali", "fonte_risultato"))
    totals = dict.fromkeys(CLUBS, 0)
    for day, fixtures in enumerate(season, 1):
        for date, home, away, hg, ag in fixtures:
            url = JSON_SOURCE
            if day == 38:
                hg, ag = final[home, away]
                url = TEXT_SOURCE
            for club, other, scored, conceded, venue in (
                (home, away, hg, ag, "casa"), (away, home, ag, hg, "trasferta")
            ):
                if club in CLUBS:
                    if scored is None or conceded is None:
                        raise ValueError(f"Missing score in matchday {day}: {home} v {away}")
                    points = 3 if scored > conceded else int(scored == conceded)
                    totals[club] += points
                    writer.writerow((day, date, CLUBS[club], other, venue, scored, conceded,
                                     points, totals[club], url))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("football_txt", type=Path)
    export(parser.parse_args().football_txt, sys.stdout)
