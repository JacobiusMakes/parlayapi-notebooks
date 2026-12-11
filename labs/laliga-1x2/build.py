"""Join the two pinned OpenFootball archives without changing either observation."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re

FIELDS = ("jornada", "fecha", "local", "visitante", "json_local", "json_visitante", "texto_local", "texto_visitante")
MATCH = re.compile(r"\s*(?:\d{2}:\d{2}\s+)?(.+?)\s+v\s+(.+?)\s+(\d+)-(\d+)(?:\s+\(\d+-\d+\))?\s*")


def read_text_results(text):
    scores = {}
    round_number = None
    for line in text.splitlines():
        if line.startswith("▪ Matchday "):
            round_number = int(line.split()[-1])
        elif " v " in line:
            match = MATCH.fullmatch(line)
            if match is None or round_number is None:
                raise ValueError(f"Unrecognized match: {line}")
            home, away, goals_home, goals_away = match.groups()
            key = (round_number, home, away)
            if key in scores:
                raise ValueError(f"Duplicate match: {key}")
            scores[key] = (int(goals_home), int(goals_away))
    return scores


def join(matches, scores):
    remaining = scores.copy()
    rows = []
    for match in matches:
        round_number = int(match["round"].removeprefix("Matchday "))
        home, away = match["team1"], match["team2"]
        text_score = remaining.pop((round_number, home, away))
        json_score = match["score"].get("ft")
        if json_score is not None and tuple(json_score) != text_score:
            raise ValueError(f"Sources disagree: {home} v {away}")
        rows.append((round_number, match["date"], home, away, *(json_score if json_score is not None else ("", "")), *text_score))
    if remaining:
        raise ValueError(f"Unmatched text rows: {list(remaining)}")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json_file", type=Path)
    parser.add_argument("text_file", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--revised-json", type=Path, help="Append the scores in a later JSON edition.")
    args = parser.parse_args()
    scores = read_text_results(args.text_file.read_text(encoding="utf-8"))
    rows = join(json.loads(args.json_file.read_bytes())["matches"], scores)
    fields = FIELDS
    if args.revised_json:
        revised = join(json.loads(args.revised_json.read_bytes())["matches"], scores)
        revised_scores = {row[:4]: row[4:6] for row in revised}
        if revised_scores.keys() != {row[:4] for row in rows}:
            raise ValueError("Round, date or fixture changed between JSON editions.")
        rows = [row + revised_scores[row[:4]] for row in rows]
        fields += ("revisado_local", "revisado_visitante")
    with args.output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)
    print(f"{len(rows)} partidos · SHA-256 {hashlib.sha256(args.output.read_bytes()).hexdigest()}")
