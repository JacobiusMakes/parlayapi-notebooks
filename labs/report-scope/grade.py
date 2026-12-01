"""Score decisions about the fictional records in the downloaded packet."""
import argparse
import json
from pathlib import Path


def grade(answers, key):
    if not isinstance(answers, dict):
        raise ValueError("Answers must be a JSON object keyed by record ID.")
    unknown = sorted(set(answers) - set(key))
    if unknown:
        raise ValueError("Unknown record IDs: " + ", ".join(unknown))
    totals = {"correct": 0, "incorrect": 0, "unanswered": 0}
    corrections = []
    for record_id, entry in key.items():
        actual = answers.get(record_id)
        if actual in ("", None):
            totals["unanswered"] += 1
        elif actual not in ("use", "reject", "hold"):
            raise ValueError(f"{record_id} needs use, reject or hold.")
        elif actual == entry["decision"]:
            totals["correct"] += 1
        else:
            totals["incorrect"] += 1
            corrections.append(f"{record_id}: {entry['decision']}. {entry['why']}")
    return totals, corrections


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answers", type=Path, help="JSON file with your team's decisions")
    args = parser.parse_args()
    try:
        answers = json.loads(args.answers.read_text())
        key = json.loads(Path(__file__).with_name("answer-key.json").read_text())
        totals, corrections = grade(answers, key)
    except (ValueError, OSError) as error:
        parser.exit(2, f"{error}\n")
    print(f"{totals['correct']} correct, {totals['incorrect']} incorrect, {totals['unanswered']} unanswered")
    for correction in corrections:
        print(correction)
    return int(bool(totals["incorrect"] or totals["unanswered"]))


if __name__ == "__main__":
    raise SystemExit(main())
