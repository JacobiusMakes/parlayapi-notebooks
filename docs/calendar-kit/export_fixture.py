"""Export one recorded fixture revision as iCalendar using Python 3.9+."""
import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from uuid import UUID


def utc(value):
    pattern = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.0+)?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)"
    if not isinstance(value, str) or not re.fullmatch(pattern, value):
        raise ValueError("use a timestamp with whole seconds and an explicit UTC offset")
    local = datetime.fromisoformat(value.replace("Z", "+00:00"))
    zulu = local.astimezone(timezone.utc).replace(tzinfo=None)
    return zulu.isoformat(timespec="seconds").replace("-", "").replace(":", "") + "Z"


def text(value):
    if not isinstance(value, str) or not value.strip() or any(ord(c) < 32 for c in value):
        raise ValueError("use a nonempty single line for each team name")
    return value.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")


def fold(line):
    # A continuation space counts toward the 75-octet limit.
    result = bytearray()
    width = 0
    for char in line:
        encoded = char.encode("utf-8")
        if width + len(encoded) > 75:
            result.extend(b"\r\n ")
            width = 1
        result.extend(encoded)
        width += len(encoded)
    return bytes(result) + b"\r\n"


def calendar_bytes(history, selected):
    uid = UUID(history["calendar_uid"])
    revisions = history["revisions"]
    if not isinstance(revisions, list) or not revisions:
        raise ValueError("provide an ordered revision history")
    last_seq = -1
    last_stamp = ""
    latest = None
    result = None
    for rev in revisions:
        seq = rev["sequence"]
        stamp = utc(rev["observed_at"])
        if type(seq) is not int or not last_seq < seq <= 2147483647 or stamp < last_stamp:
            raise ValueError("revision numbers must increase and observations must be chronological")
        last_seq, last_stamp = seq, stamp
        status = rev["status"]
        if status == "CONFIRMED":
            ev = rev["event"]
            if ev.get("commence_time_reported", True) is not True:
                raise ValueError("the fixture has no reported start")
            start = utc(ev["commence_time"])
            summary = text(ev["away_team"]) + " at " + text(ev["home_team"])
            latest = (start, summary)
        elif status == "CANCELLED":
            if latest is None or "event" in rev:
                raise ValueError("a cancellation refers to the last recorded fixture")
        else:
            raise ValueError("record an explicit CONFIRMED or CANCELLED status")
        if seq == selected:
            start, summary = latest
            result = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ParlayAPI//Fixture calendar//EN",
                      "BEGIN:VEVENT", "UID:urn:uuid:" + str(uid), "DTSTAMP:" + stamp,
                      "SEQUENCE:" + str(seq), "DTSTART:" + start, "STATUS:" + status,
                      "CLASS:PRIVATE", "SUMMARY:" + summary, "END:VEVENT", "END:VCALENDAR"]
    if result is None:
        raise ValueError("requested revision is absent")
    return b"".join(fold(line) for line in result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history", type=Path)
    parser.add_argument("sequence", type=int)
    parser.add_argument("output", type=Path, help="new .ics file")
    args = parser.parse_args()
    try:
        data = calendar_bytes(json.loads(args.history.read_text(encoding="utf-8")), args.sequence)
        with args.output.open("xb") as target:
            target.write(data)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError) as err:
        parser.exit(1, f"Could not export fixture: {err}\n")


if __name__ == "__main__":
    main()
